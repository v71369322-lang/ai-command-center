"""Read-only backup capacity and exact retention proposals; never delete or grant."""
from datetime import datetime
import re

# One shared, bounded ciphertext storage cap for the writer and inspection.
# Changing this release constant is an operator-approved deployment decision.
BACKUP_QUOTA = 512 * 1024 * 1024


def plan(rows, used, latest, current, previous, archive_bytes, copies=3, growth_bytes=2 * 1024 * 1024):
    if (not isinstance(rows, list) or not 1 <= len(rows) <= 1000
            or type(used) is not int or not 0 <= used <= BACKUP_QUOTA
            or type(archive_bytes) is not int or not 1 <= archive_bytes <= 65 * 1024 * 1024
            or type(copies) is not int or not 1 <= copies <= 3
            or type(growth_bytes) is not int or not 0 <= growth_bytes <= 65 * 1024 * 1024
            or not isinstance(current, str) or not re.fullmatch('[a-f0-9]{64}', current)
            or not isinstance(previous, str) or not re.fullmatch('[a-f0-9]{64}', previous)):
        raise ValueError('backup_capacity_limits_invalid')
    by_name, newest = {}, {}
    for row in rows:
        if (not isinstance(row, dict) or not re.fullmatch(r'backup_[a-f0-9]{32}\.enc', row.get('name', ''))
                or row['name'] in by_name or type(row.get('size')) is not int or row['size'] <= 0
                or not re.fullmatch('[a-f0-9]{64}', row.get('sha256', ''))
                or not re.fullmatch('[a-f0-9]{64}', row.get('bundle', ''))):
            raise ValueError('backup_inventory_invalid')
        stamp = datetime.fromisoformat(row['created_at'])
        if stamp.tzinfo is None:
            raise ValueError('backup_inventory_time_invalid')
        by_name[row['name']] = row
        key = (stamp, row['name'])
        if row['bundle'] not in newest or key > newest[row['bundle']][0]:
            newest[row['bundle']] = (key, row['name'])
    if latest not in by_name or sum(x['size'] for x in rows) > used:
        raise ValueError('backup_inventory_latest_or_usage_invalid')
    protected = {latest, *(x[1] for x in newest.values()),
                 *(x['name'] for x in rows if x['bundle'] in {current, previous})}
    free, required = BACKUP_QUOTA - used, copies * archive_bytes + growth_bytes
    eligible = sorted((x for x in rows if x['name'] not in protected),
                      key=lambda x: (datetime.fromisoformat(x['created_at']), x['name']))
    selected, freed = [], 0
    for row in eligible:
        if free + freed >= required:
            break
        selected.append(row)
        freed += row['size']
    enough = free + freed >= required
    return {'schema': 1, 'status': ('READY_WITHOUT_ROTATION' if free >= required else
            'EXACT_ROTATION_PROPOSED' if enough else 'BLOCKED_PRESERVED_HISTORY'),
        'quota': BACKUP_QUOTA, 'observed_used': used, 'free_before': free,
        'archive_bytes_assumption': archive_bytes, 'fresh_archive_allowance_count': copies,
        'growth_reserve_bytes': growth_bytes, 'required_free': required,
        'latest_preserved': latest, 'current_bundle': current, 'previous_bundle': previous,
        'protected_names': sorted(protected), 'eligible_count': len(eligible),
        'remove_exact_files': selected if enough else [], 'remove_bytes': freed if enough else 0,
        'projected_free': free + freed if enough else free,
        'capacity_sufficient_after_proposal': enough, 'file_deletions': 0,
        'retention_authorized': False, 'deployment_authorized': False,
        'pc_copies_or_restores_verified': False, 'read_only': True}


def inspect(deployment, archive_bytes=None, copies=3):
    import fcntl
    import hashlib
    import json
    import os
    from pathlib import Path
    import stat

    from .deployment_profile import checksum

    root = deployment.root

    def private_file(path, limit=65536):
        info = path.lstat()
        if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
                or info.st_nlink != 1 or info.st_mode & 0o077 or info.st_size > limit):
            raise ValueError('backup_inventory_custody_invalid')
        return path.read_bytes()

    directory = root / 'backups'
    info = directory.lstat()
    if (root.is_symlink() or directory.is_symlink() or not stat.S_ISDIR(info.st_mode)
            or info.st_uid != os.getuid() or info.st_mode & 0o077
            or directory.resolve() != root.resolve() / 'backups'):
        raise ValueError('backup_directory_invalid')
    # Existing lock only; inspection must not create state files or touch mtime.
    private_file(root / 'deployment.lock')
    with (root / 'deployment.lock').open('rb') as lock:
        fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
        state_raw = private_file(root / 'deployment.json')
        state = json.loads(state_raw)
        if (state['phase'] != 'VERIFIED' or state['bundle'] != checksum(deployment.bundle)
                or Path(state['directory']).resolve() != deployment.directory.resolve()):
            raise ValueError('backup_inventory_verified_release_required')
        activation_raw = private_file(deployment.directory / 'activation.json')
        activation = json.loads(activation_raw)
        if activation['phase'] != 'VERIFIED' or activation.get('target') != state['bundle']:
            raise ValueError('backup_inventory_verified_activation_required')
        latest_raw = private_file(directory / 'latest.json')

        def inventory():
            return {p.name: (p.lstat().st_size, p.lstat().st_mtime_ns) for p in directory.iterdir() if p.is_file()}

        before = inventory()
        if sum(x[0] for x in before.values()) > BACKUP_QUOTA:
            raise ValueError('backup_inventory_over_quota')
        rows = []
        for name in sorted(before):
            if not re.fullmatch(r'backup_[a-f0-9]{32}\.enc', name):
                continue
            path = directory / name
            blob = private_file(path, 65 * 1024 * 1024)
            header, _ = deployment.verify_backup(path)
            if private_file(path, 65 * 1024 * 1024) != blob:
                raise ValueError('backup_inventory_changed_during_inspection')
            rows.append({'name': name, 'size': len(blob), 'sha256': hashlib.sha256(blob).hexdigest(),
                'bundle': header['bundle'], 'created_at': header['created_at'],
                'dump_sha256': header['dump_sha256']})
        if (inventory() != before or private_file(directory / 'latest.json') != latest_raw
                or private_file(root / 'deployment.json') != state_raw
                or private_file(deployment.directory / 'activation.json') != activation_raw):
            raise ValueError('backup_inventory_changed_during_inspection')
        # Explicit estimate, not a fresh dump: the shared growth reserve below
        # is additional. Operators may supply a larger measured assumption.
        assumption = archive_bytes if archive_bytes is not None else max(x['size'] for x in rows)
        return plan(rows, sum(x[0] for x in before.values()), json.loads(latest_raw)['file'],
                    state['bundle'], activation['previous'], assumption, copies)
