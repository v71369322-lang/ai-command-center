# Голос: объединение проверок с публикацией без кэша аудита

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
Новый PR должен зависеть от `codex/voice-latency-profiling`, не main: PR149 пока
open/draft/unmerged. Его head/merge-ref45c774a0 проверены, старый CI268 SUCCESS
не заменяет проверку нового source.

Локально: Ruff src/tests/scripts/infra PASS; contracts export check PASS;
55pure tests PASS (2новых rejection-ordering плюс существующие profiling/route/
scheduling tests);9новых PostgreSQL cases collected, **NOT RUN locally**:
DockerDesktopLinuxEngine недоступен. Полный PostgreSQL/containers/security/restore
результат нового source должен прийти из CI, он пока PENDING.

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

Перед выпуском: сверить final source/merge-ref CI, затем отдельный серверный scope
на reconciliation/capacity/exact preparation и конкретное разрешение установки.
Старый read-only или install grant не распространять на новый source. Установленный
PR149 и его recovery evidence остаются последним подтверждённым VPS состоянием.
