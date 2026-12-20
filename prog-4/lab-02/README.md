# Лабораторная работа 2. Паттерн «Декоратор»

[Условие](https://gist.github.com/nzhukov/2837967726ee0dd1a374d871936891d8) · [Код](main.py) · [Тесты](test_formats.py)

Абстрактный класс Component задаёт операции получения словаря, вывода и сохранения. CurrencySource выбирает Value за номинал из ежедневной JSON-сводки. Каждый декоратор получает словарь через общий метод rates и задаёт своё представление через operation. При вложении формат определяет внешняя обёртка. Повторный разбор уже сформированного текста не требуется.

Из папки работы запустите на Python 3.11+ в виртуальном окружении

```sh
python -m pip install -r requirements.txt
python -m unittest -v
```

Пример для Python с подключением к сети

```python
from main import CurrencySource, JsonDecorator, CsvDecorator, YamlDecorator

source = CurrencySource(["USD", "EUR"])
JsonDecorator(source).save("rates.json")
YamlDecorator(source).save("rates.yaml")
CsvDecorator(source).save("rates.csv")
```

Каждый вызов operation или save запрашивает свежую сводку. Ошибки HTTP передаются вызывающему коду. Неизвестный код вызывает KeyError, неверные данные — ValueError. До успешного получения данных файл не открывается.
