# setup.py
import sys
from setuptools import setup, Extension
import pybind11

# Определяем флаги компиляции в зависимости от системы
if sys.platform == "win32":
    # Настройки для Windows (MSVC)
    cpp_args = ['/std:c++17', '/EHsc']
else:
    # Настройки для Linux/Mac (GCC/Clang)
    cpp_args = ['-std=c++17', '-fvisibility=hidden']

ext_modules = [
    Extension(
        'MyString',
        # Убедись, что тут перечислены ВСЕ .cpp файлы
        ['MyString_wrapper.cpp', 'my_string.cpp'],
        include_dirs=[pybind11.get_include(), '.'],
        language='c++',
        extra_compile_args=cpp_args,
    ),
]

setup(
    name='MyString',
    version='1.0',
    ext_modules=ext_modules,
)