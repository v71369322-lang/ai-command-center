import copy
import hashlib
import json
import os
from pathlib import Path
from types import SimpleNamespace

import pytest

from command_center import backup_capacity as capacity
from command_center.recovery import seal, unseal
from command_center.store import digest


def row(number, bundle, day):
    return {'name': f'backup_{number:032x}.enc', 'size': 100, 'sha256': 'e' * 64,
            'bundle': bundle * 64, 'created_at': f'2026-11-{day:02}T12:00:00+00:00'}


@pytest.fixture
def rows(monkeypatch):
    monkeypatch.setattr(capacity, 'BACKUP_QUOTA', 1000)
    return [row(1, 'c', 1), row(2, 'c', 2), row(3, 'c', 3), row(4, 'd', 4),
            row(5, 'd', 5), row(6, 'b', 6), row(7, 'a', 7)]


def propose(rows, **changes):
    args = dict(used=900, latest=rows[-1]['name'], current='a' * 64, previous='b' * 64,
                archive_bytes=100, copies=3, growth_bytes=0)
    return capacity.plan(rows, **(args | changes))


def test_exact_minimal_rotation_preserves_current_previous_and_newest(rows):
    before = copy.deepcopy(rows)
    p = propose(rows)
    assert p['status'] == 'EXACT_ROTATION_PROPOSED'
    assert p['remove_exact_files'] == rows[:2] and p['projected_free'] == 300
    assert p['protected_names'] == sorted(x['name'] for x in [rows[2], rows[4], rows[5], rows[6]])
    assert not p['retention_authorized'] and not p['deployment_authorized']
    assert not p['pc_copies_or_restores_verified'] and p['file_deletions'] == 0
    assert rows == before


def test_existing_capacity_never_proposes_unneeded_deletion(rows):
    p = propose(rows, used=700)
    assert p['status'] == 'READY_WITHOUT_ROTATION' and p['remove_exact_files'] == []


def test_insufficient_eligible_history_returns_no_partial_delete_list(rows):
    p = propose(rows, archive_bytes=200)
    assert p['status'] == 'BLOCKED_PRESERVED_HISTORY'
    assert not p['capacity_sufficient_after_proposal'] and not p['remove_exact_files']


def test_latest_pointer_is_protected_even_if_older_than_bundle_latest(rows):
    p = propose(rows, latest=rows[0]['name'])
    assert rows[0]['name'] in p['protected_names']
    assert p['remove_exact_files'] == [rows[1], rows[3]]


def test_release_headroom_accepts_existing_history_above_old_cap_without_deleting():
    rows = [row(1, 'a', 29)]
    p = capacity.plan(rows, used=300 * 1024 * 1024, latest=rows[0]['name'],
        current='a' * 64, previous='b' * 64, archive_bytes=8 * 1024 * 1024)
    assert p['quota'] == 512 * 1024 * 1024 and p['free_before'] == 212 * 1024 * 1024
    assert p['status'] == 'READY_WITHOUT_ROTATION' and p['remove_exact_files'] == []
    assert p['file_deletions'] == 0 and not p['retention_authorized']


def test_release_storage_cap_remains_bounded():
    rows = [row(1, 'a', 29)]
    with pytest.raises(ValueError, match='limits_invalid'):
        capacity.plan(rows, used=512 * 1024 * 1024 + 1, latest=rows[0]['name'],
            current='a' * 64, previous='b' * 64, archive_bytes=8 * 1024 * 1024)


@pytest.mark.parametrize('changes', [{'used': 1001}, {'archive_bytes': 0}, {'archive_bytes': True},
    {'copies': 4}, {'copies': True}, {'growth_bytes': -1}, {'current': 'bad'}, {'latest': 'missing'}])
def test_invalid_capacity_inputs_fail_closed(rows, changes):
    with pytest.raises(ValueError):
        propose(rows, **changes)


@pytest.mark.parametrize('case', ['duplicate', 'path', 'time', 'bundle', 'hash', 'size', 'usage'])
def test_invalid_inventory_fails_closed(rows, case):
    if case == 'duplicate':
        rows.append(rows[0].copy())
    elif case == 'usage':
        rows[0]['size'] = 500
    else:
        key, value = {'path': ('name', '../backup.enc'), 'time': ('created_at', '2026-11-01'),
            'bundle': ('bundle', 'bad'), 'hash': ('sha256', 'bad'), 'size': ('size', -1)}[case]
        rows[0][key] = value
    with pytest.raises(ValueError):
        propose(rows)


@pytest.fixture
def deployment(tmp_path):
    if os.name != 'posix':
        pytest.skip('operator filesystem custody and flock require Linux; covered in CI')
    root, directory = tmp_path / 'state', tmp_path / 'candidate'
    root.mkdir(mode=0o700)
    directory.mkdir(mode=0o700)
    backups = root / 'backups'
    backups.mkdir(mode=0o700)
    bundle = {'manifest': {'revision': 'a' * 40}}

    def write(path, value):
        path.write_bytes(json.dumps(value).encode())
        path.chmod(0o600)

    write(root / 'deployment.json', {'phase': 'VERIFIED', 'bundle': digest(bundle), 'directory': str(directory)})
    write(directory / 'activation.json', {'phase': 'VERIFIED', 'previous': 'b' * 64, 'target': digest(bundle)})
    (root / 'deployment.lock').touch(mode=0o600)
    name = 'backup_' + 'c' * 32 + '.enc'
    body = b'public synthetic dump, not a PostgreSQL restore'
    header = {'schema': 1, 'bundle': digest(bundle), 'created_at': '2026-11-29T12:00:00+00:00',
              'dump_sha256': hashlib.sha256(body).hexdigest()}
    (backups / name).write_bytes(seal(json.dumps(header).encode() + b'\n' + body, b'x' * 32))
    (backups / name).chmod(0o600)
    write(backups / 'latest.json', {'file': name})

    def verify(path):
        meta, data = unseal(Path(path).read_bytes(), b'x' * 32).split(b'\n', 1)
        meta = json.loads(meta)
        assert meta['dump_sha256'] == hashlib.sha256(data).hexdigest()
        return meta, data

    return SimpleNamespace(root=root, directory=directory, bundle=bundle, verify_backup=verify)


def test_filesystem_inspection_is_read_only_and_cryptographically_checked(deployment):
    files = [p for p in deployment.root.rglob('*') if p.is_file()] + [deployment.directory / 'activation.json']
    before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in files}
    result = capacity.inspect(deployment)
    assert result['status'] == 'READY_WITHOUT_ROTATION' and result['read_only']
    assert before == {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in files}


@pytest.mark.parametrize('case', ['incomplete', 'activation', 'symlink', 'mode', 'changed'])
def test_inspection_rejects_unverified_unsafe_or_changing_state(deployment, case):
    path = deployment.root / 'deployment.json'
    if case in {'incomplete', 'activation'}:
        if case == 'activation':
            path = deployment.directory / 'activation.json'
        data = json.loads(path.read_text())
        data['phase'] = 'INTENT'
        path.write_text(json.dumps(data))
    elif case == 'mode':
        path.chmod(0o644)
    elif case == 'symlink':
        path.rename(path.with_suffix('.saved'))
        path.symlink_to(path.with_suffix('.saved'))
    else:
        verify = deployment.verify_backup

        def changed(path):
            result = verify(path)
            (deployment.root / 'backups/latest.json').write_text('{}')
            return result

        deployment.verify_backup = changed
    with pytest.raises(ValueError):
        capacity.inspect(deployment)
