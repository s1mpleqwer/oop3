#ifndef _MY_STRING_H_
#define _MY_STRING_H_

#include <iostream>
#include <string>

class MyString {
private:
	char* data_;
	size_t size_;
	size_t capacity_;

public:
	MyString();
	MyString(const char* raw_string);
	MyString(const std::string& str);
	MyString(const MyString& other);
	MyString(const char* raw_string, int count);
	MyString(const std::string& str, int count);
	MyString(const MyString& other, int count);
	MyString(int count, char ch);
	~MyString();

	MyString& operator=(const MyString& other);
	MyString& operator=(const char* raw_string);
	MyString& operator=(const std::string& str);
	MyString& operator=(char ch);

	MyString& operator+=(const MyString& other);
	MyString& operator+=(const char* raw_string);
	MyString& operator+=(const std::string& str);

	MyString operator+(const MyString& other) const;
	MyString operator+(const char* raw_string) const;
	MyString operator+(const std::string& str) const;

	char& operator[](int index);
	const char& operator[](int index) const;

	bool operator==(const MyString& other) const;
	bool operator!=(const MyString& other) const;
	bool operator<(const MyString& other) const;
	bool operator>(const MyString& other) const;
	bool operator<=(const MyString& other) const;
	bool operator>=(const MyString& other) const;

	const char* c_str() const;
	size_t size() const;
	size_t capacity() const;
	bool empty() const;

	void clear();
	void shrink_to_fit();

	void append(const char* str);
	void append(const std::string& str);
	void append(const MyString& str);
	void append(int count, char ch);
	void append(const char* str, int count);
	void append(const std::string& str, int count);
	void append(const MyString& str, int count);
	void append(const char* str, int s_index, int count);
	void append(const std::string& str, int s_index, int count);
	void append(const MyString& str, int s_index, int count);

	MyString& insert(int index, const char* str);
	MyString& insert(int index, const std::string& str);
	MyString& insert(int index, const MyString& str);
	MyString& insert(int index, int count, char ch);
	MyString& insert(int index, const char* str, int count);
	MyString& insert(int index, const std::string& str, int count);
	MyString& insert(int index, const MyString& str, int count);
	MyString& insert(int index, const char* str, int s_index, int count);
	MyString& insert(int index, const std::string& str, int s_index, int count);
	MyString& insert(int index, const MyString& str, int s_index, int count);

	MyString& erase(int index, int count);

	MyString& replace(int index, int count, const char* source_str);
	MyString& replace(int index, int count, const std::string& source_str);
	MyString& replace(int index, int count, const MyString& source_str);
	MyString& replace(int index, int count, const char* source_str, int s_count);
	MyString& replace(int index, int count, const std::string& source_str, int s_count);
	MyString& replace(int index, int count, const MyString& source_str, int s_count);
	MyString& replace(int index, int count, const char* source_str, int s_index, int s_count);
	MyString& replace(int index, int count, const std::string& source_str, int s_index, int s_count);
	MyString& replace(int index, int count, const MyString& source_str, int s_index, int s_count);

	MyString substr(int index) const;
	MyString substr(int index, int count) const;

	int find(const char* sub) const;
	int find(const std::string& sub) const;
	int find(const MyString& sub) const;
	int find(const char* sub, int index) const;
	int find(const std::string& sub, int index) const;
	int find(const MyString& sub, int index) const;

	int compare(const MyString& other) const;
};

#endif