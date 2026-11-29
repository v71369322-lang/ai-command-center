# Ранние ответы на пачку личных сообщений

29 ноября: локальная реализация после установленного PR136 (`bf622ca`).
Пока НЕ УСТАНОВЛЕНА; точный CI и итоговый SHA будут сверены отдельно.

В live acceptance PR136 первые четыре простых ответа заняли7.989–15.924s от
серверного intake до SENT,19-командная серия — median20.19/max63.71s. Это не
полный end-to-end замер и не доказательство одной причины. В коде найдено
дополнительное ожидание: receive всей пачки предшествовал первому deliver_one.

Только при `F1_ASSISTANT_ONLY=1` и после проверки **всей** полученной пачки через
настоящий owner/private-chat/text normalizer разрешён ранний drain. Допустимы
только `capture` и `calendar_agenda`. После каждого receive вызывается прежний
deliver_one: один ранее сохранённый FIFO ответ, прежде чем начать следующий
handler. Чтение календаря не порождает write или AI. Legacy developer mode сохранён.

Любой `/stop`, resume/другой control, callback, неподходящий intent, чужой sender,
группа, forward, секрет или неправильный update order выключает ранний drain
для **всей** пачки. Сначала остаётся прежняя обработка inbound controls, потом
send. Сам normalizer не записывает данные и не выдаёт полномочий. Проверки F1,
полный audit, guard/leadership/revocation/body/recipient/source и durable uncertainty
в deliver_one не меняются. UNCERTAIN не повторяется; общая квота20deliveries
на цикл включает как ранний, так и финальный drain и старый backlog.

Нового sender, потока, poller, сервиса, внешнего доступа, уведомления-пустышки или
платного вызова нет. Порядок исполнения handlers и FIFO outbox сохранён. Ранний
send может сам ждать HTTP; восстановление pending и серия с controls по-прежнему
могут задерживать ответы. Полный исторический audit не кэшируется и не отключён.
До установки нельзя утверждать, что live latency улучшена или дан SLA.

Проверки: offline eligibility с настоящим normalizer; PG/mock-HTTP protocol cases
показывают первый SENT до второго handler, поздний control до sends, единый
20-delivery бюджет, guard loss и UNCERTAIN без повторов. Искусственный sleep или
mock HTTP не объявляется настоящим Telegram замером.
