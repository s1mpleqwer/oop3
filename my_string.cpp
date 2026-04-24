#define _CRT_SECURE_NO_WARNINGS
#include "my_string.h"
#include <cstring>
#include <stdexcept>

MyString::MyString() {
	size_ = 0;
	capacity_ = 1;
	data_ = new char[capacity_];
	data_[0] = '\0';
}

MyString::MyString(const char* raw_string) {
	if (raw_string == nullptr) {
		size_ = 0;
		capacity_ = 1;
		data_ = new char[capacity_];
		data_[0] = '\0';
	}
	else {
		size_ = std::strlen(raw_string);
		capacity_ = size_ + 1;
		data_ = new char[capacity_];
		std::strcpy(data_, raw_string);
	}
}

MyString::MyString(const std::string& str) : MyString(str.c_str()) {}

MyString::MyString(const MyString& other) {
	size_ = other.size_;
	capacity_ = other.capacity_;
	data_ = new char[capacity_];
	std::strcpy(data_, other.data_);
}

MyString::MyString(const char* raw_string, int count) {
	if (raw_string == nullptr) {
		size_ = 0;
		capacity_ = 1;
		data_ = new char[capacity_];
		data_[0] = '\0';
	}
	else {
		size_t actual_len = std::strlen(raw_string);
		if ((size_t)count > actual_len) count = (int)actual_len;

		size_ = count;
		capacity_ = size_ + 1;
		data_ = new char[capacity_];
		std::strncpy(data_, raw_string, size_);
		data_[size_] = '\0';
	}
}

MyString::MyString(const std::string& str, int count) : MyString(str.c_str(), count) {}

MyString::MyString(const MyString& other, int count) : MyString(other.c_str(), count) {}

MyString::MyString(int count, char ch) {
	if (count < 0) {
		size_ = 0;
		capacity_ = 1;
		data_ = new char[capacity_];
		data_[0] = '\0';
	}
	else {
		size_ = count;
		capacity_ = size_ + 1;
		data_ = new char[capacity_];
		std::memset(data_, ch, size_);
		data_[size_] = '\0';
	}
}

MyString::~MyString() {
	delete[] data_;
}

MyString& MyString::operator=(const MyString& other) {
	if (this == &other) {
		return *this;
	}

	if (other.size_ + 1 > capacity_) {
		delete[] data_;
		capacity_ = other.capacity_;
		data_ = new char[capacity_];
	}

	size_ = other.size_;
	std::strcpy(data_, other.data_);

	return *this;
}

MyString& MyString::operator=(const char* raw_string) {
	if (raw_string == nullptr) {
		clear();
		return *this;
	}

	size_t new_size = std::strlen(raw_string);

	if (new_size + 1 > capacity_) {
		delete[] data_;
		size_ = new_size;
		capacity_ = size_ + 1;
		data_ = new char[capacity_];
	}
	else {
		size_ = new_size;
	}

	std::strcpy(data_, raw_string);
	return *this;
}

MyString& MyString::operator=(const std::string& str) {
	return *this = str.c_str();
}

MyString& MyString::operator=(char ch) {
	if (capacity_ < 2) {
		delete[] data_;
		capacity_ = 2;
		data_ = new char[capacity_];
	}

	size_ = 1;
	data_[0] = ch;
	data_[1] = '\0';
	return *this;
}

MyString& MyString::operator+=(const MyString& other) {
	this->append(other.c_str());
	return *this;
}

MyString& MyString::operator+=(const char* raw_string) {
	this->append(raw_string);
	return *this;
}

MyString& MyString::operator+=(const std::string& str) {
	this->append(str.c_str());
	return *this;
}

MyString MyString::operator+(const MyString& other) const {
	MyString new_string = *this;
	new_string += other;
	return new_string;
}

MyString MyString::operator+(const char* raw_string) const {
	MyString new_string = *this;
	new_string += raw_string;
	return new_string;
}

MyString MyString::operator+(const std::string& str) const {
	MyString new_string = *this;
	new_string += str;
	return new_string;
}

char& MyString::operator[](int index) {
	if (index >= size_ || index < 0) {
		throw std::out_of_range("Index out of range in []");
	}
	return data_[index];
}

const char& MyString::operator[](int index) const {
	if (index >= size_ || index < 0) {
		throw std::out_of_range("Index out of range");
	}
	return data_[index];
}

bool MyString::operator==(const MyString& other) const {
	return compare(other) == 0;
}

