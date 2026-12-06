# Следующий локальный этап: измерить причины44секунд

Итог: DraftPR149/source3fb1d69, CI268 SUCCESS,3652passed/1skipped/1warning.
НЕ УСТАНОВЛЕНО; подробности exact source и merge-ref — в итоговом разделе ниже.
Первые абзацы сохраняют ход первоначальной локальной проверки до завершения CI.

6 декабря 2026. По заданию «продолжай разработку» добавлена ограниченная диагностика
к существующим Telegram poller и offline voice worker. База — проверенный PR148
sourcead91ec0 и его docs evidence checkpointdae0566; рабочая ветка
`codex/voice-latency-profiling`, без нового worktree. PR148 остаётся draft/open/
unmerged, basePR147. Его CI47534015439 повторно проверен: SUCCESS, прежние
3634passed/1skipped/2warnings не являются CI нового кода.

Последняя живая проверка5декабря: правильный ответ на вопрос о завтрашних задачах,
ack13.978s/full44.180s/queue→sent22.416s. Улучшение скорости не доказано. Данных для
выбора между ASR/DB/admission/audit/render/network недостаточно, поэтому ни одна
из этих причин не объявлена установленной. Полная историческая audit проверка
не сокращена и не заменена кэшем доверенного префикса.

В новом коде один slow-cycle JSON с фиксированными stage names/counts/durations;
без входного/выходного текста, exception details, идентификаторов и секретов.
Измерены admission/audit/getUpdates/update/send/voice read/background/download/
ASR/propose. Существующие обработчики, guards, order, delivery budget и повторная
обработка не менялись. Logger failure не меняет результат/исключение операции.
Это подготовка измерения, не заявление об ускорении или работающем production
профилировании. [Формат, интервалы и интерпретация](../telegram/LATENCY_DIAGNOSTICS.md).

Локально:96passed в scope latency/voice routing/poll scheduling/reply batch/speech
quality/chunks. Это16новых pure cases и пересекающийся регрессионный набор; числа
не складывать с CI. Два новых PostgreSQL cases collected, локально NOT RUN:
Docker daemon недоступен. Ruff src/tests/scripts/infra, API/coding contract exports,
diff и current local credential guard PASS. Первые2pure tests падали из-за неверно
вложенного pytest.raises в самом тесте; исправлены без изменения production guards.

На первоначальном локальном checkpoint итоговый CI нового exact source и merge-ref
ещё ожидался; его завершённый результат записан ниже. Новый код НЕ УСТАНОВЛЕН.

Первый новый CI267/run47642293498 остановил speech job на dependency audit:
filelock4.2.4,30advisories; image stage skipped, это не test PASS. Исправлен
только filelock4.2.4→4.3.3 в uv.lock и сгенерированном requirements.speech.lock;
прочие package records byte-equivalent по parsed lock. Все hash pins сохранены,
новых прямых зависимостей/исключений из проверки нет. Зафиксированная версия
проверена по [PyPI](https://pypi.org/project/filelock/4.3.3/) и
[changelog maintainer](https://py-filelock.readthedocs.io/en/latest/changelog.html).
Локальный audit полного speech export:0known vulnerabilities. Speech scope44passed
отдельно пересекается с основным набором; не складывать с CI. Новый exact CI обязателен.
На VPS/Telegram/Google не обращались. Платных вызовов, backup/cleanup/quota changes,
включения брифингов, merge и deployment0. Install scope5декабря18:58–19:58UTC
истёк и не продлевался. Последнее известное production state — PR148/ad91ec0,
не этот source. Общий этап3 остаётся частичным.

Следующий шаг после CI — отдельный конкретный install scope с fresh read-only
reconciliation/capacity/exact prepare/approval и новой voice acceptance. Только
после реального измерения выбирать точное изменение скорости. Старые voice files
не переигрывать; не повторять старый apply и не удалять архивы автоматически.

## Итоговая проверка exact source

[Draft PR149](https://github.com/v71369322-lang/ai-command-center/pull/149),
source `3fb1d699065dae01c84f20a5db4a2dd8aae8b27f`, basePR148/ad91ec0,
merge-ref `45c774a0caf8a5a747b5c194d5bb55daaf13ef63`.
Оба tree `fd0b7d137d0b2c66c8e79bcf6fe984cd462c6aba` совпадают.
[CI268/run47642563404](https://github.com/v71369322-lang/ai-command-center/actions/runs/47642563404)
SUCCESS:3652passed/1skipped/1warning,566.56s. Все18new cases включены (16pure/2PG).
Infra1014/speech44/local96 — пересекающиеся наборы, не суммируются.
Единственное предупреждение — прежний Starlette httpx TestClient deprecation;
переход test client на другую библиотеку в этот scope не включён.
Full dependency/static gates, encrypted isolated restore/audit, migration/reply-loss
reconciliation, container restart/persistence/cancellation, watchdog/runtime absence,
permissions/hardening, Telegram fake Bot API+PG/Redis, mock coding/replay и Ubuntu
prerequisite probes PASS. Это CI rootful/synthetic проверки, не доказательство
rootless/systemd/phone/VPS acceptance. Mock AI/PR не является платным API/публикацией.

Новый package runtime локально установлен по hash pin; повторный speech scope44PASS.
Локальный CPU-only sample:15проверок каждого варианта,3000synthetic audit links,
median raw32.996ms/instrumented33.603ms; все звенья заново проверялись. Это не DB/ASR/
VPS benchmark и не доказательство ускорения. Производственная причина44s неизвестна.
Новые диагностические строки используют прежнюю bounded rotation service logs;
нового хранилища и неограниченного логирования нет.

Итоговые документы сохранены в отдельной evidence-ветке после CI; проверенный
application source/PR head не менялись ради записи SUCCESS. Git origin/HEAD/merge-ref
повторно сверены. Source edits завершены, локальная рабочая копия чистая.
[Filtered pins, тесты и границы](../operations/PR149_CI_2026-12-06.json).
