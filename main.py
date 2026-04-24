# main.py
import curses
import sys
from adapter import CursesAdapter
from model import WorkingModel
from view import InterfaceTUI
from controller import EditorController


def main(stdscr):
    adapter = CursesAdapter(stdscr)
    model = WorkingModel()
    view = InterfaceTUI(adapter)
    controller = EditorController(model, view, adapter)

    if len(sys.argv) > 1:
        model.load_from_file(sys.argv[1])

    controller.run()

if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except Exception as e:
        print(f"Error: {e}")