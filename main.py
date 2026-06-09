"""
Практическая работа 2
Тема: Улучшение программы из работы 1:
    - Разбиение кода на функции
    - Разработка оконного интерфейса
    - Форматирование по Google Style Guide
    - Принцип SRP

Функции интерфейса:
    - отображение списка объектов в виде таблицы
    - добавление объекта
    - удаление выделенного объекта
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import date
from typing import List

# Импортируем модель из отдельного модуля
from model import Income, load_incomes_from_file, parse_income_from_string


class IncomeApp:
    """
    Главный класс приложения. Отвечает только за GUI и взаимодействие с пользователем.
    Логика работы с данными делегируется модели (класс Income и функции парсинга).
    """

    def __init__(self, root: tk.Tk, data_file: str):
        """
        Инициализация приложения.
        Аргументы:
            root: корневое окно tkinter
            data_file: путь к файлу с исходными данными
        """
        self.root = root
        self.data_file = data_file
        self.incomes: List[Income] = []  # список всех доходов

        # Настройка окна
        self.root.title("Учёт доходов - Практическая работа 2")
        self.root.geometry("600x400")
        self.root.resizable(True, True)

        # Загрузка данных из файла
        self.load_initial_data()

        # Создание интерфейса
        self.create_widgets()

        # Обновление таблицы
        self.refresh_table()

    def load_initial_data(self):
        """Загружает данные из файла при запуске."""
        try:
            self.incomes = load_incomes_from_file(self.data_file)
        except FileNotFoundError:
            messagebox.showerror("Ошибка", f"Файл {self.data_file} не найден.")
            self.incomes = []
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить данные: {e}")
            self.incomes = []

    def create_widgets(self):
        """Создаёт все виджеты интерфейса."""
        # Фрейм для таблицы (с прокруткой)
        frame_tree = ttk.Frame(self.root)
        frame_tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Создаём Treeview (таблицу)
        self.tree = ttk.Treeview(frame_tree, columns=Income.get_headers(), show="headings")

        # Настройка заголовков и ширины столбцов
        for col in Income.get_headers():
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor=tk.W)

        # Добавляем вертикальную полосу прокрутки
        scrollbar = ttk.Scrollbar(frame_tree, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Фрейм для кнопок
        frame_buttons = ttk.Frame(self.root)
        frame_buttons.pack(fill=tk.X, padx=10, pady=10)

        btn_add = ttk.Button(frame_buttons, text="Добавить доход", command=self.add_income)
        btn_add.pack(side=tk.LEFT, padx=5)

        btn_delete = ttk.Button(frame_buttons, text="Удалить выделенный", command=self.delete_selected)
        btn_delete.pack(side=tk.LEFT, padx=5)

        btn_exit = ttk.Button(frame_buttons, text="Выход", command=self.root.quit)
        btn_exit.pack(side=tk.RIGHT, padx=5)

    def refresh_table(self):
        """Обновляет содержимое таблицы на основе self.incomes."""
        # Очищаем старые данные
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Добавляем все доходы в таблицу
        for inc in self.incomes:
            self.tree.insert("", tk.END, values=inc.to_tuple())

    def add_income(self):
        """
        Открывает диалог для добавления нового дохода.
        Пользователь вводит строку в том же формате, что и в файле.
        """
        input_str = simpledialog.askstring(
            "Добавление дохода",
            "Введите данные в формате:\nincome ГГГГ.ММ.ДД \"источник\" сумма\n\nПример:\nincome 2024.03.28 \"cafe\" 890",
            parent=self.root
        )
        if not input_str:
            return  # пользователь отменил

        try:
            new_income = parse_income_from_string(input_str.strip())
            self.incomes.append(new_income)
            self.refresh_table()
            messagebox.showinfo("Успех", "Доход добавлен.")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Неверный формат строки.\nПодробности: {e}")

    def delete_selected(self):
        """Удаляет выделенный в таблице объект."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Предупреждение", "Ничего не выделено.")
            return

        # Получаем индекс выделенного элемента
        # В Treeview элементы хранятся в порядке вставки. Удаляем по индексу.
        # Проще: сопоставить выделенный id с позицией в self.incomes
        for item in selected:
            # Получаем значения из таблицы
            values = self.tree.item(item, "values")
            # Ищем соответствующий объект в списке (по дате, источнику, сумме)
            for i, inc in enumerate(self.incomes):
                if inc.to_tuple() == tuple(values):
                    del self.incomes[i]
                    break

        self.refresh_table()
        messagebox.showinfo("Успех", "Элемент удалён.")


def main():
    """Точка входа в программу."""
    root = tk.Tk()
    app = IncomeApp(root, "data.txt")
    root.mainloop()


if __name__ == "__main__":
    main()