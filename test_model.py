import pytest
from model import WorkingModel
import MyString as ms

@pytest.fixture
def model(): yield WorkingModel()

def test_initial_state(model):
    """Проверка начального состояния: 1 пустая строка, курсор в 0,0"""
    assert len(model.lines) == 1
    assert model.lines[0].c_str() == ""
    assert model.cy == 0
    assert model.cx == 0
    assert model.is_modified is False


def test_insert_char(model):
    """Тест ввода текста"""
    model.insert_char('H')
    model.insert_char('i')

    assert model.lines[0].c_str() == "Hi"
    assert model.cx == 2
    assert model.is_modified is True


def test_split_line_enter(model):
    """Тест нажатия Enter (разрыв строки)"""
    for char in "Hello":
        model.insert_char(char)

    model.cx = 2

    model.split_line()

    assert len(model.lines) == 2
    assert model.lines[0].c_str() == "He"
    assert model.lines[1].c_str() == "llo"

    assert model.cy == 1
    assert model.cx == 0

def test_backspace_join_lines(model):
    """Тест Backspace в начале строки (склеивание)"""
    model.insert_char('A')
    model.split_line()
    model.insert_char('B')

    model.cx = 0
    assert model.cy == 1

    model.delete_char_back()

    assert len(model.lines) == 1
    assert model.lines[0].c_str() == "AB"

    assert model.cy == 0
    assert model.cx == 1

def test_navigation_basic(model):
    """Тест простого перемещения (не через контроллер, а логику модели)"""
    text = "Test"
    for c in text: model.insert_char(c)

    assert model.cx == 4

    model.cx = 0
    model.move_line_end()
    assert model.cx == 4

    model.cx = 4
    model.move_word_left()

    assert model.cx == 0


def test_delete_word_under(model):
    """Тест команды diw (удаление слова)"""
    for c in "Hello World": model.insert_char(c)

    model.cx = 1
    model.cy = 0

    model.delete_word_under()

    assert model.lines[0].c_str() == "World"
    assert model.cx == 0


def test_copy_paste(model):
    """Тест копирования (yy) и вставки (p)"""
    for c in "CopyMe": model.insert_char(c)

    model.yank_line()

    assert model.clipboard is not None
    assert model.clipboard.c_str() == "CopyMe"

    model.paste_after()

    assert len(model.lines) == 2
    assert model.lines[0].c_str() == "CopyMe"
    assert model.lines[1].c_str() == "CopyMe"


def test_search(model):
    """Тест поиска (n)"""
    text = "find me and find me again"
    for c in text: model.insert_char(c)

    model.cy = 0
    model.cx = 0

    model.start_search("find", 1)
    model.find_next()

    assert model.cx == 12