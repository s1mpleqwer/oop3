# view.py
class InterfaceTUI:
    def __init__(self, screen_adapter):
        self.screen = screen_adapter# Сохраняем адаптер, чтобы через него рисовать
        self.offset_y = 0  # Скроллинг

    def render(self, model, mode_name, command_buffer="", help_visible=False):
        self.screen.clear()
        height, width = self.screen.get_dims()

        # Если курсор ушел ниже экрана
        if model.cy >= self.offset_y + (height - 1):
            self.offset_y = model.cy - (height - 2)
        # Если курсор ушел выше экрана
        if model.cy < self.offset_y:
            self.offset_y = model.cy

        # Отрисовка видимых строк
        for i in range(height - 1):  # Строка под статус
            line_idx = self.offset_y + i
            if line_idx >= len(model.lines):
                self.screen.print_at(i, 0, "~")  # Пустые строки
            else:
                line_obj = model.lines[line_idx]
                self.screen.print_at(i, 0, line_obj.c_str())

        # Статус-бар
        mod_flag = "[+]" if model.is_modified else ""
        status = f"-- {mode_name} -- | {model.filename}{mod_flag} | Ln {model.cy + 1}, Col {model.cx}"

        bar_y = height - 1
        if mode_name in ["COMMAND", "SEARCH", "SEARCH_BACK"]:
            prefix = ":" if mode_name == "COMMAND" else ("/" if mode_name == "SEARCH" else "?")
            self.screen.print_at(bar_y, 0, f"{prefix}{command_buffer}")
        else:
            self.screen.print_at(bar_y, 0, status)

        # Окно помощи
        if help_visible:
            self.draw_help(height, width)

        # Курсор
        screen_y = model.cy - self.offset_y
        screen_x = model.cx
        try:
            self.screen.stdscr.move(screen_y, screen_x)
        except:
            pass
        self.screen.refresh()

    def draw_help(self, h, w):
        help_text = [
            "Help:",
            "i, I, A, S - Insert modes",
            "w, b - Word movement",
            "dd, yy, p - Delete/Copy/Paste",
            "diw - Delete inner word",
            "r - Replace char",
            "/, ?, n, N - Search",
            ":w, :q, :wq - File ops",
            "Press any key to close"
        ]
        start_y = h // 2 - len(help_text) // 2
        for i, line in enumerate(help_text):
            self.screen.print_at(start_y + i, 5, f" {line} ")