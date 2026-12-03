# Jarvis: ограниченная доработка сетевой устойчивости

Исторический локальный/CI этап. После нового отдельного согласия владельца
PR145 установлен: [актуальное состояние и проверка](JARVIS_TELEGRAM_POLL_RECOVERY_INSTALLED_2026-12-03.md).
Прежние границы ниже не выдаются за разрешение последующих серверных действий.

Задание владельца «Продолжай доделывать» после установленного PR144: следующий
приоритет — восстановление при временном сбое Telegram. Разрешены локальные
edits/tests/commits/Draft PR. Новый deployment, VPS, Google/paid calls, merge,
смена RestartPolicy/доступов/архивов/брифингов не входят. Старое install окно PR144
не переносить на новую версию. Fresh VPS reconciliation в этом этапе не выполнялась.

База: установленный source d4445ac/PR144 плюс проверенные docs evidencec4cdd9c.
Отдельная ветка codex/telegram-poll-recovery; PR должен зависеть от unmerged
codex/memory-pagination, не main. Origin/main после fetchf5ff8b2757b1b759b08a173fdac9d3e51f84d227.
PR144/HEAD/merge и успешный CI46848562828 сверены до начала; это доказательство
родительского выпуска, не CI нового кода.

Изменены только service recovery, типизация transport failures и правдивый health.
Один процесс/существующая advisory leadership, private binding, audit и durable
inbox/outbox сохраняются. Assistant-only CLI отдельно включает чтение с bounded
частотой2/4/8/16/30секунд для точно classified transient ошибок getMe/webhook/poll.
Число попыток не ограничено, права/credential/DB/lock/permanent/security failures
не восстанавливаются бесконечно. Health в ожидании — degraded/не connected.
Writes/uncertain deliveries не переотправляются, новые бизнес-полномочия не выданы.

Локально47pure cases PASS,17real-PG cases только collected, **PG NOT RUN**:
Docker engine недоступен. Ruff/API+coding contracts PASS. Итого64новых случая;
итоговый CI проверен отдельно ниже. Не складывать pure/PG с общим набором CI
и не считать mock настоящим Telegram или VPS.

## Итоговый точный CI

Draft PR145, source `8210f7ecd96d832aa018ccb79065f58ba93e1e35`,
merge `63196082cde3eb5caba3da5023f328dfe52a0a52`; оба tree
`5ea214ab9e78e2c6d783c5c228df7323f61d5ed9`. HEAD/base/merge повторно проверены.
CI47036170026/run261 SUCCESS: **3528passed/1skipped/2warnings за570.72с**.
Все64новых случая входят в полный нефильтрованный tests/ запуск, новые tests не
имеют skip markers; локальные47/infra1014/speech44 пересекаются и не прибавляются.
Real PG/mock протокол прошёл startup/poll transport/503/429 recovery после4ошибок,
permanent401/403/409, stop/revoke/rotation/leadership barriers и uncertain-send-once.
Новых failed/retried/superseded CI runs этого source нет.

Python/npm advisories0, Bandit0MED-HIGH/125retained reviewedLOW. Ruff/contracts/
diff/current-secret guard PASS. Test warnings сохранены: Starlette TestClient/httpx
и Pydantic unsupported Field alias в существующем parallel owner-password тесте.
Также сохранены Actions Node20→forced24/punycode, pip root-user/audit hash notices
и Docker warning по имени HF_HUB_DISABLE_IMPLICIT_TOKEN (disable flag, не secret).
Encrypted isolated audit restore, rootful transition/reply-loss/reconcile,
restart/persistence/permissions/container/web/Ubuntu prerequisites PASS.
Это не rootless/systemd/VPS/phone/ASR proof и не гарантия длительного uptime.
[Проверяемый CI](../operations/PR145_CI_2026-12-03.json).

Изменений сервера, live Telegram sends, Calendar/paid API, schedules0.
Живым последним проверенным выпуском остаётся PR144/3December03:22UTC; это
датированное evidence, не новое подтверждение доступности сервера сейчас.

Для будущего конкретного выпуска: fresh reconciliation текущего PR144/VERIFIED
journals/source/runtime/capacity; exact-source images и штатные prepare/inspect,
защищённый PC package, новое точное approval/install/postcheck, pre/post backups+
rootless audit restores. Сохранить все37архивов и quota512MiB; измерить запас заново.
Acceptance без искусственного отключения production сети: owner /help и сохранение/
архив одной публичной заметки, health/heartbeats/другие сервисы/реальные данные,
неизменная старая UNCERTAIN delivery. Transient fault injection доказать в CI;
не ломать production сеть и не симулировать пропавший ответ реальному sendMessage.
При неоднозначном apply сначала reconcile фактического результата, не повторять.
Долгий uptime, phone acoustic quality и устранение неизвестной внешней причины
сбоя отдельно не заявляются. Общий этап3 остаётся частичным.

[Поведение и границы](../telegram/POLL_NETWORK_RECOVERY.md) ·
[Установленный родитель](JARVIS_MEMORY_PAGES_INSTALLED_2026-12-03.md).
