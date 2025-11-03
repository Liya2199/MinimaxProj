# C++高级特性教程（第三部分）

## 目录
1. [第1章：模板编程基础](#第1章模板编程基础)
2. [第2章：函数模板和类模板](#第2章函数模板和类模板)
3. [第3章：STL标准库详解](#第3章stl标准库详解)
4. [第4章：异常处理机制](#第4章异常处理机制)
5. [第5章：文件I/O操作](#第5章文件io操作)
6. [第6章：内存管理](#第6章内存管理)
7. [第7章：实战STL应用项目](#第7章实战stl应用项目)
8. [第8章：代码示例和练习](#第8章代码示例和练习)

---

## 第1章：模板编程基础

### 1.1 什么是模板编程

模板是C++中一种强大的泛型编程机制，允许我们编写与类型无关的代码。模板提供了以下优势：

- **代码复用**：一次编写，多处使用
- **类型安全**：编译时类型检查
- **性能优化**：避免运行时开销
- **灵活性**：支持多种数据类型

### 1.2 模板的基本语法

#### 1.2.1 函数模板示例

```cpp
#include <iostream>
#include <string>

// 通用最大值函数模板
template<typename T>
T maxValue(T a, T b) {
    return (a > b) ? a : b;
}

// 特化版本（字符串比较）
template<>
std::string maxValue<std::string>(std::string a, std::string b) {
    return (a.length() > b.length()) ? a : b;
}

int main() {
    // 调用函数模板
    int intMax = maxValue(10, 20);
    std::cout << "最大值: " << intMax << std::endl;
    
    double doubleMax = maxValue(3.14, 2.71);
    std::cout << "最大值: " << doubleMax << std::endl;
    
    // 调用特化版本
    std::string str1 = "Hello";
    std::string str2 = "World";
    std::string strMax = maxValue(str1, str2);
    std::cout << "最长字符串: " << strMax << std::endl;
    
    return 0;
}
```

#### 1.2.2 类模板示例

```cpp
#include <iostream>
#include <vector>

// 通用容器类模板
template<typename T>
class Container {
private:
    std::vector<T> elements;
    
public:
    void add(const T& element) {
        elements.push_back(element);
    }
    
    T get(size_t index) const {
        if (index < elements.size()) {
            return elements[index];
        }
        throw std::out_of_range("索引超出范围");
    }
    
    size_t size() const {
        return elements.size();
    }
    
    void display() const {
        for (const auto& elem : elements) {
            std::cout << elem << " ";
        }
        std::cout << std::endl;
    }
};

// 类模板特化示例
template<>
class Container<std::string> {
private:
    std::vector<std::string> elements;
    
public:
    void add(const std::string& element) {
        elements.push_back(element + " (字符串)");
    }
    
    void display() const {
        for (const auto& elem : elements) {
            std::cout << "[" << elem << "] ";
        }
        std::cout << std::endl;
    }
};

int main() {
    // 使用int容器
    Container<int> intContainer;
    intContainer.add(10);
    intContainer.add(20);
    intContainer.add(30);
    std::cout << "整数容器: ";
    intContainer.display();
    
    // 使用字符串容器（特化版本）
    Container<std::string> strContainer;
    strContainer.add("Hello");
    strContainer.add("World");
    std::cout << "字符串容器: ";
    strContainer.display();
    
    return 0;
}
```

### 1.3 模板参数

#### 1.3.1 非类型模板参数

```cpp
#include <iostream>

// 固定大小数组类模板
template<typename T, int Size>
class FixedArray {
private:
    T data[Size];
    
public:
    T& operator[](int index) {
        if (index >= 0 && index < Size) {
            return data[index];
        }
        throw std::out_of_range("索引超出范围");
    }
    
    const T& operator[](int index) const {
        if (index >= 0 && index < Size) {
            return data[index];
        }
        throw std::out_of_range("索引超出范围");
    }
    
    int getSize() const {
        return Size;
    }
};

// 编译时计算示例
template<int N>
struct Fibonacci {
    static const int value = Fibonacci<N-1>::value + Fibonacci<N-2>::value;
};

// 特化版本
template<>
struct Fibonacci<0> {
    static const int value = 0;
};

template<>
struct Fibonacci<1> {
    static const int value = 1;
};

int main() {
    // 使用固定大小数组
    FixedArray<int, 5> arr;
    for (int i = 0; i < 5; i++) {
        arr[i] = i * i;
    }
    
    std::cout << "固定数组内容: ";
    for (int i = 0; i < arr.getSize(); i++) {
        std::cout << arr[i] << " ";
    }
    std::cout << std::endl;
    
    // 使用编译时计算
    std::cout << "Fibonacci(10) = " << Fibonacci<10>::value << std::endl;
    
    return 0;
}
```

#### 1.3.2 默认模板参数

```cpp
#include <iostream>
#include <vector>

template<typename T, typename Container = std::vector<T>>
class Stack {
private:
    Container data;
    
public:
    void push(const T& item) {
        data.push_back(item);
    }
    
    void pop() {
        if (!data.empty()) {
            data.pop_back();
        }
    }
    
    T& top() {
        if (!data.empty()) {
            return data.back();
        }
        throw std::out_of_range("栈为空");
    }
    
    bool empty() const {
        return data.empty();
    }
    
    size_t size() const {
        return data.size();
    }
};

// 使用默认模板参数
int main() {
    // 使用默认的vector容器
    Stack<int> intStack;
    intStack.push(10);
    intStack.push(20);
    std::cout << "栈顶元素: " << intStack.top() << std::endl;
    
    // 使用自定义容器
    Stack<int, std::vector<int>> customStack;
    customStack.push(100);
    customStack.push(200);
    
    return 0;
}
```

### 1.4 模板中的类型推导

```cpp
#include <iostream>
#include <type_traits>

// 使用auto类型推导
template<typename T1, typename T2>
auto add(T1 a, T2 b) -> decltype(a + b) {
    return a + b;
}

// 类型特征示例
template<typename T>
void printTypeInfo() {
    std::cout << "类型信息:" << std::endl;
    std::cout << "  是否为整数: " << std::is_integral<T>::value << std::endl;
    std::cout << "  是否为浮点: " << std::is_floating_point<T>::value << std::endl;
    std::cout << "  是否为指针: " << std::is_pointer<T>::value << std::endl;
    std::cout << "  类型大小: " << sizeof(T) << " 字节" << std::endl;
}

// 条件类型选择
template<bool Condition, typename T, typename F>
struct Conditional {
    using type = T;
};

template<typename T, typename F>
struct Conditional<false, T, F> {
    using type = F;
};

template<bool Condition, typename T, typename F>
using Conditional_t = typename Conditional<Condition, T, F>::type;

int main() {
    // 自动类型推导
    auto result1 = add(5, 3);           // 推导为int
    auto result2 = add(5.0, 3.14);      // 推导为double
    
    std::cout << "结果1: " << result1 << std::endl;
    std::cout << "结果2: " << result2 << std::endl;
    
    // 类型特征使用
    printTypeInfo<int>();
    printTypeInfo<double>();
    printTypeInfo<int*>();
    
    // 条件类型选择
    Conditional_t<true, int, double> val1 = 42;
    Conditional_t<false, int, double> val2 = 3.14;
    
    std::cout << "条件选择1: " << val1 << std::endl;
    std::cout << "条件选择2: " << val2 << std::endl;
    
    return 0;
}
```

---

## 第2章：函数模板和类模板

### 2.1 函数模板深入

#### 2.1.1 模板参数推断规则

```cpp
#include <iostream>
#include <typeinfo>

// 显式指定模板参数
template<typename T>
void printValue(T value) {
    std::cout << "值: " << value << ", 类型: " << typeid(T).name() << std::endl;
}

// 多参数模板
template<typename T, typename U>
void printPair(T first, U second) {
    std::cout << "第一: " << first << ", 第二: " << second << std::endl;
}

// 可变参数模板
template<typename... Args>
void printVariadic(Args... args) {
    // 使用展开表达式
    int arr[] = {(std::cout << args << " ", 0)...};
    std::cout << std::endl;
}

// 递归可变参数模板
template<typename T>
void printVariadicRecursive(T arg) {
    std::cout << arg << std::endl;
}

template<typename T, typename... Args>
void printVariadicRecursive(T arg, Args... args) {
    std::cout << arg << ", ";
    printVariadicRecursive(args...);
}

int main() {
    // 模板参数推断
    printValue(42);           // T推断为int
    printValue(3.14);         // T推断为double
    printValue("Hello");      // T推断为const char*
    
    // 多参数模板
    printPair(1, "Hello");
    printPair(3.14, 'A');
    
    // 可变参数模板
    std::cout << "可变参数1: ";
    printVariadic(1, 2.5, "Hello", 'A');
    
    std::cout << "可变参数2: ";
    printVariadic(100, 200, 300);
    
    // 递归可变参数模板
    std::cout << "递归可变参数: ";
    printVariadicRecursive(1, 2.5, "Hello", 'A');
    
    return 0;
}
```

#### 2.1.2 模板特化

```cpp
#include <iostream>
#include <vector>
#include <string>

// 原始模板
template<typename T>
class Calculator {
public:
    static T add(T a, T b) {
        return a + b;
    }
    
    static T multiply(T a, T b) {
        return a * b;
    }
};

// 指针类型特化
template<typename T>
class Calculator<T*> {
public:
    static T add(T* a, T* b) {
        return *a + *b;
    }
    
    static T multiply(T* a, T* b) {
        return (*a) * (*b);
    }
};

// 完全特化
template<>
class Calculator<std::string> {
public:
    static std::string add(std::string a, std::string b) {
        return a + " + " + b;
    }
    
    static std::string multiply(std::string str, int count) {
        std::string result;
        for (int i = 0; i < count; i++) {
            result += str;
        }
        return result;
    }
};

int main() {
    // 基本类型
    Calculator<int> intCalc;
    std::cout << "整数加法: " << intCalc.add(5, 3) << std::endl;
    std::cout << "整数乘法: " << intCalc.multiply(5, 3) << std::endl;
    
    // 指针类型
    int a = 10, b = 20;
    Calculator<int*> ptrCalc;
    std::cout << "指针加法: " << ptrCalc.add(&a, &b) << std::endl;
    
    // 完全特化
    Calculator<std::string> strCalc;
    std::cout << "字符串加法: " << strCalc.add("Hello", "World") << std::endl;
    std::cout << "字符串乘法: " << strCalc.multiply("Hi", 3) << std::endl;
    
    return 0;
}
```

### 2.2 类模板深入

#### 2.2.1 模板成员函数

```cpp
#include <iostream>
#include <vector>
#include <memory>

template<typename T>
class SmartContainer {
private:
    std::vector<std::unique_ptr<T>> data;
    
public:
    // 添加智能指针管理的对象
    void add(std::unique_ptr<T> item) {
        data.push_back(std::move(item));
    }
    
    // 模板成员函数 - 创建并添加对象
    template<typename... Args>
    void add(Args... args) {
        data.push_back(std::make_unique<T>(args...));
    }
    
    // 通过索引访问
    T* get(size_t index) {
        if (index < data.size()) {
            return data[index].get();
        }
        return nullptr;
    }
    
    // 迭代器支持
    class Iterator {
    private:
        typename std::vector<std::unique_ptr<T>>::iterator it;
        
    public:
        Iterator(typename std::vector<std::unique_ptr<T>>::iterator iter) 
            : it(iter) {}
        
        T* operator*() {
            return it->get();
        }
        
        Iterator& operator++() {
            ++it;
            return *this;
        }
        
        bool operator!=(const Iterator& other) const {
            return it != other.it;
        }
    };
    
    Iterator begin() {
        return Iterator(data.begin());
    }
    
    Iterator end() {
        return Iterator(data.end());
    }
    
    size_t size() const {
        return data.size();
    }
};

// 示例类
class Point {
public:
    int x, y;
    
    Point(int x = 0, int y = 0) : x(x), y(y) {}
    
    void display() const {
        std::cout << "(" << x << ", " << y << ")";
    }
};

int main() {
    SmartContainer<Point> container;
    
    // 使用模板成员函数添加对象
    container.add(10, 20);
    container.add(30, 40);
    container.add(50, 60);
    
    std::cout << "容器中的点: ";
    for (auto it = container.begin(); it != container.end(); ++it) {
        (*it)->display();
        std::cout << " ";
    }
    std::cout << std::endl;
    
    // 通过索引访问
    for (size_t i = 0; i < container.size(); i++) {
        std::cout << "点" << i << ": ";
        container.get(i)->display();
        std::cout << std::endl;
    }
    
    return 0;
}
```

#### 2.2.2 模板继承

```cpp
#include <iostream>
#include <vector>
#include <string>

// 基础模板类
template<typename T>
class BaseContainer {
protected:
    std::vector<T> data;
    
public:
    void add(const T& item) {
        data.push_back(item);
    }
    
    size_t size() const {
        return data.size();
    }
    
    void clear() {
        data.clear();
    }
    
    virtual void display() const {
        for (const auto& item : data) {
            std::cout << item << " ";
        }
        std::cout << std::endl;
    }
    
    virtual ~BaseContainer() = default;
};

// 派生模板类 - 添加排序功能
template<typename T>
class SortedContainer : public BaseContainer<T> {
public:
    void addSorted(const T& item) {
        this->data.push_back(item);
        std::sort(this->data.begin(), this->data.end());
    }
    
    void display() const override {
        std::cout << "排序容器: ";
        BaseContainer<T>::display();
    }
};

// 专门用于字符串的容器
class StringContainer : public BaseContainer<std::string> {
private:
    std::string prefix;
    
public:
    StringContainer(const std::string& pre = "") : prefix(pre) {}
    
    void display() const override {
        std::cout << "字符串容器[" << prefix << "]: ";
        for (const auto& str : this->data) {
            std::cout << prefix << str << " ";
        }
        std::cout << std::endl;
    }
    
    void setPrefix(const std::string& pre) {
        prefix = pre;
    }
};

int main() {
    // 使用基础容器
    BaseContainer<int> baseInt;
    baseInt.add(30);
    baseInt.add(10);
    baseInt.add(20);
    std::cout << "基础容器: ";
    baseInt.display();
    
    // 使用排序容器
    SortedContainer<int> sortedInt;
    sortedInt.add(30);
    sortedInt.add(10);
    sortedInt.add(20);
    sortedInt.addSorted(5);
    sortedInt.display();
    
    // 使用字符串容器
    StringContainer strContainer("# ");
    strContainer.add("Hello");
    strContainer.add("World");
    strContainer.add("C++");
    strContainer.display();
    
    strContainer.setPrefix("-> ");
    strContainer.display();
    
    return 0;
}
```

---

## 第3章：STL标准库详解

### 3.1 STL概述

STL（Standard Template Library）是C++标准库的一部分，提供了丰富的数据结构和算法。主要包括：

- **容器**：存储数据的数据结构
- **迭代器**：遍历容器的通用接口
- **算法**：对数据进行操作的函数
- **适配器**：改变容器或迭代器接口的类
- **函数对象**：可以像函数一样调用的对象

### 3.2 序列容器

#### 3.2.1 vector容器

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>

void demonstrateVector() {
    std::cout << "=== Vector容器演示 ===" << std::endl;
    
    // 创建和初始化
    std::vector<int> vec1 = {1, 2, 3, 4, 5};
    std::vector<int> vec2(5, 10);  // 5个元素，每个都是10
    std::vector<int> vec3(vec1.begin(), vec1.end());
    
    // 基本操作
    std::cout << "vec1大小: " << vec1.size() << std::endl;
    std::cout << "vec1容量: " << vec1.capacity() << std::endl;
    
    // 添加元素
    vec1.push_back(6);
    vec1.insert(vec1.begin() + 2, 99);  // 在索引2处插入99
    
    // 访问元素
    std::cout << "第一个元素: " << vec1.front() << std::endl;
    std::cout << "最后一个元素: " << vec1.back() << std::endl;
    std::cout << "索引2的元素: " << vec1[2] << std::endl;
    std::cout << "索引2的元素: " << vec1.at(2) << std::endl;
    
    // 删除元素
    vec1.pop_back();                    // 删除最后一个
    vec1.erase(vec1.begin() + 1);       // 删除索引1的元素
    
    // 算法操作
    std::sort(vec1.begin(), vec1.end());
    int sum = std::accumulate(vec1.begin(), vec1.end(), 0);
    
    std::cout << "排序后: ";
    for (const auto& x : vec1) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    std::cout << "总和: " << sum << std::endl;
    
    // 查找和替换
    auto it = std::find(vec1.begin(), vec1.end(), 4);
    if (it != vec1.end()) {
        std::cout << "找到4在位置: " << std::distance(vec1.begin(), it) << std::endl;
    }
    
    // 使用函数对象
    std::replace_if(vec1.begin(), vec1.end(), 
                   [](int x) { return x > 3; }, 100);
    
    std::cout << "替换后: ";
    for (const auto& x : vec1) {
        std::cout << x << " ";
    }
    std::cout << std::endl << std::endl;
}
```

#### 3.2.2 deque容器

```cpp
#include <iostream>
#include <deque>
#include <algorithm>

void demonstrateDeque() {
    std::cout << "=== Deque容器演示 ===" << std::endl;
    
    std::deque<int> dq;
    
    // 在两端添加元素
    dq.push_back(10);
    dq.push_front(5);
    dq.push_back(20);
    dq.push_front(1);
    
    std::cout << "初始deque: ";
    for (const auto& x : dq) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    
    // 在中间插入元素
    auto mid = dq.begin() + dq.size() / 2;
    dq.insert(mid, 15);
    
    std::cout << "插入中间元素后: ";
    for (const auto& x : dq) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    
    // 删除元素
    dq.pop_front();
    dq.pop_back();
    
    std::cout << "删除两端元素后: ";
    for (const auto& x : dq) {
        std::cout << x << " ";
    }
    std::cout << std::endl << std::endl;
}
```

#### 3.2.3 list容器

```cpp
#include <iostream>
#include <list>
#include <algorithm>

void demonstrateList() {
    std::cout << "=== List容器演示 ===" << std::endl;
    
    std::list<int> lst = {3, 1, 4, 1, 5, 9, 2, 6};
    
    std::cout << "原始list: ";
    for (const auto& x : lst) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    
    // 排序
    lst.sort();
    std::cout << "排序后: ";
    for (const auto& x : lst) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    
    // 去重
    lst.unique();
    std::cout << "去重后: ";
    for (const auto& x : lst) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    
    // 合并另一个list
    std::list<int> lst2 = {10, 20, 30};
    lst.merge(lst2);
    std::cout << "合并后: ";
    for (const auto& x : lst) {
        std::cout << x << " ";
    }
    std::cout << std::endl << std::endl;
}
```

### 3.3 关联容器

#### 3.3.1 set和multiset

```cpp
#include <iostream>
#include <set>
#include <algorithm>

void demonstrateSet() {
    std::cout << "=== Set容器演示 ===" << std::endl;
    
    std::set<int> s = {3, 1, 4, 1, 5, 9, 2, 6};
    std::cout << "Set自动去重排序: ";
    for (const auto& x : s) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    
    // 插入
    s.insert(8);
    s.insert(1);  // 重复元素会被忽略
    
    // 查找
    auto it = s.find(5);
    if (it != s.end()) {
        std::cout << "找到元素: " << *it << std::endl;
    }
    
    // 范围查找
    auto lower = s.lower_bound(3);
    auto upper = s.upper_bound(6);
    
    std::cout << "范围[3,6]内的元素: ";
    for (auto it = lower; it != upper; ++it) {
        std::cout << *it << " ";
    }
    std::cout << std::endl;
    
    // Multiset允许重复
    std::multiset<int> ms = {1, 2, 2, 3, 3, 3, 4, 4, 5};
    std::cout << "Multiset允许重复: ";
    for (const auto& x : ms) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    std::cout << "元素3的个数: " << ms.count(3) << std::endl;
    
    std::cout << std::endl;
}
```

#### 3.3.2 map和multimap

```cpp
#include <iostream>
#include <map>
#include <string>
#include <algorithm>

void demonstrateMap() {
    std::cout << "=== Map容器演示 ===" << std::endl;
    
    // 创建map
    std::map<std::string, int> ages = {
        {"Alice", 25},
        {"Bob", 30},
        {"Charlie", 35}
    };
    
    // 插入元素
    ages["David"] = 28;
    ages.emplace("Eve", 32);
    
    std::cout << "年龄信息:" << std::endl;
    for (const auto& [name, age] : ages) {
        std::cout << name << ": " << age << "岁" << std::endl;
    }
    
    // 查找
    auto it = ages.find("Bob");
    if (it != ages.end()) {
        std::cout << "找到Bob: " << it->second << "岁" << std::endl;
    }
    
    // 范围查找
    auto range = ages.equal_range("Charlie");
    std::cout << "Charlie的迭代器范围: " << 
                 std::distance(ages.begin(), range.first) << " - " <<
                 std::distance(ages.begin(), range.second) << std::endl;
    
    // 使用auto类型（C++11）
    for (auto& pair : ages) {
        if (pair.second > 30) {
            std::cout << pair.first << "超过30岁" << std::endl;
        }
    }
    
    // Multimap允许重复键
    std::multimap<std::string, std::string> phonebook;
    phonebook.emplace("Alice", "123-4567");
    phonebook.emplace("Alice", "987-6543");
    phonebook.emplace("Bob", "555-1234");
    
    std::cout << "\n通讯录:" << std::endl;
    for (const auto& [name, phone] : phonebook) {
        std::cout << name << ": " << phone << std::endl;
    }
    
    std::cout << std::endl;
}
```

### 3.4 容器适配器

#### 3.4.1 stack

```cpp
#include <iostream>
#include <stack>
#include <string>

void demonstrateStack() {
    std::cout << "=== Stack演示 ===" << std::endl;
    
    std::stack<int> st;
    
    // 压栈
    st.push(10);
    st.push(20);
    st.push(30);
    
    std::cout << "栈大小: " << st.size() << std::endl;
    std::cout << "栈顶元素: " << st.top() << std::endl;
    
    // 出栈
    while (!st.empty()) {
        std::cout << "出栈: " << st.top() << std::endl;
        st.pop();
    }
    
    // 使用string stack
    std::stack<std::string> strSt;
    strSt.push("Hello");
    strSt.push("World");
    strSt.push("C++");
    
    std::cout << "\n字符串栈:" << std::endl;
    while (!strSt.empty()) {
        std::cout << strSt.top() << std::endl;
        strSt.pop();
    }
    
    std::cout << std::endl;
}
```

#### 3.4.2 queue和priority_queue

```cpp
#include <iostream>
#include <queue>
#include <vector>

void demonstrateQueue() {
    std::cout << "=== Queue演示 ===" << std::endl;
    
    std::queue<int> q;
    
    // 入队
    q.push(10);
    q.push(20);
    q.push(30);
    
    std::cout << "队列大小: " << q.size() << std::endl;
    std::cout << "队首元素: " << q.front() << std::endl;
    std::cout << "队尾元素: " << q.back() << std::endl;
    
    // 出队
    while (!q.empty()) {
        std::cout << "出队: " << q.front() << std::endl;
        q.pop();
    }
    
    // 优先队列（最大堆）
    std::priority_queue<int> pq;
    pq.push(30);
    pq.push(10);
    pq.push(50);
    pq.push(20);
    
    std::cout << "\n优先队列（最大堆）:" << std::endl;
    while (!pq.empty()) {
        std::cout << pq.top() << " ";
        pq.pop();
    }
    std::cout << std::endl;
    
    // 优先队列（最小堆）
    std::priority_queue<int, std::vector<int>, std::greater<int>> minPQ;
    minPQ.push(30);
    minPQ.push(10);
    minPQ.push(50);
    minPQ.push(20);
    
    std::cout << "优先队列（最小堆）:" << std::endl;
    while (!minPQ.empty()) {
        std::cout << minPQ.top() << " ";
        minPQ.pop();
    }
    std::cout << std::endl << std::endl;
}
```

### 3.5 算法库

#### 3.5.1 非修改性算法

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <functional>

void demonstrateNonModifyingAlgorithms() {
    std::cout << "=== 非修改性算法演示 ===" << std::endl;
    
    std::vector<int> vec = {3, 1, 4, 1, 5, 9, 2, 6};
    
    // 查找
    auto it = std::find(vec.begin(), vec.end(), 4);
    if (it != vec.end()) {
        std::cout << "找到4在位置: " << std::distance(vec.begin(), it) << std::endl;
    }
    
    // 条件查找
    it = std::find_if(vec.begin(), vec.end(), [](int x) { return x > 5; });
    if (it != vec.end()) {
        std::cout << "第一个大于5的元素: " << *it << std::endl;
    }
    
    // 计数
    int count = std::count(vec.begin(), vec.end(), 1);
    std::cout << "元素1的个数: " << count << std::endl;
    
    count = std::count_if(vec.begin(), vec.end(), [](int x) { return x % 2 == 0; });
    std::cout << "偶数的个数: " << count << std::endl;
    
    // 比较两个范围
    std::vector<int> vec2 = {3, 1, 4, 1, 5, 9, 2, 6};
    bool equal = std::equal(vec.begin(), vec.end(), vec2.begin());
    std::cout << "两个向量是否相等: " << (equal ? "是" : "否") << std::endl;
    
    // 搜索子序列
    std::vector<int> sub = {1, 5, 9};
    auto pos = std::search(vec.begin(), vec.end(), sub.begin(), sub.end());
    if (pos != vec.end()) {
        std::cout << "找到子序列[1,5,9]在位置: " << std::distance(vec.begin(), pos) << std::endl;
    }
    
    // 最值
    auto minIt = std::min_element(vec.begin(), vec.end());
    auto maxIt = std::max_element(vec.begin(), vec.end());
    std::cout << "最小值: " << *minIt << ", 最大值: " << *maxIt << std::endl;
    
    std::cout << std::endl;
}
```

#### 3.5.2 修改性算法

```cpp
#include <iostream>
#include <vector>
#include <algorithm>

void demonstrateModifyingAlgorithms() {
    std::cout << "=== 修改性算法演示 ===" << std::endl;
    
    std::vector<int> vec = {3, 1, 4, 1, 5, 9, 2, 6};
    std::vector<int> vec2(vec.size());
    
    std::cout << "原始向量: ";
    for (int x : vec) std::cout << x << " ";
    std::cout << std::endl;
    
    // 复制
    std::copy(vec.begin() + 2, vec.end(), vec2.begin());
    std::cout << "复制元素[2,end]到vec2: ";
    for (int x : vec2) std::cout << x << " ";
    std::cout << std::endl;
    
    // 变换（应用函数）
    std::transform(vec.begin(), vec.end(), vec.begin(), 
                   [](int x) { return x * x; });
    std::cout << "平方变换后: ";
    for (int x : vec) std::cout << x << " ";
    std::cout << std::endl;
    
    // 替换
    std::replace(vec.begin(), vec.end(), 1, 100);
    std::cout << "将1替换为100后: ";
    for (int x : vec) std::cout << x << " ";
    std::cout << std::endl;
    
    // 条件替换
    std::replace_if(vec.begin(), vec.end(), 
                    [](int x) { return x > 50; }, 0);
    std::cout << "将大于50的元素替换为0后: ";
    for (int x : vec) std::cout << x << " ";
    std::cout << std::endl;
    
    // 删除重复元素（相邻）
    std::vector<int> vec3 = {1, 1, 2, 2, 3, 3, 3, 4, 4, 5};
    auto newEnd = std::unique(vec3.begin(), vec3.end());
    vec3.erase(newEnd, vec3.end());
    std::cout << "去重后: ";
    for (int x : vec3) std::cout << x << " ";
    std::cout << std::endl;
    
    std::cout << std::endl;
}
```

#### 3.5.3 排序算法

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <random>

void demonstrateSortingAlgorithms() {
    std::cout << "=== 排序算法演示 ===" << std::endl;
    
    std::vector<int> vec1 = {3, 1, 4, 1, 5, 9, 2, 6};
    std::vector<int> vec2(vec1);
    
    std::cout << "原始向量: ";
    for (int x : vec1) std::cout << x << " ";
    std::cout << std::endl;
    
    // 排序
    std::sort(vec1.begin(), vec1.end());
    std::cout << "排序后: ";
    for (int x : vec1) std::cout << x << " ";
    std::cout << std::endl;
    
    // 部分排序
    vec2 = {3, 1, 4, 1, 5, 9, 2, 6};
    std::partial_sort(vec2.begin(), vec2.begin() + 4, vec2.end());
    std::cout << "部分排序（前4个）: ";
    for (int x : vec2) std::cout << x << " ";
    std::cout << std::endl;
    
    // 稳定排序
    std::vector<std::pair<int, char>> vec3 = {
        {1, 'a'}, {2, 'b'}, {1, 'c'}, {2, 'd'}
    };
    std::stable_sort(vec3.begin(), vec3.end());
    std::cout << "稳定排序（保持相等元素的相对顺序）: " << std::endl;
    for (const auto& p : vec3) {
        std::cout << "(" << p.first << ", " << p.second << ") ";
    }
    std::cout << std::endl;
    
    // nth_element（找到第n小的元素）
    vec1 = {3, 1, 4, 1, 5, 9, 2, 6};
    std::nth_element(vec1.begin(), vec1.begin() + 3, vec1.end());
    std::cout << "第3小元素位置（0基）: " << vec1[3] << std::endl;
    std::cout << "nth_element后: ";
    for (int x : vec1) std::cout << x << " ";
    std::cout << std::endl;
    
    // 堆操作
    std::make_heap(vec1.begin(), vec1.end());
    std::cout << "堆化后: ";
    for (int x : vec1) std::cout << x << " ";
    std::cout << std::endl;
    
    std::pop_heap(vec1.begin(), vec1.end());
    std::cout << "弹堆后最大元素: " << vec1.back() << std::endl;
    std::cout << "剩余堆: ";
    for (auto it = vec1.begin(); it != vec1.end() - 1; ++it) {
        std::cout << *it << " ";
    }
    std::cout << std::endl;
    
    std::cout << std::endl;
}
```

---

## 第4章：异常处理机制

### 4.1 异常处理基础

```cpp
#include <iostream>
#include <stdexcept>
#include <vector>
#include <string>

// 自定义异常类
class MyException : public std::runtime_error {
public:
    MyException(const std::string& msg) : std::runtime_error(msg) {}
};

class DivisionByZeroException : public std::exception {
public:
    const char* what() const noexcept override {
        return "除以零错误";
    }
};

void demonstrateBasicException() {
    std::cout << "=== 基本异常处理演示 ===" << std::endl;
    
    // try-catch基本用法
    try {
        int a = 10;
        int b = 0;
        
        if (b == 0) {
            throw DivisionByZeroException();
        }
        
        int result = a / b;
        std::cout << "结果: " << result << std::endl;
        
    } catch (const DivisionByZeroException& e) {
        std::cout << "捕获异常: " << e.what() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "捕获标准异常: " << e.what() << std::endl;
    }
    
    // 多重catch
    try {
        std::vector<int> vec(5);
        vec.at(10);  // 越界访问，抛出out_of_range异常
    } catch (const std::out_of_range& e) {
        std::cout << "范围错误: " << e.what() << std::endl;
    } catch (const std::exception& e) {
        std::cout << "其他异常: " << e.what() << std::endl;
    }
    
    // 重新抛出异常
    try {
        try {
            throw MyException("内部异常");
        } catch (...) {
            std::cout << "处理并重新抛出异常" << std::endl;
            throw;  // 重新抛出当前异常
        }
    } catch (const MyException& e) {
        std::cout << "外部捕获: " << e.what() << std::endl;
    }
    
    std::cout << std::endl;
}
```

### 4.2 RAII和异常安全

```cpp
#include <iostream>
#include <fstream>
#include <string>
#include <memory>

class Resource {
private:
    std::string name;
    bool* acquired;
    
public:
    Resource(const std::string& n, bool* ac) : name(n), acquired(ac) {
        *acquired = true;
        std::cout << "获取资源: " << name << std::endl;
    }
    
    ~Resource() {
        if (acquired && *acquired) {
            *acquired = false;
            std::cout << "释放资源: " << name << std::endl;
        }
    }
    
    void doWork() {
        if (!acquired || !*acquired) {
            throw std::runtime_error("资源未获取");
        }
        std::cout << "使用资源 " << name << " 进行工作" << std::endl;
    }
};

void demonstrateRAII() {
    std::cout << "=== RAII和异常安全演示 ===" << std::endl;
    
    bool acquired = false;
    
    try {
        Resource res("数据库连接", &acquired);
        res.doWork();
        
        // 模拟可能抛出异常的操作
        throw std::runtime_error("操作失败");
        
    } catch (const std::exception& e) {
        std::cout << "异常处理: " << e.what() << std::endl;
        std::cout << "资源状态: " << (acquired ? "已获取" : "已释放") << std::endl;
    }
    
    // 使用unique_ptr确保异常安全
    std::cout << "\n使用智能指针:" << std::endl;
    try {
        auto file = std::make_unique<std::ofstream>("test.txt");
        if (!file->is_open()) {
            throw std::runtime_error("无法打开文件");
        }
        
        *file << "写入测试数据" << std::endl;
        
        // 即使这里抛出异常，文件也会被正确关闭
        throw std::runtime_error("测试异常");
        
    } catch (const std::exception& e) {
        std::cout << "异常处理: " << e.what() << std::endl;
        std::cout << "文件已自动关闭（智能指针析构）" << std::endl;
    }
    
    std::cout << std::endl;
}
```

### 4.3 noexcept说明符

```cpp
#include <iostream>
#include <string>
#include <vector>

// noexcept函数示例
class SafeContainer {
private:
    std::vector<int> data;
    
public:
    // 不抛出异常的函数
    int get(size_t index) const noexcept {
        if (index < data.size()) {
            return data[index];
        }
        return 0;  // 返回默认值而不是抛出异常
    }
    
    void add(int value) noexcept {
        data.push_back(value);
    }
    
    // 可能会抛出异常的函数
    void addWithCheck(int value) {
        if (value < 0) {
            throw std::invalid_argument("值不能为负数");
        }
        data.push_back(value);
    }
    
    // 条件noexcept
    void sort() noexcept(std::is_nothrow_move_constructible<int>::value) {
        std::sort(data.begin(), data.end());
    }
    
    // noexcept操作符
    bool isNoexcept() const noexcept {
        return noexcept(get(0));
    }
};

// 移动构造函数和noexcept
class MovableClass {
private:
    std::vector<int> largeData;
    
public:
    MovableClass() {
        largeData.resize(1000, 42);
    }
    
    // 移动构造函数必须是noexcept才能触发移动语义
    MovableClass(MovableClass&& other) noexcept {
        largeData = std::move(other.largeData);
    }
    
    MovableClass& operator=(MovableClass&& other) noexcept {
        if (this != &other) {
            largeData = std::move(other.largeData);
        }
        return *this;
    }
    
    // 普通的拷贝构造函数
    MovableClass(const MovableClass& other) 
        : largeData(other.largeData) {}
    
    void print() const {
        std::cout << "大小: " << largeData.size() << std::endl;
    }
};

void demonstrateNoexcept() {
    std::cout << "=== noexcept演示 ===" << std::endl;
    
    SafeContainer sc;
    sc.add(1);
    sc.add(2);
    sc.add(3);
    
    std::cout << "获取元素: " << sc.get(1) << std::endl;
    std::cout << "是否noexcept: " << (sc.isNoexcept() ? "是" : "否") << std::endl;
    
    // 测试移动vs拷贝
    std::vector<MovableClass> vec1;
    vec1.emplace_back();
    
    std::cout << "\n测试移动语义:" << std::endl;
    std::vector<MovableClass> vec2;
    
    // 触发移动构造函数
    vec2.push_back(std::move(vec1[0]));
    
    std::cout << "移动完成" << std::endl;
    
    std::cout << std::endl;
}
```

---

## 第5章：文件I/O操作

### 5.1 基本文件操作

```cpp
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

void demonstrateBasicFileIO() {
    std::cout << "=== 基本文件I/O演示 ===" << std::endl;
    
    // 写入文件
    std::ofstream outFile("test.txt");
    if (!outFile.is_open()) {
        std::cerr << "无法打开文件进行写入" << std::endl;
        return;
    }
    
    outFile << "Hello, World!" << std::endl;
    outFile << "这是一个测试文件" << std::endl;
    outFile << 42 << " " << 3.14 << std::endl;
    outFile.close();
    
    std::cout << "文件写入完成" << std::endl;
    
    // 读取文件
    std::ifstream inFile("test.txt");
    if (!inFile.is_open()) {
        std::cerr << "无法打开文件进行读取" << std::endl;
        return;
    }
    
    std::string line;
    std::cout << "文件内容:" << std::endl;
    while (std::getline(inFile, line)) {
        std::cout << line << std::endl;
    }
    inFile.close();
    
    // 二进制文件写入
    std::ofstream binaryOut("binary.dat", std::ios::binary);
    int numbers[] = {1, 2, 3, 4, 5};
    binaryOut.write(reinterpret_cast<char*>(numbers), sizeof(numbers));
    binaryOut.close();
    
    std::cout << "二进制文件写入完成" << std::endl;
    
    // 二进制文件读取
    std::ifstream binaryIn("binary.dat", std::ios::binary);
    int readNumbers[5];
    binaryIn.read(reinterpret_cast<char*>(readNumbers), sizeof(readNumbers));
    binaryIn.close();
    
    std::cout << "读取的数字: ";
    for (int num : readNumbers) {
        std::cout << num << " ";
    }
    std::cout << std::endl << std::endl;
}
```

### 5.2 文件指针操作

```cpp
#include <iostream>
#include <fstream>
#include <string>

void demonstrateFilePositioning() {
    std::cout << "=== 文件指针定位演示 ===" << std::endl;
    
    // 创建测试文件
    std::ofstream createFile("position.txt");
    createFile << "0123456789ABCDEFGHIJ" << std::endl;
    createFile << "这是第二行内容" << std::endl;
    createFile << "这是第三行内容" << std::endl;
    createFile.close();
    
    // 读写文件并演示指针定位
    std::fstream file("position.txt", std::ios::in | std::ios::out);
    
    if (!file.is_open()) {
        std::cerr << "无法打开文件" << std::endl;
        return;
    }
    
    // 获取文件大小
    file.seekg(0, std::ios::end);
    std::streampos fileSize = file.tellg();
    std::cout << "文件大小: " << fileSize << " 字节" << std::endl;
    
    // 从文件开头读取
    file.seekg(0, std::ios::beg);
    std::cout << "从开头读取前10个字符: ";
    std::cout << file.str().substr(0, 10) << std::endl;
    
    // 跳转到指定位置
    file.seekg(5, std::ios::beg);
    char ch;
    file.get(ch);
    std::cout << "位置5的字符: " << ch << std::endl;
    
    // 写入数据到指定位置
    file.seekp(0, std::ios::beg);
    file << "X";  // 替换第一个字符
    
    // 刷新缓冲区
    file.flush();
    
    // 读取整个文件内容
    file.seekg(0, std::ios::beg);
    std::string content((std::istreambuf_iterator<char>(file)),
                       std::istreambuf_iterator<char>());
    
    std::cout << "修改后文件内容: " << content << std::endl;
    
    file.close();
    
    std::cout << std::endl;
}
```

### 5.3 字符串流

```cpp
#include <iostream>
#include <sstream>
#include <vector>
#include <string>
#include <algorithm>

void demonstrateStringStream() {
    std::cout << "=== 字符串流演示 ===" << std::endl;
    
    // ostringstream - 输出字符串流
    std::ostringstream oss;
    oss << "姓名: " << "张三" << std::endl;
    oss << "年龄: " << 25 << std::endl;
    oss << "工资: " << 5000.50 << std::endl;
    
    std::string result = oss.str();
    std::cout << "生成的字符串:" << std::endl;
    std::cout << result << std::endl;
    
    // istringstream - 输入字符串流
    std::string data = "1 Apple 2.50 Red";
    std::istringstream iss(data);
    
    int id;
    std::string name;
    double price;
    std::string color;
    
    iss >> id >> name >> price >> color;
    std::cout << "解析结果:" << std::endl;
    std::cout << "ID: " << id << std::endl;
    std::cout << "名称: " << name << std::endl;
    std::cout << "价格: " << price << std::endl;
    std::cout << "颜色: " << color << std::endl;
    
    // 处理复杂的文本解析
    std::string csvData = "1001,产品A,29.99,红色\n"
                         "1002,产品B,19.99,蓝色\n"
                         "1003,产品C,39.99,绿色";
    
    std::istringstream csvStream(csvData);
    std::string line;
    
    std::cout << "\nCSV数据解析:" << std::endl;
    while (std::getline(csvStream, line)) {
        std::istringstream lineStream(line);
        std::string token;
        std::vector<std::string> fields;
        
        while (std::getline(lineStream, token, ',')) {
            fields.push_back(token);
        }
        
        if (fields.size() >= 4) {
            std::cout << "ID: " << fields[0] 
                     << ", 名称: " << fields[1]
                     << ", 价格: " << fields[2]
                     << ", 颜色: " << fields[3] << std::endl;
        }
    }
    
    std::cout << std::endl;
}
```

### 5.4 文件系统操作（C++17）

```cpp
#include <iostream>
#include <filesystem>
#include <string>

namespace fs = std::filesystem;

void demonstrateFileSystem() {
    std::cout << "=== 文件系统操作演示 ===" << std::endl;
    
    try {
        // 创建目录
        fs::path dirPath = "test_directory";
        if (!fs::exists(dirPath)) {
            fs::create_directory(dirPath);
            std::cout << "创建目录: " << dirPath << std::endl;
        }
        
        // 在目录中创建文件
        fs::path filePath = dirPath / "test_file.txt";
        std::ofstream file(filePath);
        file << "测试文件内容" << std::endl;
        file.close();
        std::cout << "创建文件: " << filePath << std::endl;
        
        // 列出目录内容
        std::cout << "\n目录内容:" << std::endl;
        for (const auto& entry : fs::directory_iterator(dirPath)) {
            std::cout << entry.path().filename() << std::endl;
        }
        
        // 获取文件信息
        std::cout << "\n文件信息:" << std::endl;
        std::cout << "文件大小: " << fs::file_size(filePath) << " 字节" << std::endl;
        std::cout << "是否为普通文件: " << fs::is_regular_file(filePath) << std::endl;
        std::cout << "是否为目录: " << fs::is_directory(dirPath) << std::endl;
        
        // 修改时间
        auto ftime = fs::last_write_time(filePath);
        std::cout << "最后修改时间: " << 
                     std::chrono::duration_cast<std::chrono::seconds>(
                         ftime.time_since_epoch()).count() << std::endl;
        
        // 复制文件
        fs::path copyPath = dirPath / "copy_of_test_file.txt";
        fs::copy_file(filePath, copyPath);
        std::cout << "文件已复制到: " << copyPath << std::endl;
        
        // 路径操作
        std::cout << "\n路径操作:" << std::endl;
        std::cout << "绝对路径: " << fs::absolute(filePath) << std::endl;
        std::cout << "文件名: " << filePath.filename() << std::endl;
        std::cout << "文件扩展名: " << filePath.extension() << std::endl;
        std::cout << "父目录: " << filePath.parent_path() << std::endl;
        
        // 清理测试文件
        fs::remove_all(dirPath);
        std::cout << "\n清理测试文件完成" << std::endl;
        
    } catch (const fs::filesystem_error& e) {
        std::cerr << "文件系统错误: " << e.what() << std::endl;
    }
    
    std::cout << std::endl;
}
```

---

## 第6章：内存管理

### 6.1 动态内存分配

```cpp
#include <iostream>
#include <new>
#include <memory>

void demonstrateDynamicMemory() {
    std::cout << "=== 动态内存分配演示 ===" << std::endl;
    
    // 使用new和delete
    std::cout << "1. 基本new/delete:" << std::endl;
    int* intPtr = new int(42);
    std::cout << "动态分配的int: " << *intPtr << std::endl;
    delete intPtr;
    intPtr = nullptr;
    
    // 数组分配
    std::cout << "\n2. 数组分配:" << std::endl;
    int* arr = new int[5]{1, 2, 3, 4, 5};
    std::cout << "数组内容: ";
    for (int i = 0; i < 5; i++) {
        std::cout << arr[i] << " ";
    }
    std::cout << std::endl;
    delete[] arr;
    arr = nullptr;
    
    // 异常安全的内存分配
    std::cout << "\n3. 异常安全分配:" << std::endl;
    try {
        int* largeArray = new int[1000000];
        // 使用largeArray...
        delete[] largeArray;
    } catch (const std::bad_alloc& e) {
        std::cerr << "内存分配失败: " << e.what() << std::endl;
    }
    
    //placement new
    std::cout << "\n4. Placement new:" << std::endl;
    alignas(int) char buffer[sizeof(int)];
    int* placedPtr = new (buffer) int(123);
    std::cout << "Placement new创建的值: " << *placedPtr << std::endl;
    placedPtr->~int();  // 手动调用析构函数
    
    std::cout << std::endl;
}
```

### 6.2 智能指针详解

```cpp
#include <iostream>
#include <memory>
#include <string>
#include <vector>

class Resource {
private:
    std::string name;
    
public:
    Resource(const std::string& n) : name(n) {
        std::cout << "创建资源: " << name << std::endl;
    }
    
    ~Resource() {
        std::cout << "销毁资源: " << name << std::endl;
    }
    
    void use() {
        std::cout << "使用资源: " << name << std::endl;
    }
};

void demonstrateUniquePtr() {
    std::cout << "=== unique_ptr演示 ===" << std::endl;
    
    // 创建unique_ptr
    auto resource1 = std::make_unique<Resource>("资源1");
    auto resource2 = std::unique_ptr<Resource>(new Resource("资源2"));
    
    // 使用资源
    resource1->use();
    resource2->use();
    
    // 移动语义
    auto movedResource = std::move(resource1);
    if (movedResource) {
        movedResource->use();
    }
    // resource1现在是空指针
    
    // 在容器中使用
    std::vector<std::unique_ptr<Resource>> resources;
    resources.push_back(std::make_unique<Resource>("资源3"));
    resources.push_back(std::unique_ptr<Resource>(new Resource("资源4")));
    
    std::cout << "容器中的资源:" << std::endl;
    for (const auto& res : resources) {
        res->use();
    }
    
    // 自定义删除器
    auto customDeleter = [](Resource* r) {
        std::cout << "自定义删除器清理: ";
        delete r;
    };
    
    std::unique_ptr<Resource, decltype(customDeleter)> 
        customResource(new Resource("自定义资源"), customDeleter);
    
    customResource->use();
    // customResource超出作用域时调用自定义删除器
    
    std::cout << std::endl;
}

void demonstrateSharedPtr() {
    std::cout << "=== shared_ptr演示 ===" << std::endl;
    
    // 创建shared_ptr
    auto resource = std::make_shared<Resource>("共享资源");
    
    std::cout << "引用计数: " << resource.use_count() << std::endl;
    
    // 创建多个shared_ptr指向同一个对象
    auto resource2 = resource;
    auto resource3 = resource;
    
    std::cout << "引用计数: " << resource.use_count() << std::endl;
    
    // 使用资源
    resource->use();
    resource2->use();
    resource3->use();
    
    // 释放一些引用
    resource2.reset();
    resource3.reset();
    
    std::cout << "引用计数: " << resource.use_count() << std::endl;
    
    // weak_ptr用于打破循环引用
    std::weak_ptr<Resource> weakResource = resource;
    
    if (auto locked = weakResource.lock()) {
        std::cout << "通过weak_ptr访问: ";
        locked->use();
    }
    
    std::cout << std::endl;
}

void demonstrateWeakPtr() {
    std::cout << "=== weak_ptr演示 ===" << std::endl;
    
    auto strongResource = std::make_shared<Resource>("强引用资源");
    std::weak_ptr<Resource> weakResource = strongResource;
    
    std::cout << "强引用计数: " << strongResource.use_count() << std::endl;
    std::cout << "weak_ptr有效期: " << !weakResource.expired() << std::endl;
    
    // 访问weak_ptr
    if (auto locked = weakResource.lock()) {
        std::cout << "访问成功: ";
        locked->use();
    }
    
    // 释放强引用
    strongResource.reset();
    
    std::cout << "弱引用有效期: " << !weakResource.expired() << std::endl;
    
    // 现在lock()返回空指针
    if (auto locked = weakResource.lock()) {
        locked->use();
    } else {
        std::cout << "weak_ptr已失效" << std::endl;
    }
    
    std::cout << std::endl;
}
```

### 6.3 内存池和自定义分配器

```cpp
#include <iostream>
#include <memory>
#include <vector>
#include <chrono>

// 简单的内存池实现
template<typename T, size_t PoolSize>
class MemoryPool {
private:
    alignas(T) char pool[sizeof(T) * PoolSize];
    bool used[PoolSize] = {false};
    size_t freeSlots[PoolSize];
    size_t freeCount = 0;
    
public:
    MemoryPool() {
        for (size_t i = 0; i < PoolSize; i++) {
            freeSlots[i] = i;
        }
        freeCount = PoolSize;
    }
    
    T* allocate() {
        if (freeCount == 0) {
            return nullptr;
        }
        
        size_t slot = freeSlots[--freeCount];
        used[slot] = true;
        
        return reinterpret_cast<T*>(&pool[slot * sizeof(T)]);
    }
    
    void deallocate(T* ptr) {
        if (!ptr) return;
        
        size_t slot = (reinterpret_cast<char*>(ptr) - pool) / sizeof(T);
        if (slot < PoolSize && used[slot]) {
            used[slot] = false;
            ptr->~T();
            freeSlots[freeCount++] = slot;
        }
    }
    
    size_t getFreeCount() const { return freeCount; }
    size_t getUsedCount() const { return PoolSize - freeCount; }
};

// 使用内存池的自定义分配器
template<typename T, size_t PoolSize>
class PoolAllocator {
public:
    using value_type = T;
    static MemoryPool<T, PoolSize>& getPool() {
        static MemoryPool<T, PoolSize> pool;
        return pool;
    }
    
    PoolAllocator() = default;
    
    template<typename U>
    PoolAllocator(const PoolAllocator<U, PoolSize>&) {}
    
    T* allocate(size_t n) {
        if (n != 1) {
            throw std::bad_alloc();
        }
        T* ptr = getPool().allocate();
        if (!ptr) {
            throw std::bad_alloc();
        }
        return new (ptr) T();
    }
    
    void deallocate(T* ptr, size_t n) {
        if (n == 1) {
            getPool().deallocate(ptr);
        }
    }
    
    template<typename U>
    bool operator==(const PoolAllocator<U, PoolSize>&) const {
        return true;
    }
    
    template<typename U, size_t OtherSize>
    bool operator==(const PoolAllocator<U, OtherSize>&) const {
        return false;
    }
};

void demonstrateMemoryPool() {
    std::cout << "=== 内存池演示 ===" << std::endl;
    
    MemoryPool<int, 10> pool;
    
    std::cout << "初始状态: 空闲=" << pool.getFreeCount() 
             << ", 已用=" << pool.getUsedCount() << std::endl;
    
    // 分配多个对象
    int* ptrs[15];
    for (int i = 0; i < 15; i++) {
        ptrs[i] = pool.allocate();
        if (ptrs[i]) {
            *ptrs[i] = i * 10;
        }
    }
    
    std::cout << "分配后: 空闲=" << pool.getFreeCount() 
             << ", 已用=" << pool.getUsedCount() << std::endl;
    
    // 使用分配的对象
    std::cout << "分配的对象: ";
    for (int i = 0; i < 15; i++) {
        if (ptrs[i]) {
            std::cout << *ptrs[i] << " ";
        }
    }
    std::cout << std::endl;
    
    // 释放部分对象
    for (int i = 0; i < 10; i++) {
        if (ptrs[i]) {
            pool.deallocate(ptrs[i]);
            ptrs[i] = nullptr;
        }
    }
    
    std::cout << "释放后: 空闲=" << pool.getFreeCount() 
             << ", 已用=" << pool.getUsedCount() << std::endl;
    
    std::cout << std::endl;
}

void demonstrateCustomAllocator() {
    std::cout << "=== 自定义分配器演示 ===" << std::endl;
    
    // 使用自定义分配器的vector
    using PoolVector = std::vector<int, PoolAllocator<int, 20>>;
    PoolVector vec;
    
    auto start = std::chrono::high_resolution_clock::now();
    
    for (int i = 0; i < 15; i++) {
        vec.push_back(i * 100);
    }
    
    auto end = std::chrono::high_resolution_clock::now();
    auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
    
    std::cout << "自定义分配器vector内容: ";
    for (int x : vec) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    std::cout << "用时: " << duration.count() << " 微秒" << std::endl;
    
    std::cout << "内存池状态: 空闲=" 
             << PoolAllocator<int, 20>::getPool().getFreeCount()
             << ", 已用=" 
             << PoolAllocator<int, 20>::getPool().getUsedCount() << std::endl;
    
    std::cout << std::endl;
}
```

---

## 第7章：实战STL应用项目

### 7.1 学生管理系统

```cpp
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <string>
#include <fstream>
#include <sstream>

class Student {
private:
    int id;
    std::string name;
    int age;
    double grade;
    
public:
    Student(int i = 0, const std::string& n = "", int a = 0, double g = 0.0)
        : id(i), name(n), age(a), grade(g) {}
    
    // Getters
    int getId() const { return id; }
    std::string getName() const { return name; }
    int getAge() const { return age; }
    double getGrade() const { return grade; }
    
    // Setters
    void setGrade(double g) { grade = g; }
    void setAge(int a) { age = a; }
    
    bool operator<(const Student& other) const {
        return grade > other.grade;  // 按成绩降序排序
    }
    
    std::string toString() const {
        return "ID: " + std::to_string(id) + 
               ", 姓名: " + name + 
               ", 年龄: " + std::to_string(age) + 
               ", 成绩: " + std::to_string(grade);
    }
};

class StudentManagementSystem {
private:
    std::map<int, Student> students;
    std::set<Student> sortedStudents;
    
public:
    void addStudent(const Student& student) {
        students[student.getId()] = student;
        sortedStudents.insert(student);
    }
    
    void removeStudent(int id) {
        auto it = students.find(id);
        if (it != students.end()) {
            sortedStudents.erase(it->second);
            students.erase(it);
        }
    }
    
    Student* findStudent(int id) {
        auto it = students.find(id);
        return (it != students.end()) ? &it->second : nullptr;
    }
    
    void updateGrade(int id, double grade) {
        auto student = findStudent(id);
        if (student) {
            sortedStudents.erase(*student);
            student->setGrade(grade);
            sortedStudents.insert(*student);
        }
    }
    
    void displayAllStudents() const {
        std::cout << "=== 所有学生信息 ===" << std::endl;
        for (const auto& [id, student] : students) {
            std::cout << student.toString() << std::endl;
        }
    }
    
    void displayTopStudents(int n) const {
        std::cout << "=== 前" << n << "名学生 ===" << std::endl;
        auto it = sortedStudents.begin();
        for (int i = 0; i < n && it != sortedStudents.end(); i++, ++it) {
            std::cout << (i + 1) << ". " << it->toString() << std::endl;
        }
    }
    
    void displayByAgeRange(int minAge, int maxAge) const {
        std::cout << "=== 年龄范围" << minAge << "-" << maxAge << "的学生 ===" << std::endl;
        for (const auto& [id, student] : students) {
            if (student.getAge() >= minAge && student.getAge() <= maxAge) {
                std::cout << student.toString() << std::endl;
            }
        }
    }
    
    double calculateAverageGrade() const {
        if (students.empty()) return 0.0;
        
        double total = 0.0;
        for (const auto& [id, student] : students) {
            total += student.getGrade();
        }
        return total / students.size();
    }
    
    void saveToFile(const std::string& filename) const {
        std::ofstream file(filename);
        if (file.is_open()) {
            for (const auto& [id, student] : students) {
                file << student.getId() << ","
                     << student.getName() << ","
                     << student.getAge() << ","
                     << student.getGrade() << std::endl;
            }
            std::cout << "数据已保存到文件: " << filename << std::endl;
        }
    }
    
    void loadFromFile(const std::string& filename) {
        std::ifstream file(filename);
        if (file.is_open()) {
            students.clear();
            sortedStudents.clear();
            
            std::string line;
            while (std::getline(file, line)) {
                std::istringstream iss(line);
                int id, age;
                std::string name;
                double grade;
                
                if (iss >> id >> name >> age >> grade) {
                    // 去掉逗号
                    name = name.substr(0, name.length() - 1);
                    addStudent(Student(id, name, age, grade));
                }
            }
            std::cout << "数据已从文件加载: " << filename << std::endl;
        }
    }
    
    // 统计功能
    std::map<int, int> getAgeDistribution() const {
        std::map<int, int> distribution;
        for (const auto& [id, student] : students) {
            distribution[student.getAge()]++;
        }
        return distribution;
    }
    
    std::vector<Student> getStudentsAboveGrade(double minGrade) const {
        std::vector<Student> result;
        std::copy_if(students.begin(), students.end(), 
                    std::back_inserter(result),
                    [minGrade](const auto& pair) {
                        return pair.second.getGrade() >= minGrade;
                    });
        return result;
    }
};

void demonstrateStudentManagementSystem() {
    std::cout << "=== 学生管理系统演示 ===" << std::endl;
    
    StudentManagementSystem sms;
    
    // 添加学生
    sms.addStudent(Student(1001, "张三", 20, 85.5));
    sms.addStudent(Student(1002, "李四", 21, 92.0));
    sms.addStudent(Student(1003, "王五", 19, 78.3));
    sms.addStudent(Student(1004, "赵六", 22, 88.7));
    sms.addStudent(Student(1005, "钱七", 20, 95.2));
    
    // 显示所有学生
    sms.displayAllStudents();
    
    std::cout << "\n平均成绩: " << sms.calculateAverageGrade() << std::endl;
    
    // 显示前3名学生
    sms.displayTopStudents(3);
    
    // 查找学生
    auto student = sms.findStudent(1003);
    if (student) {
        std::cout << "\n找到学生: " << student->toString() << std::endl;
    }
    
    // 更新成绩
    sms.updateGrade(1003, 82.5);
    std::cout << "\n更新成绩后:" << std::endl;
    sms.displayTopStudents(3);
    
    // 年龄分布
    auto ageDist = sms.getAgeDistribution();
    std::cout << "\n年龄分布:" << std::endl;
    for (const auto& [age, count] : ageDist) {
        std::cout << age << "岁: " << count << "人" << std::endl;
    }
    
    // 成绩高于90分的学生
    auto excellentStudents = sms.getStudentsAboveGrade(90.0);
    std::cout << "\n成绩高于90分的学生:" << std::endl;
    for (const auto& stu : excellentStudents) {
        std::cout << stu.toString() << std::endl;
    }
    
    // 保存数据
    sms.saveToFile("students.txt");
    
    std::cout << std::endl;
}
```

### 7.2 文本处理工具

```cpp
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <regex>

class TextProcessor {
private:
    std::string text;
    std::vector<std::string> words;
    std::map<std::string, int> wordCount;
    
    void processWords() {
        words.clear();
        wordCount.clear();
        
        // 使用正则表达式分割单词
        std::regex wordRegex("[a-zA-Z]+");
        auto wordsBegin = std::sregex_iterator(text.begin(), text.end(), wordRegex);
        auto wordsEnd = std::sregex_iterator();
        
        for (auto it = wordsBegin; it != wordsEnd; ++it) {
            std::string word = it->str();
            std::transform(word.begin(), word.end(), word.begin(), ::tolower);
            words.push_back(word);
            wordCount[word]++;
        }
    }
    
public:
    TextProcessor() = default;
    
    void loadFromFile(const std::string& filename) {
        std::ifstream file(filename);
        if (file.is_open()) {
            std::stringstream buffer;
            buffer << file.rdbuf();
            text = buffer.str();
            processWords();
        }
    }
    
    void loadFromString(const std::string& input) {
        text = input;
        processWords();
    }
    
    size_t getWordCount() const {
        return words.size();
    }
    
    size_t getUniqueWordCount() const {
        return wordCount.size();
    }
    
    std::vector<std::pair<std::string, int>> getMostFrequentWords(int n) const {
        std::vector<std::pair<std::string, int>> freqWords(wordCount.begin(), wordCount.end());
        std::sort(freqWords.begin(), freqWords.end(),
                  [](const auto& a, const auto& b) {
                      return a.second > b.second;
                  });
        
        if (n > 0 && n < freqWords.size()) {
            freqWords.resize(n);
        }
        return freqWords;
    }
    
    std::vector<std::string> getLongWords(int minLength) const {
        std::vector<std::string> longWords;
        std::copy_if(words.begin(), words.end(), std::back_ins_inserter(longWords),
                     [minLength](const std::string& word) {
                         return word.length() >= minLength;
                     });
        
        std::sort(longWords.begin(), longWords.end());
        longWords.erase(std::unique(longWords.begin(), longWords.end()), longWords.end());
        return longWords;
    }
    
    std::map<char, int> getCharacterFrequency() const {
        std::map<char, int> charFreq;
        for (char c : text) {
            if (std::isalpha(c)) {
                charFreq[std::tolower(c)]++;
            }
        }
        return charFreq;
    }
    
    std::vector<std::string> searchWords(const std::string& pattern) const {
        std::vector<std::string> matches;
        std::regex patternRegex(pattern);
        
        for (const auto& word : words) {
            if (std::regex_search(word, patternRegex)) {
                matches.push_back(word);
            }
        }
        
        std::sort(matches.begin(), matches.end());
        matches.erase(std::unique(matches.begin(), matches.end()), matches.end());
        return matches;
    }
    
    void displayStatistics() const {
        std::cout << "=== 文本统计信息 ===" << std::endl;
        std::cout << "总词数: " << getWordCount() << std::endl;
        std::cout << "不重复词数: " << getUniqueWordCount() << std::endl;
        
        // 最频繁的词
        auto topWords = getMostFrequentWords(10);
        std::cout << "\n最频繁的10个词:" << std::endl;
        for (const auto& [word, count] : topWords) {
            std::cout << word << ": " << count << std::endl;
        }
        
        // 字符频率
        auto charFreq = getCharacterFrequency();
        std::cout << "\n字符频率:" << std::endl;
        for (const auto& [ch, freq] : charFreq) {
            std::cout << ch << ": " << freq << std::endl;
        }
    }
    
    void saveWordCount(const std::string& filename) const {
        std::ofstream file(filename);
        if (file.is_open()) {
            auto sortedWords = getMostFrequentWords(0); // 获取所有词
            for (const auto& [word, count] : sortedWords) {
                file << word << ": " << count << std::endl;
            }
        }
    }
};

void demonstrateTextProcessor() {
    std::cout << "=== 文本处理工具演示 ===" << std::endl;
    
    TextProcessor processor;
    
    // 示例文本
    std::string sampleText = 
        "Hello world! This is a sample text. "
        "The text processing tool can count words, "
        "find frequent words, and analyze text structure. "
        "Hello again! This demonstrates word counting.";
    
    processor.loadFromString(sampleText);
    processor.displayStatistics();
    
    // 长单词
    auto longWords = processor.getLongWords(6);
    std::cout << "\n长度大于6的单词:" << std::endl;
    for (const auto& word : longWords) {
        std::cout << word << " ";
    }
    std::cout << std::endl;
    
    // 搜索包含特定模式的单词
    auto hWords = processor.searchWords("h.*");
    std::cout << "\n以h开头的单词:" << std::endl;
    for (const auto& word : hWords) {
        std::cout << word << " ";
    }
    std::cout << std::endl;
    
    // 创建示例文件进行测试
    std::ofstream testFile("sample.txt");
    testFile << sampleText;
    testFile.close();
    
    // 从文件加载
    TextProcessor fileProcessor;
    fileProcessor.loadFromFile("sample.txt");
    std::cout << "\n从文件加载的文本统计:" << std::endl;
    std::cout << "总词数: " << fileProcessor.getWordCount() << std::endl;
    std::cout << "不重复词数: " << fileProcessor.getUniqueWordCount() << std::endl;
    
    // 保存词频统计
    fileProcessor.saveWordCount("word_frequency.txt");
    
    std::cout << std::endl;
}
```

---

## 第8章：代码示例和练习

### 8.1 综合练习题

#### 练习1：自定义容器实现

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <stdexcept>

// 实现一个简单的栈容器
template<typename T>
class Stack {
private:
    std::vector<T> data;
    
public:
    void push(const T& item) {
        data.push_back(item);
    }
    
    void push(T&& item) {
        data.push_back(std::move(item));
    }
    
    void pop() {
        if (data.empty()) {
            throw std::out_of_range("栈为空");
        }
        data.pop_back();
    }
    
    T& top() {
        if (data.empty()) {
            throw std::out_of_range("栈为空");
        }
        return data.back();
    }
    
    const T& top() const {
        if (data.empty()) {
            throw std::out_of_range("栈为空");
        }
        return data.back();
    }
    
    bool empty() const {
        return data.empty();
    }
    
    size_t size() const {
        return data.size();
    }
    
    void clear() {
        data.clear();
    }
};

// 练习函数
void practiceStack() {
    std::cout << "=== 栈容器练习 ===" << std::endl;
    
    Stack<int> stack;
    
    // 测试基本操作
    try {
        stack.push(10);
        stack.push(20);
        stack.push(30);
        
        std::cout << "栈大小: " << stack.size() << std::endl;
        std::cout << "栈顶元素: " << stack.top() << std::endl;
        
        stack.pop();
        std::cout << "弹出后栈顶: " << stack.top() << std::endl;
        
        stack.clear();
        std::cout << "清空后栈大小: " << stack.size() << std::endl;
        
    } catch (const std::exception& e) {
        std::cout << "异常: " << e.what() << std::endl;
    }
    
    // 测试异常情况
    Stack<int> emptyStack;
    try {
        emptyStack.pop();  // 应该抛出异常
    } catch (const std::out_of_range& e) {
        std::cout << "正确捕获异常: " << e.what() << std::endl;
    }
}
```

#### 练习2：算法应用

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <functional>

// 实现一些常用的算法
template<typename Container>
void bubbleSort(Container& vec) {
    for (size_t i = 0; i < vec.size(); ++i) {
        for (size_t j = 0; j < vec.size() - i - 1; ++j) {
            if (vec[j] > vec[j + 1]) {
                std::swap(vec[j], vec[j + 1]);
            }
        }
    }
}

template<typename Container, typename Predicate>
Container filter(const Container& input, Predicate pred) {
    Container result;
    std::copy_if(input.begin(), input.end(), std::back_inserter(result), pred);
    return result;
}

template<typename Container, typename Function>
void transformInPlace(Container& vec, Function func) {
    std::transform(vec.begin(), vec.end(), vec.begin(), func);
}

void practiceAlgorithms() {
    std::cout << "=== 算法练习 ===" << std::endl;
    
    // 排序练习
    std::vector<int> numbers = {64, 34, 25, 12, 22, 11, 90};
    std::cout << "原始数组: ";
    for (int n : numbers) std::cout << n << " ";
    std::cout << std::endl;
    
    bubbleSort(numbers);
    std::cout << "冒泡排序后: ";
    for (int n : numbers) std::cout << n << " ";
    std::cout << std::endl;
    
    // 过滤操作
    std::vector<int> evens = filter(numbers, [](int n) { return n % 2 == 0; });
    std::cout << "偶数: ";
    for (int n : evens) std::cout << n << " ";
    std::cout << std::endl;
    
    // 变换操作
    transformInPlace(numbers, [](int n) { return n * n; });
    std::cout << "平方后: ";
    for (int n : numbers) std::cout << n << " ";
    std::cout << std::endl;
    
    // 使用标准库算法
    std::vector<double> grades = {85.5, 92.0, 78.3, 88.7, 95.2, 82.1, 90.5};
    
    double average = std::accumulate(grades.begin(), grades.end(), 0.0) / grades.size();
    std::cout << "平均分: " << average << std::endl;
    
    auto maxGrade = std::max_element(grades.begin(), grades.end());
    auto minGrade = std::min_element(grades.begin(), grades.end());
    std::cout << "最高分: " << *maxGrade << ", 最低分: " << *minGrade << std::endl;
    
    auto excellentCount = std::count_if(grades.begin(), grades.end(), 
                                       [](double g) { return g >= 90.0; });
    std::cout << "优秀(>=90)学生数: " << excellentCount << std::endl;
}
```

#### 练习3：智能指针应用

```cpp
#include <iostream>
#include <memory>
#include <vector>
#include <string>

class DatabaseConnection {
private:
    std::string connectionString;
    bool connected;
    
public:
    DatabaseConnection(const std::string& conn) 
        : connectionString(conn), connected(true) {
        std::cout << "建立数据库连接: " << connectionString << std::endl;
    }
    
    ~DatabaseConnection() {
        if (connected) {
            std::cout << "关闭数据库连接: " << connectionString << std::endl;
            connected = false;
        }
    }
    
    void executeQuery(const std::string& query) {
        if (!connected) {
            throw std::runtime_error("数据库连接已断开");
        }
        std::cout << "执行查询: " << query << std::endl;
    }
    
    bool isConnected() const { return connected; }
};

void practiceSmartPointers() {
    std::cout << "=== 智能指针练习 ===" << std::endl;
    
    // 使用unique_ptr管理数据库连接
    {
        auto dbConn = std::make_unique<DatabaseConnection>("mysql://localhost:3306/test");
        dbConn->executeQuery("SELECT * FROM users");
        
        // 转移所有权
        auto anotherConn = std::move(dbConn);
        if (!dbConn) {
            std::cout << "原unique_ptr已为空" << std::endl;
        }
        anotherConn->executeQuery("SELECT COUNT(*) FROM orders");
    } // anotherConn超出作用域，连接自动关闭
    
    std::cout << std::endl;
    
    // 使用shared_ptr管理数据库连接池
    {
        class DatabasePool {
        private:
            std::vector<std::shared_ptr<DatabaseConnection>> connections;
            
        public:
            std::shared_ptr<DatabaseConnection> getConnection() {
                for (auto& conn : connections) {
                    if (!conn) {
                        conn = std::make_shared<DatabaseConnection>("pool://localhost/db");
                    }
                }
                if (connections.empty()) {
                    connections.push_back(std::make_shared<DatabaseConnection>("pool://localhost/db"));
                }
                return connections.back();
            }
        };
        
        DatabasePool pool;
        
        {
            auto conn1 = pool.getConnection();
            auto conn2 = pool.getConnection();
            
            std::cout << "引用计数: " << conn1.use_count() << std::endl;
        } // conn1和conn2超出作用域，但连接仍在池中
        
        auto conn3 = pool.getConnection();
        std::cout << "新连接引用计数: " << conn3.use_count() << std::endl;
    }
    
    std::cout << std::endl;
    
    // 使用weak_ptr避免循环引用
    class Parent;
    class Child;
    
    class Parent {
    public:
        std::string name;
        std::weak_ptr<Child> child;  // 使用weak_ptr避免循环引用
        
        Parent(const std::string& n) : name(n) {
            std::cout << "创建父对象: " << name << std::endl;
        }
        
        ~Parent() {
            std::cout << "销毁父对象: " << name << std::endl;
        }
    };
    
    class Child {
    public:
        std::string name;
        std::weak_ptr<Parent> parent;  // 使用weak_ptr
        
        Child(const std::string& n) : name(n) {
            std::cout << "创建子对象: " << name << std::endl;
        }
        
        ~Child() {
            std::cout << "销毁子对象: " << name << std::endl;
        }
    };
    
    {
        auto parent = std::make_shared<Parent>("父亲");
        auto child = std::make_shared<Child>("孩子");
        
        parent->child = child;
        child->parent = parent;
        
        std::cout << "父对象引用计数: " << parent.use_count() << std::endl;
        std::cout << "子对象引用计数: " << child.use_count() << std::endl;
    } // 正常销毁，没有循环引用问题
}
```

### 8.2 进阶项目

#### 项目1：简化版STL实现

```cpp
#include <iostream>
#include <memory>
#include <algorithm>

// 简化的vector实现
template<typename T>
class SimpleVector {
private:
    T* data;
    size_t capacity;
    size_t size_;
    
    void ensureCapacity(size_t minCapacity) {
        if (minCapacity > capacity) {
            size_t newCapacity = std::max(capacity * 2, minCapacity);
            T* newData = new T[newCapacity];
            
            for (size_t i = 0; i < size_; i++) {
                newData[i] = std::move(data[i]);
            }
            
            delete[] data;
            data = newData;
            capacity = newCapacity;
        }
    }
    
public:
    SimpleVector() : data(nullptr), capacity(0), size_(0) {}
    
    SimpleVector(size_t count, const T& value) : size_(count), capacity(count) {
        data = new T[capacity];
        std::uninitialized_fill_n(data, size_, value);
    }
    
    SimpleVector(const SimpleVector& other) : size_(other.size_), capacity(other.size_) {
        data = new T[capacity];
        std::uninitialized_copy(other.data, other.data + other.size_, data);
    }
    
    SimpleVector(SimpleVector&& other) noexcept 
        : data(other.data), capacity(other.capacity), size_(other.size_) {
        other.data = nullptr;
        other.capacity = 0;
        other.size_ = 0;
    }
    
    ~SimpleVector() {
        delete[] data;
    }
    
    SimpleVector& operator=(const SimpleVector& other) {
        if (this != &other) {
            delete[] data;
            size_ = other.size_;
            capacity = other.capacity;
            data = new T[capacity];
            std::uninitialized_copy(other.data, other.data + other.size_, data);
        }
        return *this;
    }
    
    SimpleVector& operator=(SimpleVector&& other) noexcept {
        if (this != &other) {
            delete[] data;
            data = other.data;
            capacity = other.capacity;
            size_ = other.size_;
            
            other.data = nullptr;
            other.capacity = 0;
            other.size_ = 0;
        }
        return *this;
    }
    
    void push_back(const T& value) {
        ensureCapacity(size_ + 1);
        new (data + size_) T(value);
        size_++;
    }
    
    void push_back(T&& value) {
        ensureCapacity(size_ + 1);
        new (data + size_) T(std::move(value));
        size_++;
    }
    
    void pop_back() {
        if (size_ > 0) {
            size_--;
            data[size_].~T();
        }
    }
    
    T& operator[](size_t index) {
        return data[index];
    }
    
    const T& operator[](size_t index) const {
        return data[index];
    }
    
    size_t size() const { return size_; }
    bool empty() const { return size_ == 0; }
    
    T* begin() { return data; }
    T* end() { return data + size_; }
    const T* begin() const { return data; }
    const T* end() const { return data + size_; }
};

void demonstrateSimpleVector() {
    std::cout << "=== SimpleVector演示 ===" << std::endl;
    
    SimpleVector<int> vec;
    
    // 测试基本操作
    std::cout << "添加元素: ";
    for (int i = 0; i < 10; i++) {
        vec.push_back(i * 10);
        std::cout << vec[i] << " ";
    }
    std::cout << std::endl;
    
    std::cout << "Vector大小: " << vec.size() << std::endl;
    std::cout << "遍历元素: ";
    for (int x : vec) {
        std::cout << x << " ";
    }
    std::cout << std::endl;
    
    // 测试移动语义
    SimpleVector<int> vec2 = std::move(vec);
    std::cout << "移动后vec2大小: " << vec2.size() << std::endl;
    std::cout << "移动后vec大小: " << vec.size() << std::endl;
    
    std::cout << std::endl;
}
```

#### 项目2：事件驱动系统

```cpp
#include <iostream>
#include <functional>
#include <vector>
#include <map>
#include <string>
#include <memory>

class EventBase {
public:
    virtual ~EventBase() = default;
    virtual void execute() = 0;
};

template<typename... Args>
class Event : public EventBase {
private:
    std::function<void(Args...)> callback;
    std::tuple<Args...> args;
    
public:
    Event(std::function<void(Args...)> cb, Args... a) 
        : callback(cb), args(a...) {}
    
    void execute() override {
        std::apply(callback, args);
    }
};

class EventManager {
private:
    std::map<std::string, std::vector<std::unique_ptr<EventBase>>> eventMap;
    
public:
    template<typename... Args>
    void subscribe(const std::string& eventName, std::function<void(Args...)> callback, Args... args) {
        auto event = std::make_unique<Event<Args...>>(callback, args...);
        eventMap[eventName].push_back(std::move(event));
    }
    
    void trigger(const std::string& eventName) {
        auto it = eventMap.find(eventName);
        if (it != eventMap.end()) {
            for (auto& event : it->second) {
                event->execute();
            }
        }
    }
    
    void unsubscribe(const std::string& eventName) {
        eventMap.erase(eventName);
    }
    
    size_t getEventCount(const std::string& eventName) const {
        auto it = eventMap.find(eventName);
        return (it != eventMap.end()) ? it->second.size() : 0;
    }
};

void demonstrateEventSystem() {
    std::cout << "=== 事件系统演示 ===" << std::endl;
    
    EventManager eventManager;
    
    // 订阅事件
    eventManager.subscribe("player_login", [](const std::string& name) {
        std::cout << "玩家 " << name << " 登录了游戏" << std::endl;
    }, "张三");
    
    eventManager.subscribe("player_login", [](const std::string& name) {
        std::cout << "欢迎回来，" << name << "!" << std::endl;
    }, "张三");
    
    eventManager.subscribe("level_up", [](int level, const std::string& name) {
        std::cout << "恭喜 " << name << " 升级到 " << level << " 级!" << std::endl;
    }, 10, "李四");
    
    eventManager.subscribe("item_acquired", [](const std::string& item, int quantity) {
        std::cout << "获得物品: " << item << " x" << quantity << std::endl;
    }, "魔法剑", 1);
    
    // 触发事件
    std::cout << "触发玩家登录事件:" << std::endl;
    eventManager.trigger("player_login");
    
    std::cout << "\n触发升级事件:" << std::endl;
    eventManager.trigger("level_up");
    
    std::cout << "\n触发获得物品事件:" << std::endl;
    eventManager.trigger("item_acquired");
    
    // 事件统计
    std::cout << "\n事件统计:" << std::endl;
    std::cout << "player_login 事件数量: " << eventManager.getEventCount("player_login") << std::endl;
    std::cout << "level_up 事件数量: " << eventManager.getEventCount("level_up") << std::endl;
    std::cout << "item_acquired 事件数量: " << eventManager.getEventCount("item_acquired") << std::endl;
    
    std::cout << std::endl;
}
```

### 8.3 综合练习

```cpp
void comprehensiveExercises() {
    std::cout << "=== 综合练习 ===" << std::endl;
    
    // 练习1：栈容器
    practiceStack();
    
    // 练习2：算法应用
    practiceAlgorithms();
    
    // 练习3：智能指针
    practiceSmartPointers();
    
    // 练习4：简化版STL
    demonstrateSimpleVector();
    
    // 练习5：事件系统
    demonstrateEventSystem();
    
    // 练习6：学生管理系统
    demonstrateStudentManagementSystem();
    
    // 练习7：文本处理
    demonstrateTextProcessor();
}
```

---

## 总结

本教程涵盖了C++高级特性的核心内容：

### 主要知识点：

1. **模板编程**：函数模板、类模板、模板特化、可变参数模板
2. **STL标准库**：容器、迭代器、算法、适配器
3. **异常处理**：RAII、异常安全、noexcept
4. **文件I/O**：文件操作、字符串流、文件系统
5. **内存管理**：动态分配、智能指针、内存池
6. **实战项目**：学生管理、文本处理、事件系统

### 学习建议：

1. **理论与实践结合**：每个概念都要通过代码示例加深理解
2. **循序渐进**：从基础模板开始，逐步学习复杂特性
3. **多做练习**：通过实际项目巩固所学知识
4. **关注性能**：理解不同STL容器和算法的性能特点
5. **培养习惯**：使用RAII和智能指针管理资源

### 进阶方向：

- C++11/14/17/20新特性
- 设计模式和设计原则
- 多线程编程
- 性能优化技术
- 现代C++最佳实践

通过本教程的学习，读者应该能够熟练运用C++的高级特性进行实际项目开发。
