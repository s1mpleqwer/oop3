# model.py
import os
import MyString as ms


class WorkingModel:

    # Инициализация и работа с файлами
    def __init__(self, filename=None):
        self.filename = filename or "Untitled"
        self.lines = [ms.MyString("")] # Модель САМА создает объекты MyString внутри себя
        self.cy = 0
        self.cx = 0
        self.clipboard = None# Буфер обмена (для команд yy, dd, p)
        self.last_search = ""# Последний поисковый запрос
        self.search_direction = 1  # 1 = вперёд, -1 = назад
        self.is_modified = False# Флаг: были ли изменения в файле


#Открывает файл, читает его построчно и для каждой строки создает новый объект ms.MyString.
    def load_from_file(self, filename):
        if not os.path.exists(filename):
            self.filename = filename
            self.lines = [ms.MyString("")]
            self.is_modified = False
            return False

        self.filename = filename
        self.lines = []
        try:
            # При загрузке Модель порождает новые объекты MyString
            with open(filename, 'r', encoding='utf-8') as f:
                for line in f:
                    self.lines.append(ms.MyString(line.rstrip('\n')))
        except:
            self.lines = [ms.MyString("")]
        if not self.lines: self.lines = [ms.MyString("")]
        self.is_modified = False
        return True

    def save_to_file(self, filename=None):
        target = filename if filename else self.filename
        try:
            with open(target, 'w', encoding='utf-8') as f:
                for line in self.lines:
                    f.write(line.c_str() + '\n')
            if not filename:
                self.is_modified = False
                self.filename = target
            return True
        except:
            return False

    # Вспомогательные методы
    def current_line(self):
        return self.lines[self.cy]

    def set_modified(self):
        self.is_modified = True #Включает флажок в статус-баре, когда я что-то напечатал

    # Редактирование
    def insert_char(self, char):
        self.lines[self.cy].insert_chars(self.cx, 1, char)
        self.cx += 1
        self.set_modified()

    def replace_char(self, char):  # r
        line = self.current_line()
        if self.cx < line.size():
            line.erase(self.cx, 1)# wrapper
            line.insert_chars(self.cx, 1, char)
            self.set_modified()

    def delete_char_back(self):  # Backspace
        if self.cx > 0:
            self.lines[self.cy].erase(self.cx - 1, 1)
            self.cx -= 1
            self.set_modified()
        elif self.cy > 0:
            current = self.lines[self.cy]
            prev = self.lines[self.cy - 1]
            self.cx = prev.size()
            prev.append(current)
            self.lines.pop(self.cy)
            self.cy -= 1
            self.set_modified()

    def split_line(self):  # Enter
        current = self.lines[self.cy]
        sz = current.size()
        if self.cx >= sz:
            tail = ms.MyString("")
        else:
            tail = current.substr(self.cx)
            current.erase(self.cx, sz - self.cx)
        self.lines.insert(self.cy + 1, tail)
        self.cy += 1
        self.cx = 0
        self.set_modified()

    def delete_char_under(self):  # x
        line = self.lines[self.cy]
        if self.cx < line.size():
            line.erase(self.cx, 1)
            self.set_modified()

    def delete_line(self):  # dd
        if len(self.lines) > 0:
            self.clipboard = ms.MyString(self.lines[self.cy])  # Копируем при удалении
            if len(self.lines) > 1:
                self.lines.pop(self.cy)
                if self.cy >= len(self.lines):
                    self.cy = len(self.lines) - 1
            else:
                self.lines[0].clear()
            self.cx = 0
            self.set_modified()

    def paste_after(self):  # p
        if self.clipboard:
            new_line = ms.MyString(self.clipboard)
            self.lines.insert(self.cy + 1, new_line)
            self.cy += 1
            self.cx = 0
            self.set_modified()

    def yank_line(self):  # yy
        self.clipboard = ms.MyString(self.lines[self.cy])

    # Перемещение курсора в конец слова
    def _is_space(self, char):
        return char == ' ' or char == '\t'

    def move_word_right(self):  # w
        line = self.current_line()
        sz = line.size()
        if sz == 0: return

        while self.cx < sz and self._is_space(line[self.cx]):
            self.cx += 1
            if self.cx >= sz:  # Переход на след строку
                if self.cy < len(self.lines) - 1:
                    self.cy += 1
                    self.cx = 0
                    line = self.current_line()
                    sz = line.size()
                else:
                    return

        while self.cx < sz and not self._is_space(line[self.cx]):
            self.cx += 1

    def move_line_end(self):  # $
        sz = self.current_line().size()
        if sz > 0:
            self.cx = sz
        else:
            self.cx = 0

    def move_word_left(self):  # b
        line = self.current_line()
        if self.cx == 0:
            if self.cy > 0:
                self.cy -= 1
                self.cx = self.lines[self.cy].size()
                line = self.current_line()
            else:
                return

        while self.cx > 0 and self._is_space(line[self.cx - 1]):
            self.cx -= 1

        while self.cx > 0 and not self._is_space(line[self.cx - 1]):
            self.cx -= 1

    def delete_word_under(self):  # diw
        line = self.current_line()
        sz = line.size()
        if sz == 0: return

        start = self.cx
        end = self.cx

        while start > 0 and not self._is_space(line[start - 1]):
            start -= 1

        while end < sz and not self._is_space(line[end]):
            end += 1

        while end < sz and self._is_space(line[end]):
            end += 1

        count = end - start
        if count > 0:
            self.clipboard = line.substr(start)
            line.erase(start, count)
            self.cx = start
            self.set_modified()

    def yank_word(self):  # yw
        line = self.current_line()
        sz = line.size()
        start = self.cx
        end = self.cx

        while end < sz and not self._is_space(line[end]):
            end += 1

        res = ""
        for i in range(start, end):
            res += line[i]
        self.clipboard = ms.MyString(res)

    # Поиск
    def find_next(self):  # n
        self._find_generic(self.search_direction)

    def find_prev(self):  # N
        self._find_generic(-self.search_direction)

    def start_search(self, query, direction):
        self.last_search = query
        self.search_direction = direction  # 1 or -1
        self._find_generic(direction)

    def _find_generic(self, direction):
        if not self.last_search: return
        target = self.last_search

        start_y = self.cy
        start_x = self.cx
        found = False

        if direction == 1:  # Вперед
            # Остаток текущей строки
            pos = self.lines[self.cy].find_from(target, self.cx + 1)
            if pos != -1:
                self.cx = pos
                return

            # Следующие строки
            for i in range(self.cy + 1, len(self.lines)):
                pos = self.lines[i].find(target)
                if pos != -1:
                    self.cy = i
                    self.cx = pos
                    return
        else:  # Назад
            # Остаток текущей строки
            line_str = self.lines[self.cy].c_str()[:self.cx]
            pos = line_str.rfind(target)
            if pos != -1:
                self.cx = pos
                return

            # Предыдущие строки
            for i in range(self.cy - 1, -1, -1):
                line_str = self.lines[i].c_str()
                pos = line_str.rfind(target)
                if pos != -1:
                    self.cy = i
                    self.cx = pos
                    return