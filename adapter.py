# adapter.py
import curses
class CursesAdapter():

    def __init__(self, stdscr):
        self.stdscr = stdscr
        curses.noecho()# Выключаем автоматический вывод нажатых клавиш на экран
        curses.cbreak()# Режим "мгновенного" реагирования: клавиши доступны сразу, без нажатия Enter
        self.stdscr.keypad(True)# Разрешаем обработку спецклавиш

    def clear(self):# Полностью очищает виртуальное окно от всех символов
        self.stdscr.clear()

    def print_at(self, y: int, x: int, text: str):
        try:
            # Защита от записи за пределы экрана
            max_y, max_x = self.stdscr.getmaxyx()# Получаем текущий размер окна
            if 0 <= y < max_y and 0 <= x < max_x:# Проверяем, попадают ли координаты в экран
                available_len = max_x - x# Считаем, сколько места осталось до правого края
                self.stdscr.addstr(y, x, text[:available_len])# Рисуем текст
        except curses.error:
            pass#игнорируем ошибку

    def get_key(self) -> int:
        return self.stdscr.getch()# Ждет нажатия клавиши и возвращает её числовой код

    def refresh(self):
        self.stdscr.refresh()# Переносит все изменения из буфера на реальный физический экра

    def get_dims(self) -> tuple:
        return self.stdscr.getmaxyx()# Возвращает кортеж окна