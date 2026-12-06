# Следующий локальный этап: измерить причины44секунд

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

Итоговый CI нового exact source и merge-ref требуется перед выпуском; результат
будет записан отдельно после завершения. Пока новый код НЕ УСТАНОВЛЕН.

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
