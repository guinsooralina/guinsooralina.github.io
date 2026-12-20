# SoapUI. SOAP-сервисы Банка России

**Иванова Алина Даниловна** · ИВТ-1.2 · `1155283` · [Задание в Moodle](https://moodle.herzen.spb.ru/mod/assign/view.php?id=1330938)

[Проект SoapUI](project.xml) · [WSDL Банка России](https://www.cbr.ru/DailyInfoWebServ/DailyInfo.asmx?WSDL)

Заявка на покупку 100 USD требует рублёвой оценки по последнему опубликованному курсу. В SoapUI 5.8.0 откройте File → Import Project, выберите project.xml и запустите целиком TestCase **Currency quote** в наборе SOAP. Требуется curl в PATH. Два Groovy Script шага передают SOAP 1.1 через системный curl, поскольку встроенная Java не распознала цепочку сертификата сервиса. Проверка TLS включена.

1. Publication date вызывает GetLatestDate, проверяет отсутствие SOAP Fault, формат и корректность даты. Сохраняет дату в контексте теста.
2. Quote for 100 USD передаёт эту дату в GetCursOnDateXML, ищет USD, делит Vcurs на Vnom и проверяет положительность результата. Затем умножает его на 100.

При запуске получена дата 19.12.2026 и сумма 8 344,58 ₽. Курс меняется, поэтому фиксированная сумма не входит в условия проверки. [Журнал запуска](run.txt).
