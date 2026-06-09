"""
Модель данных для практической работы 2.
Содержит класс Income и функции для работы с данными.
"""

from dataclasses import dataclass
from datetime import date
from typing import List


@dataclass
class Income:
    """
    Класс, представляющий доход.
    Атрибуты:
        date: дата получения дохода
        source: источник дохода (строка)
        amount: сумма дохода (целое число)
    """
    date: date
    source: str
    amount: int

    def to_tuple(self):
        """Возвращает кортеж для отображения в таблице (порядок: дата, источник, сумма)."""
        return (self.date.strftime('%Y.%m.%d'), self.source, str(self.amount))

    @staticmethod
    def get_headers():
        """Возвращает заголовки столбцов таблицы."""
        return ("Дата", "Источник", "Сумма")


def parse_date(date_str: str) -> date:
    """
    Преобразует строку с датой формата 'ГГГГ.ММ.ДД' в объект date.
    Аргументы:
        date_str: строка с датой, например '2024.03.28'
    Возвращает:
        объект date
    """
    parts = date_str.split('.')
    return date(int(parts[0]), int(parts[1]), int(parts[2]))


def parse_string_property(token: str) -> str:
    """
    Удаляет кавычки вокруг строкового свойства.
    """
    if token.startswith('"') and token.endswith('"'):
        return token[1:-1]
    return token


def parse_income_from_string(line: str) -> Income:
    """
    Парсит строку и создаёт объект Income.
    Формат строки: доход <дата> <источник_в_кавычках> <сумма>
    Пример: income 2024.03.28 "flower shop" 1200
    """
    tokens = line.split()
    # tokens[0] - тип ('income') - не используется
    date_str = tokens[1]
    source_token = tokens[2]
    amount_str = tokens[3]

    dt = parse_date(date_str)
    source = parse_string_property(source_token)
    amount = int(amount_str)

    return Income(date=dt, source=source, amount=amount)


def load_incomes_from_file(filepath: str) -> List[Income]:
    """
    Загружает объекты Income из файла.
    Каждая строка файла должна соответствовать формату parse_income_from_string.
    """
    incomes = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:  # пропускаем пустые строки
                inc = parse_income_from_string(line)
                incomes.append(inc)
    return incomes