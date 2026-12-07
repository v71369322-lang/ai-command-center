# PR151: меньше ожиданий для локальных вопросов Telegram

7 декабря 2026. Задание владельца «Продолжай» после живой проверки PR150
разрешает следующий ограниченный local development этап: ускорить polling и
локальные ответы, tests/commits/Draft PR. В этом scope VPS/SSH/Telegram writes,
paid AI/Google/briefings/merge/deployment0. Старые server grants не продлевались.
Локальные Docker действия относятся только к synthetic acc-f1-latency-dev и
тестовому harness, другие проекты не изменялись. Это не возврат AI-разработчика.

## Проверенная база и код

- Branch `codex/telegram-local-read-admission` отd3e8664ec6e8aa8dda49c68746c51626698f64a7,
  без дополнительного worktree. Origin/fetch/actual PR150/CI269 проверены.
- Draft PR151 base `codex/telegram-audit-latency` (open/unmerged PR150), source
  predecessor18f8380e688a5fa2a44786279ffc2f815a5eac07. Main не назначался базой.
- Final head 6c5853d666fabb6a1f28480ae6ae90fef012fb6b, merge-ref 921e6e15f3679c9c8880763c68ec488960fa6019, tree 625d0e6152cbdc53d25dae3af94a9f922f9080b4.
- Последний подтверждённый VPS source — PR150/18f8380. **PR151 не установлен.**

Проверенный PR150 text без backlog занимал31s в Telegram/20.439s послеintake;
новый voice45s/32.684s соответственно. В чистом textcycle6full audits16.736s и
admission6.913s. Это конкретное основание для сокращения повторной работы,
не разрешение на cache или пропуск истории.

В assistant-only режиме новый, аутентифицированный текстовый вопрос о локальном
списке или сроках теперь проходит intake/render/enqueue под одним существующим
Control lock и одной полной historical audit проверкой (три scans→один, две
последовательные admissions→одна). Нет внешнего HTTP или model call под lock.
Guard проверяется до/после render; normalizer, recipient, outbox pinning/capacity
и позднейшие sender checks сохранены. Повтор DONE не перерендеривается.

Только finite существующие `list`/`deadline_view` intent. Mixed запросы, meeting
initial/followups, другие виды чтения, mutations, Calendar и старые RECEIVED
сохраняют обычный путь. Calendar handler всё ещё проверяет смысловую целостность
и актуальность existing meeting context; незавершённая встреча не теряется.
Новые intake и reply атомарны: отзыв runtime guard откатывает оба, а не оставляет
полуподготовленный ответ. Сохраняемые идеи/задачи по-прежнему NEEDS_PLANNING.

Перед recovery/resume ассистент выполняет один свежий SELECT EXISTS по scoped
RECEIVED и overdue SENDING без захвата Control. Это advisory hint, **не полномочия**.
При положительном результате работают прежние locked/audited handlers с anchors,
source и UNCERTAIN. При двух отрицательных результатах полный poll snapshot всё
равно берёт Control и проверяет каждый historical link до getUpdates. Так пустые
recovery admissions перед poll сокращены с трёх до одной; cache/TTL нет.

Новый intake после отрицательного hint не теряется: обычный snapshot видит pending,
короткий poll не ждёт timeout, следующий recovery обрабатывает ровно один раз.
Controls-first, общий20 delivery budget, sender/outbox/UNCERTAIN, source pinning/
lease/fencing/stop/epoch, F1 permissions и legacy-mode recovery неизменны. Нет
новых сервисов, schema, dependencies, grants, model/config/profile изменений.

## Проверки

Host42pure PASS (17new + пересекающиеся прежние25), Ruff src/tests/scripts/infra,
API contract export и coding requirements export PASS. New16real PG tests:
реальный competing NOWAIT Control, one-time intake/answer/replay; first/middle/
last historical corruption; runtime revocation до/послеrender с rollback; active
и corrupt meeting history; сохранённые mutation/recovery; no-lock empty hints,
обязательный full poll audit, negative-hint race, UNCERTAIN без resend.