bool MyString::operator!=(const MyString& other) const {
	return compare(other) != 0;
}

bool MyString::operator<(const MyString& other) const {
	return compare(other) < 0;
}

bool MyString::operator>(const MyString& other) const {
	return compare(other) > 0;
}

bool MyString::operator<=(const MyString& other) const {
	return compare(other) <= 0;
}

bool MyString::operator>=(const MyString& other) const {
	return compare(other) >= 0;
}

const char* MyString::c_str() const {
	return data_;
}

size_t MyString::size() const {
	return size_;
}

size_t MyString::capacity() const {
	return capacity_;
}

bool MyString::empty() const {
	return size_ == 0;
}

void MyString::clear() {
	size_ = 0;
	data_[0] = '\0';
}

void MyString::shrink_to_fit() {
	if (capacity_ > size_ + 1) {
		size_t new_capacity = size_ + 1;
		char* new_data = new char[new_capacity];
		std::strcpy(new_data, data_);
		delete[] data_;
		data_ = new_data;
		capacity_ = new_capacity;
	}
}

void MyString::append(const char* str) {
	if (str == nullptr) {
		return;
	}

	size_t len_to_add = std::strlen(str);
	if (size_ + len_to_add + 1 > capacity_) {
		size_t new_capacity = capacity_ + len_to_add + 1;
		if (new_capacity < capacity_ * 2) {
			new_capacity = capacity_ * 2;
		}
		char* new_data = new char[new_capacity];

		std::strcpy(new_data, data_);
		delete[] data_;

		data_ = new_data;
		capacity_ = new_capacity;
	}

	std::strcat(data_, str);
	size_ += len_to_add;
}

void MyString::append(const std::string& str) {
	append(str.c_str());
}

void MyString::append(const MyString& str) {
	append(str.c_str());
}

void MyString::append(int count, char ch) {
	if (count <= 0) return;

	MyString temp(count, ch);
	append(temp.c_str());
}

void MyString::append(const char* str, int count) {
	if (str == nullptr || count <= 0) return;

	size_t len = std::strlen(str);
	if ((size_t)count > len) count = (int)len;

	char* temp = new char[count + 1];
	std::strncpy(temp, str, count);
	temp[count] = '\0';
	append(temp);
	delete[] temp;
}

void MyString::append(const std::string& str, int count) {
	append(str.c_str(), count);
}

void MyString::append(const MyString& str, int count) {
	append(str.c_str(), count);
}

void MyString::append(const char* str, int s_index, int count) {
	if (str == nullptr) return;
	size_t len = std::strlen(str);
	if (s_index < 0 || (size_t)s_index >= len) return;

	append(str + s_index, count);
}

void MyString::append(const std::string& str, int s_index, int count) {
	append(str.c_str(), s_index, count);
}

void MyString::append(const MyString& str, int s_index, int count) {
	append(str.c_str(), s_index, count);
}

MyString& MyString::insert(int index, const char* str) {
	if (index < 0 || index > size_) {
		throw std::out_of_range("Index out of range in insert");
	}
	if (str == nullptr) {
		return *this;
	}

	size_t len_str = std::strlen(str);
	if (len_str == 0) {
		return *this;
	}

	if (size_ + len_str + 1 > capacity_) {
		size_t new_capacity = size_ + len_str + 1;
		char* new_data = new char[new_capacity];

		std::strncpy(new_data, data_, index);
		std::strcpy(new_data + index, str);
		std::strcpy(new_data + index + len_str, data_ + index);

		delete[] data_;
		data_ = new_data;
		capacity_ = new_capacity;
	}
	else {
		std::memmove(data_ + index + len_str, data_ + index, size_ - index + 1);
		std::memcpy(data_ + index, str, len_str);
	}

	size_ += len_str;
	return *this;
}

MyString& MyString::insert(int index, const std::string& str) {
	return insert(index, str.c_str());
}

MyString& MyString::insert(int index, const MyString& str) {
	return insert(index, str.c_str());
}

MyString& MyString::insert(int index, int count, char ch) {
	if (count <= 0) return *this;
	MyString temp(count, ch);
	return insert(index, temp.c_str());
}

MyString& MyString::insert(int index, const char* str, int count) {
	if (str == nullptr || count <= 0) return *this;

	size_t len = std::strlen(str);
	if ((size_t)count > len) count = (int)len;

	char* temp = new char[count + 1];
	std::strncpy(temp, str, count);
	temp[count] = '\0';

	insert(index, temp);
	delete[] temp;
	return *this;
}

