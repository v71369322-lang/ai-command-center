# Голос: объединение проверок с публикацией без кэша аудита

Итог7декабря: [Draft PR150](https://github.com/v71369322-lang/ai-command-center/pull/150),
source `18f8380e688a5fa2a44786279ffc2f815a5eac07`, **CI SUCCESS, НЕ УСТАНОВЛЕНО**.
Ниже — реализация и точные границы; результат CI сохранён отдельным documentation
checkpoint, application HEAD не изменялся после проверенного прогона.

7 декабря 2026. Scope владельца: продолжить разработку после живой проверки PR149.
Локальные edits/tests/commit/Draft PR и итоговый CI; новая установка, merge,
платные AI, Google changes и брифинги не разрешаются. VPS в этом этапе не используется.

## Проблема и изменение

На установленном PR149 один короткий вопрос занял46.335s, сам ASR0.369s. В точно
сопоставленном worker cycle4полных audit checks9.036s/admission5.954s; при доставке
существенны дополнительные проверки/ожидания. Это inclusive интервалы и один
образец; их нельзя складывать или выдавать за SLA.
[Живые доказательства](JARVIS_PR149_VOICE_ACCEPTED_2026-12-07.md).

Изменены только три application modules:

1. После ASR worker больше не закрывает отдельную транзакцию проверки источника
   перед немедленным открытием транзакции публикации. Trusted `before_publish`
   callback выполняет прежние profile/runtime/leadership/epoch и exact source
   fingerprint/state/intent проверки **внутри** полной audit-verified транзакции
   `propose`, под тем же Control lock, перед любыми proposal writes. Число полных
   сканов успешного worker path4→3. Проверка между download и ASR сохранена.
2. Локальный voice read/clarification проверяет прежний `Query.pending`, строит
   ответ через прежний `local_render` и записывает прежний `Query.finish` в одной
   проверенной транзакции collector. Повторный runtime guard перед чтением сохранён.
   Число полных сканов local answer path2→1. Сам collector по-прежнему проверяет
   всю историческую цепочку перед чтением/записью.
3. Calendar path по-прежнему идёт через `telegram_agenda.reply` с независимыми
   проверками до и после внешнего HTTP, без удержания Control lock через сеть.

Это объединение связанных операций под одной блокировкой, не session/TTL cache
и не пропуск проверки истории. `Store.check_audit`, Store.transaction, SQL timeouts,
Control authority, source pinning, lease/fencing, controls-first poll scheduling,
общий delivery budget20, transport send guards и UNCERTAIN не менялись.
Decoder/download/model/configuration и пользовательские подтверждения не менялись.

Проверка source/profile атомарна с publication; ранее между отдельной проверкой
и `propose` оставался промежуток. Прямые trusted callers `propose` без callback
сохраняют прежние audit/source/epoch checks. Callback не приходит из model output,
Telegram или HTTP; это внутренний Python hook worker. Никаких новых полномочий нет.

## База и проверки

Ветка `codex/telegram-audit-latency`, начало от проверенного
`c53eb689fc43b693850841cbb7422460490fd585` (PR149 плюс documentation checkpoints).
Application predecessor PR149/source `3fb1d699065dae01c84f20a5db4a2dd8aae8b27f`.
PR150 зависит от `codex/voice-latency-profiling`, не main: PR149 пока
open/draft/unmerged. Его head/merge-ref45c774a0 проверены, старый CI268 SUCCESS
не заменяет проверку нового source.

Локально: Ruff src/tests/scripts/infra PASS; contracts export check PASS;
55pure tests PASS (2новых rejection-ordering плюс существующие profiling/route/
scheduling tests);9новых PostgreSQL cases collected, **NOT RUN locally**:
DockerDesktopLinuxEngine недоступен. Настоящие PostgreSQL/containers/security/restore
проверки нового source прошли в CI; локальная среда не выдаётся за их выполнение.

Итоговый [CI47750659962/run269](https://github.com/v71369322-lang/ai-command-center/actions/runs/47750659962)
SUCCESS: source `18f8380e688a5fa2a44786279ffc2f815a5eac07`, PR merge-ref
`b939aa9aea2a2d0b08f02da4a8e3f6ea6fe58936`; оба дерева
`632bd8248a5020f67ab245bca5402845ca55af70`. Head/base/merge-ref повторно сверены
после завершения. Оба jobs, speech и synthetic, SUCCESS.

Полный набор **3663passed/1skipped/2warnings**,593.22s. Все11новых случаев
включены (2pure/9PG). Infra1014passed и speech44passed — пересекающиеся отдельные
наборы; их и локальные55 не прибавлять к3663. Два предупреждения сохранены:
Starlette httpx TestClient deprecation и Pydantic task_id alias warning в
существующем owner-password parallel-attempt test. Проверки не отключались.

Python/npm advisories0, Bandit medium/high0;126reviewed LOW findings сохранены.
Contracts/static gates, encrypted isolated restore/audit, actual migration/
reply-loss reconciliation, restart/persistence/cancellation, watchdog/runtime
absence, permissions/mounts, Telegram container/mock Bot API и Ubuntu prerequisite
probes PASS. Mock publisher/AI и rootful CI не подтверждают настоящий AI, публикацию,
rootless/systemd/VPS/phone acceptance.

Новые PG cases проверяют настоящую конкурентную NOWAIT попытку захвата Control
между source proof и publication/local render, обязательную полную проверку каждой
использованной транзакции, однократную публикацию/ответ и no-op replay. Дополнительно:
source/profile changes на границе публикации, реальные исторические повреждения
первого/среднего/последнего audit звена и runtime revocation после аудита до чтения.
Существующие suite cases покрывают stop/epoch/stale/midnight/revision, Calendar HTTP
вне lock, decoder failure, admission contention/retry, source tampering, controls-first,
общий delivery budget и UNCERTAIN.

Здесь не объявлены секунды ускорения: удалены две повторные полные проверки на
успешном локальном voice пути, но latency новой версии требует отдельной exact
установки и свежего owner voice. Synthetic/mock audio или CI не заменяют эту проверку.
Новых сервисов/зависимостей/схем/миграций/permissions нет. Этап3 остаётся частичным.

Следующий этап — отдельный серверный scope на reconciliation/capacity/exact
preparation, затем конкретное разрешение установки подготовленного exact candidate.
Старый read-only или install grant не распространять на новый source. Установленный
PR149 и его recovery evidence остаются последним подтверждённым VPS состоянием.

[Точные CI counts, pins, gates и ограничения](../operations/PR150_CI_2026-12-07.json).
