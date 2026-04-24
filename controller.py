# controller.py
import curses
from enum import Enum, auto


class EditorMode(Enum):
    NORMAL = auto()
    INSERT = auto()
    COMMAND = auto()
    SEARCH = auto()
    SEARCH_BACK = auto()
    REPLACE_ONCE = auto()


class EditorController:
    def __init__(self, model, view, adapter):
        self.model = model
        self.view = view
        self.adapter = adapter
        self.mode = EditorMode.NORMAL
        self.running = True

        self.command_buffer = ""  # Для ввода ":" "/" "?"
        self.number_buffer = ""  # Для ввода повторителей
        self.pending_operator = None  # Для ожидания следующей буквы
        self.show_help = False

    def run(self):
        while self.running:
            # Имя режима
            if self.show_help: mode_str = "HELP"
            elif self.mode == EditorMode.NORMAL and self.pending_operator:
                mode_str = f"OP-{self.pending_operator}"
            else: mode_str = self.mode.name

            self.view.render(self.model, mode_str, self.command_buffer, self.show_help)# 1. Просим Представление нарисовать экран
            key = self.adapter.get_key()# 2. Ждем нажатия клавиши

            if self.show_help:
                self.show_help = False
                continue

            self.handle_input(key)# 3. Обрабатываем нажатие

    def handle_input(self, key):
        if self.mode == EditorMode.NORMAL:
            self.handle_normal(key)
        elif self.mode == EditorMode.INSERT:
            self.handle_insert(key)
        elif self.mode == EditorMode.COMMAND:
            self.handle_command_line(key)
        elif self.mode in [EditorMode.SEARCH, EditorMode.SEARCH_BACK]:
            self.handle_search_input(key)
        elif self.mode == EditorMode.REPLACE_ONCE:
            # Режим r: заменяем символ и выходим
            try:
                char = chr(key)
                if char.isprintable():
                    self.model.replace_char(char)
            except:
                pass
            self.mode = EditorMode.NORMAL

    def handle_normal(self, key):
        # Обработка ESC
        if key == 27:
            self.number_buffer = ""
            self.pending_operator = None
            return

        # Набор цифр для повторителя или перехода
        if 48 <= key <= 57:  # 0-9
            # 0 также может быть и началом строки
            if key == 48 and not self.number_buffer:
                self.model.cx = 0
            else:
                self.number_buffer += chr(key)
            return

        # Множитель действия
        count = int(self.number_buffer) if self.number_buffer else 1

        # Обработка ожидающих операторов (d...)
        if self.pending_operator:
            self.handle_operator(key, count)
            self.number_buffer = ""
            self.pending_operator = None
            return

        # Основные команды
        # Перемещение
        if key in (ord('h'), curses.KEY_LEFT): # LEFT
            self.model.cx = max(0, self.model.cx - count)
        elif key in (ord('l'), curses.KEY_RIGHT):  # RIGHT
            sz = self.model.current_line().size()
            self.model.cx = min(sz, self.model.cx + count)
        elif key in (ord('j'), curses.KEY_DOWN):  # DOWN
            for _ in range(count):
                if self.model.cy < len(self.model.lines) - 1:
                    self.model.cy += 1
            self._clamp_cx()
        elif key in (ord('k'), curses.KEY_UP):  # UP
            self.model.cy = max(0, self.model.cy - count)
            self._clamp_cx()

        elif key == ord('^'):
            self.model.cx = 0
        elif key == ord('$'):
            self.model.move_line_end()

        elif key == ord('w'):
            for _ in range(count): self.model.move_word_right()
        elif key == ord('b'):
            for _ in range(count): self.model.move_word_left()

        elif key == ord('G'):  # G or NG
            if self.number_buffer:  # если NG, тогда на строку N
                target = min(len(self.model.lines), max(1, count))
                self.model.cy = target - 1
            else:  # если просто G, то в конец файла
                self.model.cy = len(self.model.lines) - 1
            self.model.cx = 0
            self.number_buffer = ""
            return

        elif key == ord('g'):
            self.model.cy = 0
            self.model.cx = 0

        elif key == curses.KEY_PPAGE:  # Page UP
            self.model.cy = max(0, self.model.cy - 10)  # 10 строк или высота экрана
        elif key == curses.KEY_NPAGE:  # Page DOWN
            self.model.cy = min(len(self.model.lines) - 1, self.model.cy + 10)

        # Редактирование
        elif key == ord('x'):
            for _ in range(count): self.model.delete_char_under()

        elif key == ord('r'):
            self.mode = EditorMode.REPLACE_ONCE

        elif key == ord('d'):
            self.pending_operator = 'd'
            return

        elif key == ord('y'):
            self.pending_operator = 'y'
            return

        elif key == ord('p'):
            self.model.paste_after()

        # Ввод
        elif key == ord('i'):
            self.mode = EditorMode.INSERT
        elif key == ord('I'):  # К старту строки и в Insert
            self.model.cx = 0
            self.mode = EditorMode.INSERT
        elif key == ord('A'):  # К концу строки и в Insert
            self.model.cx = self.model.current_line().size()
            self.mode = EditorMode.INSERT
        elif key == ord('S'):  # Очистить строку и в Insert
            self.model.current_line().clear()
            self.model.cx = 0
            self.model.set_modified()
            self.mode = EditorMode.INSERT

        # Поиск и команды
        elif key == ord('/'):
            self.mode = EditorMode.SEARCH
            self.command_buffer = ""
        elif key == ord('?'):
            self.mode = EditorMode.SEARCH_BACK
            self.command_buffer = ""
        elif key == ord('n'):
            self.model.find_next()
        elif key == ord('N'):
            self.model.find_prev()
        elif key == ord(':'):
            self.mode = EditorMode.COMMAND
            self.command_buffer = ""

        # Сброс буфера после успешной простой команды
        self.number_buffer = ""

    def handle_operator(self, key, count):
        op = self.pending_operator
        # d + d
        if op == 'd' and key == ord('d'):
            for _ in range(count): self.model.delete_line()
        # d + w
        elif op == 'd' and key == ord('w'):
            self.model.delete_word_under()  # =diw
        # y + y
        elif op == 'y' and key == ord('y'):
            self.model.yank_line()
        # y + w
        elif op == 'y' and key == ord('w'):
            self.model.yank_word()

    # Магнит на конец строки при переходе
    def _clamp_cx(self):
        sz = self.model.current_line().size()
        if self.model.cx > sz: self.model.cx = sz

    # Обработка режимов ввода текста
    def handle_insert(self, key):
        if key == 27:  # ESC
            self.mode = EditorMode.NORMAL
            if self.model.cx > 0: self.model.cx -= 1
        elif key in (curses.KEY_BACKSPACE, 127, 8):
            self.model.delete_char_back()
        elif key == 10:  # Enter
            self.model.split_line()
        else:
            try:
                char = chr(key)
                if char.isprintable():
                    self.model.insert_char(char)
            except:
                pass

    # Поиск
    def handle_search_input(self, key):
        if key == 10:  # Enter
            direction = 1 if self.mode == EditorMode.SEARCH else -1
            self.model.start_search(self.command_buffer, direction)
            self.mode = EditorMode.NORMAL
            self.command_buffer = ""
        elif key == 27:
            self.mode = EditorMode.NORMAL
            self.command_buffer = ""
        elif key in (curses.KEY_BACKSPACE, 127, 8):
            self.command_buffer = self.command_buffer[:-1]
        else:
            try:
                self.command_buffer += chr(key)
            except:
                pass

    # Командная строка (:)
    def handle_command_line(self, key):
        if key == 10:  # Execute
            self.execute_command(self.command_buffer)
            self.mode = EditorMode.NORMAL
            self.command_buffer = ""
        elif key == 27:
            self.mode = EditorMode.NORMAL
            self.command_buffer = ""
        elif key in (curses.KEY_BACKSPACE, 127, 8):
            self.command_buffer = self.command_buffer[:-1]
        else:
            try:
                self.command_buffer += chr(key)
            except:
                pass

    def execute_command(self, cmd):
        parts = cmd.split()
        if not parts: return

        c = parts[0]
        arg = parts[1] if len(parts) > 1 else None

        if c == "q":
            if self.model.is_modified:
                pass
            else:
                self.running = False
        elif c == "q!":
            self.running = False
        elif c == "w":
            self.model.save_to_file(arg)
        elif c == "wq" or c == "x":
            if self.model.save_to_file(arg):
                self.running = False
        elif c == "wq!":
            self.model.save_to_file(arg)
            self.running = False
        elif c == "o" and arg:
            self.model.load_from_file(arg)
        elif c == "number" or c.isdigit():
            # Переход на строку
            try:
                line_num = int(c) if c.isdigit() else int(arg)
                target = min(len(self.model.lines), max(1, line_num))
                self.model.cy = target - 1
            except:
                pass
        elif c == "h":
            self.show_help = True