MyString& MyString::insert(int index, const std::string& str, int count) {
	return insert(index, str.c_str(), count);
}

MyString& MyString::insert(int index, const MyString& str, int count) {
	return insert(index, str.c_str(), count);
}

MyString& MyString::insert(int index, const char* str, int s_index, int count) {
	if (str == nullptr) return *this;
	size_t len = std::strlen(str);
	if (s_index < 0 || (size_t)s_index >= len) return *this;

	return insert(index, str + s_index, count);
}

MyString& MyString::insert(int index, const std::string& str, int s_index, int count) {
	return insert(index, str.c_str(), s_index, count);
}

MyString& MyString::insert(int index, const MyString& str, int s_index, int count) {
	return insert(index, str.c_str(), s_index, count);
}

MyString& MyString::erase(int index, int count) {
	if (index < 0 || count < 0 || index >= size_ || (index + count > size_)) {
		throw std::out_of_range("Index out of range or below zero in erase");
	}
	if (count == 0) {
		return *this;
	}

	std::memmove(data_ + index, data_ + index + count, size_ - index - count + 1);

	size_ -= count;
	return *this;
}

MyString& MyString::replace(int index, int count, const char* source_str) {
	if (index < 0 || index > size_) {
		throw std::out_of_range("Replace index out of range");
	}
	this->erase(index, count);
	this->insert(index, source_str);
	return *this;
}

MyString& MyString::replace(int index, int count, const std::string& source_str) {
	return replace(index, count, source_str.c_str());
}

MyString& MyString::replace(int index, int count, const MyString& source_str) {
	return replace(index, count, source_str.c_str());
}

MyString& MyString::replace(int index, int count, const char* source_str, int s_count) {
	if (index < 0 || index > size_) {
		throw std::out_of_range("Replace index out of range");
	}
	this->erase(index, count);
	this->insert(index, source_str, s_count);
	return *this;
}

MyString& MyString::replace(int index, int count, const std::string& source_str, int s_count) {
	return replace(index, count, source_str.c_str(), s_count);
}

MyString& MyString::replace(int index, int count, const MyString& source_str, int s_count) {
	return replace(index, count, source_str.c_str(), s_count);
}

MyString& MyString::replace(int index, int count, const char* source_str, int s_index, int s_count) {
	if (index < 0 || index > size_) {
		throw std::out_of_range("Replace index out of range");
	}
	this->erase(index, count);
	this->insert(index, source_str, s_index, s_count);
	return *this;
}

MyString& MyString::replace(int index, int count, const std::string& source_str, int s_index, int s_count) {
	return replace(index, count, source_str.c_str(), s_index, s_count);
}

MyString& MyString::replace(int index, int count, const MyString& source_str, int s_index, int s_count) {
	return replace(index, count, source_str.c_str(), s_index, s_count);
}

MyString MyString::substr(int index, int count) const {
	if (index < 0 || index >= size_ || (index + count > size_)) {
		throw std::out_of_range("Index out of range in substr");
	}
	if (count == 0) {
		return MyString();
	}

	char* temp_buffer = new char[count + 1];
	std::strncpy(temp_buffer, data_ + index, count);
	temp_buffer[count] = '\0';

	MyString result(temp_buffer);
	delete[] temp_buffer;

	return result;
}

MyString MyString::substr(int index) const {
	return substr(index, size() - index);
}

int MyString::find(const char* sub) const {
	if (sub == nullptr) {
		return -1;
	}

	const char* ptr = std::strstr(data_, sub);
	if (ptr == nullptr) {
		return -1;
	}

	return ptr - data_;
}

int MyString::find(const std::string& sub) const {
	return find(sub.c_str());
}

int MyString::find(const MyString& sub) const {
	return find(sub.c_str());
}

int MyString::find(const char* sub, int index) const {
	if (index >= size_ || index < 0) {
		throw std::out_of_range("Index out of range or below zero in find");
	}

	const char* ptr = std::strstr(data_ + index, sub);
	if (ptr == nullptr) {
		return -1;
	}

	return ptr - data_;
}

int MyString::find(const std::string& sub, int index) const {
	return find(sub.c_str(), index);
}

int MyString::find(const MyString& sub, int index) const {
	return find(sub.c_str(), index);
}

int MyString::compare(const MyString& other) const {
	return std::strcmp(this->data_, other.data_);
}
