# QC-PR — Протокол испытаний
**Фактический открытый учебный прогон; не акт приёмки.**

Время UTC: 2026-12-30T17:34:23.450031+00:00
Python: 3.12.0
Команда: `python3 tests/run_acceptance.py`
SHA-256 code/quantity.py: `a0bf9037fc7204ef7be259d37a58a17d4a22be777a6eb5e36bd1ac01646adfb5`
Результат: **13/13**; код завершения 0. Независимая закрытая приёмка не проводилась.

Исходная демонстрация: `python3 code/quantity.py`, журнал 05-WOW-raw-log.txt. Это сравнение двух подготовленных реализаций, не тест реальной Qwen.

|Тест|Требование|Входы|Ожидание|Факт|Итог|
|---|---|---|---|---|---|
|QC-T01|QC-01|24, 12|2|2|PASS|
|QC-T02|QC-02|25, 12|3|3|PASS|
|QC-T03|QC-03|0, 12|0|0|PASS|
|QC-T04|QC-04|-1, 12|ValueError|ValueError|PASS|
|QC-T05|QC-05|10, 0|ValueError|ValueError|PASS|
|QC-T06|QC-06|True, 12|ValueError|ValueError|PASS|
|QC-T07|QC-02|11, 5|3|3|PASS|
|QC-T08|QC-05|10, -2|ValueError|ValueError|PASS|
|QC-T09|QC-06|1.5, 12|ValueError|ValueError|PASS|
|QC-T10|QC-06|10, 3.5|ValueError|ValueError|PASS|
|QC-T11|QC-06|10, True|ValueError|ValueError|PASS|
|QC-T12|QC-06|'10', 12|ValueError|ValueError|PASS|
|QC-T13|QC-06|10, None|ValueError|ValueError|PASS|
