# Готовые ответы перед фоновым сбором уведомлений

Следующий ограниченный локальный этап после установленного PR138/3cf2e05.
Новая версия не установлена; действующий cap512MiB/VERIFIED/OPEN120 остаётся
последним проверенным серверным состоянием, новая live сверка в этом этапе не выполнялась.

В poll_once после всех входящих команд готовые durable replies ожидали
collect_results — проверки журнала и сбора напоминаний/уведомлений. Исправление
в assistant-only режиме сначала выпускает существующие FIFO ответы через тот же
deliver_one, затем собирает фоновые результаты и выпускает их в оставшийся бюджет.
Суммарный лимит20, входящие controls-before-sends, audit/source/recipient/guard,
revocation и UNCERTAIN/no retry сохраняются. Никакого кэширования/сокращения
полного audit, второго sender/poller или нового разрешения нет. Developer mode
сохраняет прежний порядок. Пустой poll не получает дополнительный drain.

Protocol tests проверяют готовые ответы до collector, сохранение /stop до отправки,
отказ collector после отправки без повторной доставки при restart, доставку новых
background replies в общий20budget с переносом остатка на следующий poll и прежний
developer порядок. Требуются реальные синтетические PG + mock HTTP.
Локально Windows Docker engine недоступен: PG проверки не объявлять passed.
Локально Ruff/diff PASS;37pure passed/6Linux filesystem skipped, наборы перекрываются.
Итоговый exact CI46350617717 **SUCCESS**:3306passed/1skipped/1warning за792.00с.
Четыре новых PG/mock cases входят в полный набор; infra1014/speech44/local37
к нему не прибавляются. Прежний Starlette TestClient/httpx deprecation warning
не скрыт. Python/npm advisories0, Bandit0MED/HIGH/125 reviewed LOW. Сборка web,
browser tests, rootful isolated restore/restart/persistence/permissions и Ubuntu
prerequisites PASS; это не новая live VPS acceptance или ASR проверка.
HEAD `c18426688eb8e3d3dbb9c9f1e14df55b53463c40`, PR139 merge-ref
`c26d2270431e7990e960ac38199d69500cf6f92c`, одинаковое дерево
`442f8c69d37692899e2c2f75083f28de775184ca`; source после CI не менялся.
[Проверяемые итоги](../operations/PR139_CI_2026-11-30.json).

Результат PR138 остаётся единственной live метрикой: заметки6.157–9.237с обработки,
42.865с вся серия, служебные ответы до28.005с. Новая scheduling правка не доказывает
другую live скорость. Transient strict heartbeat maintenance RuntimeError при
прошлой установке не получил доказанной внутренней причины. Из кода подтверждено:
Engine скрывает stderr, возвращая local_runtime_command_failed; сам отдельный
strict diagnostic прошёл. Не выдавать эту scheduling правку за исправление причины
того сбоя. Следующее расследование — безопасная классификация ошибки без credentials
и воспроизведение на синтетической среде; не ослаблять45s/source/profile checks.

Никаких новых VPS/provider/Calendar/Telegram calls, paid AI, merge/deployment,
брифингов, изменений других проектов. Установка нового SHA потребует отдельного
конкретного разрешения после успешного CI и подготовки exact пакета.

Отдельная docs evidence branch `codex/reply-collection-evidence` обновляет
[общий маршрут](../jarvis-2/ROADMAP.md): базовые функции этапа3 уже установлены,
автобрифинги off; следующий ограниченный продуктовый результат — обзор нагрузки
по имеющимся задачам без выдуманных часов/дат. Это критерии будущей реализации,
не новая команда и не разрешение на следующий deployment. Code PR139 остаётся
Draft/unmerged, базаPR138 сохранена; новую серверную подготовку здесь не делали.
