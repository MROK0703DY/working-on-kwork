"""
Вывод времени без импорта модуля time
"""

from datetime import datetime
import sys
from babel.dates import format_datetime

# Принудительно настраиваем вывод PyCharm/Windows на UTF-8
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


def p(*args):
    print(*args)


def get_ru_date_string():
    now = datetime.now()

    # Шаблон форматирования (Babel использует стандарт CLDR):
    # d - день, MMMM - месяц (полный, в родительном падеже), yyyy - год
    # HH:mm:ss - время, EEEE - день недели полностью
    pattern = "dd MMMM yyyy HH:mm:ss EEEE"

    # Babel сам переведет всё на русский язык в UTF-8
    return format_datetime(now, format=pattern, locale="ru_RU")


# Main program starts here
i = "Ingwar"

if __name__ == "__main__":
    print()
    print('\033[33mТекущая директория и файл:\033[0m')
    p()
    p(__file__)
    p()
    # Вывод красивой строки
    print(f"\033[1;31m {get_ru_date_string()} \033[0m")
    p()
