#include <pybind11/pybind11.h>
#include <pybind11/operators.h>
#include <pybind11/stl.h>

#include "my_string.h"

namespace py = pybind11;

PYBIND11_MODULE(MyString, m) {
    py::class_<MyString>(m, "MyString")
        // constructors
        .def(py::init<>())
        .def(py::init<const char*>())
        .def(py::init<const std::string&>())
        .def(py::init<const MyString&>())
        .def(py::init<const char*, int>())
        .def(py::init<const std::string&, int>())
        .def(py::init<const MyString&, int>())
        .def(py::init<int, char>())

        // methods
        .def("c_str", &MyString::c_str)
        .def("size", &MyString::size)
        .def("capacity", &MyString::capacity)
        .def("empty", &MyString::empty)
        .def("clear", &MyString::clear)
        .def("shrink_to_fit", &MyString::shrink_to_fit)

        // append overloads
        .def("append", static_cast<void (MyString::*)(const char*)>(&MyString::append))
        .def("append", static_cast<void (MyString::*)(const std::string&)>(&MyString::append))
        .def("append", static_cast<void (MyString::*)(const MyString&)>(&MyString::append))
        .def("append_chars", static_cast<void (MyString::*)(int, char)>(&MyString::append))
        .def("append_n", static_cast<void (MyString::*)(const char*, int)>(&MyString::append))
        .def("append_n_str", static_cast<void (MyString::*)(const std::string&, int)>(&MyString::append))
        .def("append_n_mystr", static_cast<void (MyString::*)(const MyString&, int)>(&MyString::append))

        // insert overloads
        .def("insert", static_cast<MyString & (MyString::*)(int, const char*)>(&MyString::insert))
        .def("insert", static_cast<MyString & (MyString::*)(int, const std::string&)>(&MyString::insert))
        .def("insert", static_cast<MyString & (MyString::*)(int, const MyString&)>(&MyString::insert))
        .def("insert_chars", static_cast<MyString & (MyString::*)(int, int, char)>(&MyString::insert))
        .def("insert_n", static_cast<MyString & (MyString::*)(int, const char*, int)>(&MyString::insert))
        .def("insert_n_str", static_cast<MyString & (MyString::*)(int, const std::string&, int)>(&MyString::insert))
        .def("insert_n_mystr", static_cast<MyString & (MyString::*)(int, const MyString&, int)>(&MyString::insert))
        .def("insert_sub", static_cast<MyString & (MyString::*)(int, const char*, int, int)>(&MyString::insert))

        // erase
        .def("erase", static_cast<MyString & (MyString::*)(int, int)>(&MyString::erase))

        // replace overloads
        .def("replace", static_cast<MyString & (MyString::*)(int, int, const char*)>(&MyString::replace))
        .def("replace", static_cast<MyString & (MyString::*)(int, int, const std::string&)>(&MyString::replace))
        .def("replace", static_cast<MyString & (MyString::*)(int, int, const MyString&)>(&MyString::replace))
        .def("replace_n", static_cast<MyString & (MyString::*)(int, int, const char*, int)>(&MyString::replace))
        .def("replace_n_str", static_cast<MyString & (MyString::*)(int, int, const std::string&, int)>(&MyString::replace))
        .def("replace_n_mystr", static_cast<MyString & (MyString::*)(int, int, const MyString&, int)>(&MyString::replace))
        .def("replace_sub", static_cast<MyString & (MyString::*)(int, int, const char*, int, int)>(&MyString::replace))

        // substr
        .def("substr", static_cast<MyString(MyString::*)(int) const>(&MyString::substr))
        .def("substr_n", static_cast<MyString(MyString::*)(int, int) const>(&MyString::substr))

        // find
        .def("find", static_cast<int (MyString::*)(const char*) const>(&MyString::find))
        .def("find_str", static_cast<int (MyString::*)(const std::string&) const>(&MyString::find))
        .def("find_mystr", static_cast<int (MyString::*)(const MyString&) const>(&MyString::find))
        .def("find_from", static_cast<int (MyString::*)(const char*, int) const>(&MyString::find))

        // compare
        .def("compare", &MyString::compare)

        // indexing
        .def("__getitem__", [](const MyString& s, int i) -> char {
        return s[i];
            })
        .def("__setitem__", [](MyString& s, int i, char c) {
                s[i] = c;
            })

        // str/repr
        .def("__str__", [](const MyString& s) {
        return std::string(s.c_str());
        })
        .def("__repr__", [](const MyString& s) {
        return std::string("MyString(\"") + s.c_str() + "\")";
        })

        // arithmetic and comparisons
        .def(py::self + py::self)
        .def(py::self + std::string())
        .def(py::self += py::self)
        .def(py::self += std::string())

        .def(py::self == py::self)
        .def(py::self != py::self)
        .def(py::self < py::self)
        .def(py::self > py::self)
        .def(py::self <= py::self)
        .def(py::self >= py::self)
        ;
}