Первый local PG прогон:15pass/1failure — новый тест неверно ожидал DONE у
сохранённой идеи, чей исходный контракт NEEDS_PLANNING. Ожидание исправлено по
существующему personal handler и усилено проверками title/category/одногоSENT,
production код для обхода падения не менялся. Финальный16pass/1warning5.99s.
Более широкий local Linux/PG набор: 425passed/2failed/1warning165.26s. Два existing executor/container cases
падают из-за отсутствия docker executable/socket/executor в узком harness;
не отключались и не объявлялись PASS/skipped. Их полный прогон выполняется в CI. Пересекающиеся наборы
и повторные попытки не складывать с полным CI.

Local Docker доступен, endpoint проверен localnpipe. Synthetic PG/Redis отдельно
в acc-f1-latency-dev; опубликованные loopback ports недоступны из Windows.
Тесты выполнены внутри нового exact-head Linux harness image sha256:6aa8601b8850ef578712de37dbd5fb6675d448daef5fa362d6052f07eec073e7,
подключённого только к owned internal network, без Docker socket, host credentials,
VPS или внешних providers. Python base pinned, uv0.12.23/frozen uv.lock. Нативный
Redis shell с CRLF не запустился; только private LF copy для тестового bind,
repo deploy script/production не менялись. Harness первой старой revision не
выдаётся за финальный: final image собран заново из exact HEAD, label не подменялся.

Итоговый [CI271/47837206599](https://github.com/v71369322-lang/ai-command-center/actions/runs/47837206599)
завершился SUCCESS для head6c5853d и actual merge-ref921e6e15; их tree совпадает.
Полный suite: **3696passed/1skipped/1warning, 595.28s**. Отдельно infra1014passed,
speech44passed/0.52s и source-pinned speech image import PASS. Эти наборы не
складывать с полным suite. Local executor cases с отсутствующим Docker теперь
прошли в полном CI с нужными prerequisites; локальные2failures сохранены выше.
Ruff/contracts/web build/current synthetic credential scan PASS; Python/npm/speech
advisories0, Bandit medium/high0, reviewed LOW126. Warning полного pytest —
Starlette TestClient/httpx deprecation; Node runner action deprecations также
остались в CI logs. Один skipped не объявляется выполненным тестом.

Encrypted backup/isolated restore, old-release migration/reconciliation/preservation,
API/worker/web, restart/persistence/cancellation/new-work, SIGKILL/watchdog/resume,
F2 coding repair/replay/mock PR, runtime boundaries, Telegram fake Bot API/PG/Redis/
broker, closed profile/backup/recreate, first-experiment profile и Ubuntu24.04
synthetic operation/prerequisite probes PASS. Никаких реальных AI/provider/PR
публикаций или server acceptance эти synthetic проверки не подтверждают.

Rootful Linux development harness/mock HTTP и CI не подтверждают rootless/systemd/
VPS/phone acceptance и не являются новым live speed measurement. Старые и новые
failed/cancelled runs не заменяются итоговым success. Warnings сохраняются.

## Продолжение и ограничения

Полный audit по каждой реально используемой транзакции остаётся; hint никогда
не разрешает recovery/apply/send. Реальная новая send→reply/server-intake→SENT
скорость **не измерена**. Не обещать31→N seconds по сокращению scan count.
Общий Jarvis этап3 остаётся частичным, дальнейшая память/нагрузка/проактивность
не заменяются бесконечной переработкой speech; модель ASR не менялась.

Далее требуется отдельная exact server preparation PR151: actual predecessor/
journals/runtime/control/CI pins, новые images из final SHA, stock prepare/inspect,
fresh capacity и reviewable activation package. Predecessor40archives/free37749417B
из старого handoff не заменяют новую проверку. Чужие архивы/новые retention/quota
changes или install этим local development заданием не разрешены. Apply только
после конкретного отдельного разрешения и штатных preconditions; merge/paid AI/
Google writes/briefing activation также отдельно. Старый read-only срок истёк.

Результат сохранён отдельно от application HEAD на документационной ветке;
не терять unmerged PR150 ancestor и verified final head при продолжении.
[CI metadata, file pins и границы доказательства](../operations/PR151_CI_2026-12-07.json).
