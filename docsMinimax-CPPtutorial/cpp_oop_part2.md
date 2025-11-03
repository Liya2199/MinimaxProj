# C++面向对象编程教程（第二部分）

## 📋 教程概述

本部分将带您深入C++面向对象编程的世界，从类和对象的基础概念到复杂的设计模式应用。我们将通过8个章节的系统学习，配合丰富的代码示例和实战项目，让您全面掌握C++面向对象编程的核心技能。

---

## 第1章：类和对象基础

### 🎯 学习目标
- 理解类和对象的概念
- 掌握类的定义和对象的创建
- 学会使用成员变量和成员函数
- 理解封装的概念

### 📖 理论讲解

#### 1.1 什么是类和对象？

**类（Class）** 是对象的蓝图或模板，它定义了一组属性（成员变量）和行为（成员函数）。**对象（Object）** 是类的实例化结果，是内存中的实际存在。

想象一下：
- **类** 就像汽车的图纸（规定了汽车有什么零件，如何工作）
- **对象** 就像根据图纸制造出来的具体汽车

#### 1.2 类的定义语法

```cpp
class 类名 {
private:
    // 私有成员 - 只能在类内部访问
    成员变量声明;

public:
    // 公共成员 - 可以在类外部访问
    成员函数声明;
};
```

#### 1.3 封装的概念

封装是面向对象的三大特性之一，它将数据和操作数据的方法绑定在一起，并隐藏对象的内部实现细节。

- **私有成员（private）**：只能在类的内部访问
- **公共成员（public）**：可以在类的外部访问

### 💻 代码示例

#### 示例1：最简单的类定义

```cpp
#include <iostream>
#include <string>
using namespace std;

// 定义一个学生类
class Student {
private:
    string name;        // 姓名
    int age;           // 年龄
    double score;      // 成绩

public:
    // 设置学生信息
    void setInfo(string n, int a, double s) {
        name = n;
        age = a;
        score = s;
    }

    // 显示学生信息
    void displayInfo() {
        cout << "姓名: " << name << endl;
        cout << "年龄: " << age << "岁" << endl;
        cout << "成绩: " << score << "分" << endl;
    }

    // 获取姓名
    string getName() {
        return name;
    }

    // 获取成绩
    double getScore() {
        return score;
    }
};

int main() {
    // 创建对象
    Student student1;
    
    // 设置信息
    student1.setInfo("张三", 20, 95.5);
    
    // 显示信息
    student1.displayInfo();
    
    return 0;
}
```

#### 示例2：带构造函数的类

```cpp
#include <iostream>
#include <string>
using namespace std;

class Rectangle {
private:
    double width;
    double height;

public:
    // 默认构造函数
    Rectangle() {
        width = 0;
        height = 0;
        cout << "默认构造函数被调用" << endl;
    }

    // 带参数构造函数
    Rectangle(double w, double h) {
        width = w;
        height = h;
        cout << "带参数构造函数被调用: " << w << " x " << h << endl;
    }

    // 计算面积
    double getArea() {
        return width * height;
    }

    // 计算周长
    double getPerimeter() {
        return 2 * (width + height);
    }

    // 设置尺寸
    void setDimensions(double w, double h) {
        width = w;
        height = h;
    }

    // 显示信息
    void display() {
        cout << "矩形尺寸: " << width << " x " << height << endl;
        cout << "面积: " << getArea() << endl;
        cout << "周长: " << getPerimeter() << endl;
    }
};

int main() {
    Rectangle rect1;           // 调用默认构造函数
    Rectangle rect2(5.0, 3.0); // 调用带参数构造函数
    
    rect1.display();
    rect2.display();
    
    return 0;
}
```

#### 示例3：this指针的使用

```cpp
#include <iostream>
#include <string>
using namespace std;

class Point {
private:
    int x;
    int y;

public:
    // 构造函数
    Point(int x, int y) {
        this->x = x;  // 使用this指针区分成员变量和参数
        this->y = y;
    }

    // 设置坐标
    void setCoordinates(int x, int y) {
        this->x = x;
        this->y = y;
    }

    // 移动点
    void move(int dx, int dy) {
        this->x += dx;
        this->y += dy;
    }

    // 显示坐标
    void display() {
        cout << "坐标: (" << x << ", " << y << ")" << endl;
    }

    // 获取距离原点的距离
    double getDistance() {
        return sqrt(x * x + y * y);
    }
};

int main() {
    Point p1(3, 4);
    Point p2(1, 1);
    
    cout << "初始位置:" << endl;
    p1.display();
    p2.display();
    
    cout << "\n移动后:" << endl;
    p1.move(2, 3);
    p2.move(-1, 2);
    
    p1.display();
    p2.display();
    
    cout << "\n到原点的距离:" << endl;
    cout << "p1: " << p1.getDistance() << endl;
    cout << "p2: " << p2.getDistance() << endl;
    
    return 0;
}
```

#### 示例4：静态成员变量

```cpp
#include <iostream>
#include <string>
using namespace std;

class BankAccount {
private:
    string accountNumber;
    string ownerName;
    double balance;
    static int totalAccounts; // 静态成员变量

public:
    // 构造函数
    BankAccount(string number, string name, double initialBalance) {
        accountNumber = number;
        ownerName = name;
        balance = initialBalance;
        totalAccounts++; // 每创建一个账户，总数加1
        cout << "账户创建成功! 当前总账户数: " << totalAccounts << endl;
    }

    // 析构函数
    ~BankAccount() {
        totalAccounts--;
        cout << "账户 " << accountNumber << " 被销毁，当前总账户数: " << totalAccounts << endl;
    }

    // 存款
    void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
            cout << "存款成功! 存款金额: " << amount << "，当前余额: " << balance << endl;
        } else {
            cout << "存款金额必须为正数!" << endl;
        }
    }

    // 取款
    void withdraw(double amount) {
        if (amount > 0 && amount <= balance) {
            balance -= amount;
            cout << "取款成功! 取款金额: " << amount << "，当前余额: " << balance << endl;
        } else {
            cout << "取款失败! 请检查金额是否正确" << endl;
        }
    }

    // 显示账户信息
    void display() {
        cout << "账户号码: " << accountNumber << endl;
        cout << "账户姓名: " << ownerName << endl;
        cout << "账户余额: " << balance << "元" << endl;
    }

    // 静态函数 - 获取总账户数
    static int getTotalAccounts() {
        return totalAccounts;
    }
};

// 静态成员变量初始化
int BankAccount::totalAccounts = 0;

int main() {
    cout << "初始总账户数: " << BankAccount::getTotalAccounts() << endl;
    
    BankAccount acc1("001", "张三", 1000);
    BankAccount acc2("002", "李四", 2000);
    
    cout << "\n当前总账户数: " << BankAccount::getTotalAccounts() << endl;
    
    acc1.deposit(500);
    acc2.withdraw(300);
    
    cout << "\n=== 账户信息 ===" << endl;
    acc1.display();
    cout << endl;
    acc2.display();
    
    return 0;
}
```

#### 示例5：友元函数

```cpp
#include <iostream>
#include <cmath>
using namespace std;

class Complex {
private:
    double real;
    double imag;

public:
    // 构造函数
    Complex(double r = 0, double i = 0) : real(r), imag(i) {}

    // 显示复数
    void display() {
        cout << real;
        if (imag >= 0)
            cout << " + " << imag << "i";
        else
            cout << " - " << -imag << "i";
        cout << endl;
    }

    // 友元函数声明
    friend Complex add(const Complex& c1, const Complex& c2);
    friend Complex multiply(const Complex& c1, const Complex& c2);
    friend ostream& operator<<(ostream& os, const Complex& c);
};

// 友元函数 - 复数相加
Complex add(const Complex& c1, const Complex& c2) {
    return Complex(c1.real + c2.real, c1.imag + c2.imag);
}

// 友元函数 - 复数相乘
Complex multiply(const Complex& c1, const Complex& c2) {
    return Complex(c1.real * c2.real - c1.imag * c2.imag,
                   c1.real * c2.imag + c1.imag * c2.real);
}

// 友元函数 - 重载输出运算符
ostream& operator<<(ostream& os, const Complex& c) {
    os << c.real;
    if (c.imag >= 0)
        os << " + " << c.imag << "i";
    else
        os << " - " << -c.imag << "i";
    return os;
}

int main() {
    Complex c1(3, 4);
    Complex c2(1, -2);
    
    cout << "复数c1: ";
    c1.display();
    
    cout << "复数c2: ";
    c2.display();
    
    Complex c3 = add(c1, c2);
    cout << "\nc1 + c2 = ";
    c3.display();
    
    Complex c4 = multiply(c1, c2);
    cout << "c1 * c2 = ";
    c4.display();
    
    cout << "\n使用重载运算符:" << endl;
    cout << "c1 = " << c1 << endl;
    cout << "c2 = " << c2 << endl;
    cout << "c1 + c2 = " << add(c1, c2) << endl;
    cout << "c1 * c2 = " << multiply(c1, c2) << endl;
    
    return 0;
}
```

#### 示例6：对象数组

```cpp
#include <iostream>
#include <string>
using namespace std;

class Employee {
private:
    string name;
    int id;
    double salary;

public:
    // 构造函数
    Employee(string n, int i, double s) : name(n), id(i), salary(s) {}

    // 显示员工信息
    void display() {
        cout << "员工ID: " << id << ", 姓名: " << name << ", 薪资: " << salary << "元" << endl;
    }

    // 获取薪资
    double getSalary() {
        return salary;
    }

    // 涨薪
    void raiseSalary(double percentage) {
        salary += salary * percentage / 100;
    }
};

int main() {
    // 创建对象数组
    Employee employees[] = {
        Employee("张三", 1001, 5000),
        Employee("李四", 1002, 6000),
        Employee("王五", 1003, 5500),
        Employee("赵六", 1004, 7000)
    };
    
    int size = sizeof(employees) / sizeof(employees[0]);
    
    cout << "=== 员工信息 ===" << endl;
    for (int i = 0; i < size; i++) {
        employees[i].display();
    }
    
    cout << "\n=== 涨薪后信息 (涨幅10%) ===" << endl;
    for (int i = 0; i < size; i++) {
        employees[i].raiseSalary(10);
        employees[i].display();
    }
    
    // 计算平均薪资
    double totalSalary = 0;
    for (int i = 0; i < size; i++) {
        totalSalary += employees[i].getSalary();
    }
    double averageSalary = totalSalary / size;
    
    cout << "\n平均薪资: " << averageSalary << "元" << endl;
    
    return 0;
}
```

#### 示例7：类的组合（一个类包含另一个类的对象）

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 日期类
class Date {
private:
    int year, month, day;

public:
    Date(int y, int m, int d) : year(y), month(m), day(d) {}

    void display() {
        cout << year << "年" << month << "月" << day << "日";
    }
};

// 地址类
class Address {
private:
    string street;
    string city;
    string zipCode;

public:
    Address(string s, string c, string z) : street(s), city(c), zipCode(z) {}

    void display() {
        cout << street << ", " << city << ", " << zipCode;
    }
};

// 人类，包含Date和Address对象
class Person {
private:
    string name;
    Date birthDate;     // 组合：Person包含Date对象
    Address address;    // 组合：Person包含Address对象

public:
    Person(string n, Date dob, Address addr) 
        : name(n), birthDate(dob), address(addr) {}

    void display() {
        cout << "姓名: " << name << endl;
        cout << "出生日期: ";
        birthDate.display();
        cout << endl;
        cout << "地址: ";
        address.display();
        cout << endl;
    }

    void updateAddress(string newStreet, string newCity, string newZip) {
        address = Address(newStreet, newCity, newZip); // 重新赋值
    }
};

int main() {
    // 创建日期和地址对象
    Date birthDate(1990, 5, 15);
    Address address("中关村大街1号", "北京", "100080");
    
    // 创建Person对象
    Person person("张三", birthDate, address);
    
    cout << "=== 个人信息 ===" << endl;
    person.display();
    
    cout << "\n=== 更新地址 ===" << endl;
    person.updateAddress("清华大学", "北京", "100084");
    person.display();
    
    return 0;
}
```

#### 示例8：const成员函数

```cpp
#include <iostream>
#include <string>
using namespace std;

class Book {
private:
    string title;
    string author;
    int pages;
    bool isAvailable;

public:
    Book(string t, string a, int p) 
        : title(t), author(a), pages(p), isAvailable(true) {}

    // const成员函数 - 不能修改对象状态
    string getTitle() const {
        return title;
    }

    string getAuthor() const {
        return author;
    }

    int getPages() const {
        return pages;
    }

    bool getAvailability() const {
        return isAvailable;
    }

    // 非const成员函数 - 可以修改对象状态
    void borrow() {
        if (isAvailable) {
            isAvailable = false;
            cout << "《" << title << "》借出成功!" << endl;
        } else {
            cout << "《" << title << "》已被借出!" << endl;
        }
    }

    void returnBook() {
        if (!isAvailable) {
            isAvailable = true;
            cout << "《" << title << "》归还成功!" << endl;
        } else {
            cout << "《" << title << "》尚未借出!" << endl;
        }
    }

    void display() const { // const成员函数
        cout << "书名: 《" << title << "》" << endl;
        cout << "作者: " << author << endl;
        cout << "页数: " << pages << endl;
        cout << "状态: " << (isAvailable ? "可借" : "已借出") << endl;
    }
};

int main() {
    Book book1("C++程序设计", "张三", 500);
    Book book2("数据结构", "李四", 400);
    
    cout << "=== 图书信息 ===" << endl;
    book1.display();
    cout << endl;
    book2.display();
    
    cout << "\n=== 借书操作 ===" << endl;
    book1.borrow();
    book2.borrow();
    book1.borrow(); // 尝试重复借书
    
    cout << "\n=== 图书状态 ===" << endl;
    book1.display();
    cout << endl;
    book2.display();
    
    cout << "\n=== 还书操作 ===" << endl;
    book1.returnBook();
    book2.returnBook();
    
    return 0;
}
```

### 🏃‍♂️ 实战练习

1. **创建银行账户类**：设计一个BankAccount类，包含账户号、户名、余额等属性，以及存款、取款、查询余额等方法。

2. **创建时间类**：设计一个Time类，包含时、分、秒属性，提供设置时间、显示时间、计算时间差等方法。

3. **创建汽车类**：设计一个Car类，包含品牌、型号、速度等属性，以及加速、减速、停车等方法。

4. **创建图书管理类**：设计一个Book类，包含书名、作者、ISBN、库存数量等信息，实现借书、还书功能。

### 🔮 章节悬念

在下一章中，我们将深入学习构造函数和析构函数，了解对象生命周期管理的奥秘。您将学会如何优雅地初始化对象，如何在对象销毁时进行清理工作，以及如何实现拷贝构造函数和赋值运算符。

**思考题**：当一个对象被创建或销毁时，C++编译器会自动调用哪些函数？这些函数的作用是什么？

---

## 第2章：构造函数和析构函数

### 🎯 学习目标
- 掌握构造函数的作用和类型
- 理解析构函数的重要性
- 学会默认构造函数和带参数构造函数
- 理解拷贝构造函数的概念

### 📖 理论讲解

#### 2.1 构造函数（Constructor）

构造函数是类的特殊成员函数，在创建对象时自动调用，用于初始化对象的数据成员。

**特点：**
- 函数名与类名相同
- 没有返回类型（包括void）
- 在对象创建时自动调用
- 可以重载（多个构造函数）

#### 2.2 析构函数（Destructor）

析构函数在对象销毁时自动调用，用于执行清理工作。

**特点：**
- 函数名以~开头，加上类名
- 没有返回类型
- 没有参数
- 每个类最多只有一个析构函数

#### 2.3 构造函数类型

1. **默认构造函数**：无参数的构造函数
2. **带参数构造函数**：有参数的构造函数
3. **拷贝构造函数**：以同类对象为参数的构造函数

### 💻 代码示例

#### 示例1：默认构造函数

```cpp
#include <iostream>
#include <string>
using namespace std;

class Person {
private:
    string name;
    int age;

public:
    // 默认构造函数
    Person() {
        name = "未知";
        age = 0;
        cout << "默认构造函数被调用" << endl;
    }

    void display() {
        cout << "姓名: " << name << ", 年龄: " << age << endl;
    }
};

int main() {
    // 调用默认构造函数
    Person person1;
    person1.display();
    
    // 另一种调用默认构造函数的方式
    Person person2 = Person();
    person2.display();
    
    return 0;
}
```

#### 示例2：带参数构造函数

```cpp
#include <iostream>
#include <string>
using namespace std;

class Student {
private:
    string name;
    int id;
    double score;

public:
    // 带一个参数的构造函数
    Student(string n) {
        name = n;
        id = 0;
        score = 0.0;
        cout << "带1个参数的构造函数被调用: " << name << endl;
    }

    // 带两个参数的构造函数
    Student(string n, int i) {
        name = n;
        id = i;
        score = 0.0;
        cout << "带2个参数的构造函数被调用: " << name << endl;
    }

    // 带三个参数的构造函数
    Student(string n, int i, double s) {
        name = n;
        id = i;
        score = s;
        cout << "带3个参数的构造函数被调用: " << name << endl;
    }

    void display() {
        cout << "姓名: " << name << ", 学号: " << id << ", 成绩: " << score << endl;
    }
};

int main() {
    // 使用不同的构造函数
    Student s1("张三");                    // 调用带1个参数的构造函数
    Student s2("李四", 1002);             // 调用带2个参数的构造函数
    Student s3("王五", 1003, 95.5);       // 调用带3个参数的构造函数
    
    s1.display();
    s2.display();
    s3.display();
    
    return 0;
}
```

#### 示例3：初始化列表

```cpp
#include <iostream>
#include <string>
using namespace std;

class Circle {
private:
    const double PI;  // 常量成员
    double radius;
    string color;

public:
    // 使用初始化列表初始化常量成员和成员变量
    Circle(double r, string c) : PI(3.14159), radius(r), color(c) {
        cout << "圆被创建: 半径=" << radius << ", 颜色=" << color << endl;
    }

    double getArea() {
        return PI * radius * radius;
    }

    double getPerimeter() {
        return 2 * PI * radius;
    }

    void display() {
        cout << "圆信息 - 半径: " << radius 
             << ", 颜色: " << color 
             << ", 面积: " << getArea() 
             << ", 周长: " << getPerimeter() << endl;
    }
};

int main() {
    Circle circle1(5.0, "红色");
    Circle circle2(3.0, "蓝色");
    
    circle1.display();
    circle2.display();
    
    return 0;
}
```

#### 示例4：拷贝构造函数

```cpp
#include <iostream>
#include <string>
using namespace std;

class Point {
private:
    int x;
    int y;

public:
    // 普通构造函数
    Point(int x, int y) : x(x), y(y) {
        cout << "构造函数被调用: (" << x << ", " << y << ")" << endl;
    }

    // 拷贝构造函数
    Point(const Point& p) : x(p.x), y(p.y) {
        cout << "拷贝构造函数被调用: (" << x << ", " << y << ")" << endl;
    }

    void display() {
        cout << "坐标: (" << x << ", " << y << ")" << endl;
    }

    int getX() const { return x; }
    int getY() const { return y; }
};

int main() {
    cout << "=== 创建第一个点 ===" << endl;
    Point p1(10, 20);
    
    cout << "\n=== 使用拷贝构造函数创建第二个点 ===" << endl;
    Point p2(p1);  // 调用拷贝构造函数
    
    cout << "\n=== 点信息 ===" << endl;
    p1.display();
    p2.display();
    
    cout << "\n=== 函数参数传递（拷贝构造函数） ===" << endl;
    Point p3(30, 40);
    cout << "传递参数前" << endl;
    // 当函数参数是对象时，会调用拷贝构造函数
    // 这里的display函数需要修改才能演示，我们暂时跳过
    p3.display();
    
    return 0;
}
```

#### 示例5：析构函数和内存管理

```cpp
#include <iostream>
#include <string>
using namespace std;

class Student {
private:
    string* name;    // 动态分配的内存
    int* scores;     // 动态分配的数组
    int scoreCount;

public:
    // 构造函数 - 分配动态内存
    Student(string studentName, int count = 3) {
        name = new string(studentName);  // 动态分配字符串
        scores = new int[count];         // 动态分配数组
        scoreCount = count;
        
        // 初始化分数
        for (int i = 0; i < count; i++) {
            scores[i] = 0;
        }
        
        cout << "学生 " << *name << " 被创建" << endl;
    }

    // 析构函数 - 释放动态内存
    ~Student() {
        delete name;      // 释放字符串内存
        delete[] scores;  // 释放数组内存
        cout << "学生 " << *name << " 的资源已被释放" << endl;
    }

    void setScore(int index, int score) {
        if (index >= 0 && index < scoreCount) {
            scores[index] = score;
        }
    }

    double getAverageScore() {
        if (scoreCount == 0) return 0.0;
        
        int sum = 0;
        for (int i = 0; i < scoreCount; i++) {
            sum += scores[i];
        }
        return static_cast<double>(sum) / scoreCount;
    }

    void display() {
        cout << "学生: " << *name << endl;
        cout << "成绩: ";
        for (int i = 0; i < scoreCount; i++) {
            cout << scores[i] << " ";
        }
        cout << endl;
        cout << "平均分: " << getAverageScore() << endl;
    }
};

int main() {
    cout << "=== 创建学生对象 ===" << endl;
    Student student1("张三", 4);
    Student student2("李四", 3);
    
    cout << "\n=== 设置成绩 ===" << endl;
    student1.setScore(0, 85);
    student1.setScore(1, 90);
    student1.setScore(2, 88);
    student1.setScore(3, 92);
    
    student2.setScore(0, 78);
    student2.setScore(1, 82);
    student2.setScore(2, 95);
    
    cout << "\n=== 学生信息 ===" << endl;
    student1.display();
    cout << endl;
    student2.display();
    
    cout << "\n=== 程序结束，对象将被销毁 ===" << endl;
    return 0;
}
```

#### 示例6：委托构造函数（C++11）

```cpp
#include <iostream>
#include <string>
using namespace std;

class Rectangle {
private:
    double width;
    double height;
    string color;

public:
    // 主构造函数 - 完整参数
    Rectangle(double w, double h, string c) 
        : width(w), height(h), color(c) {
        cout << "主构造函数: " << width << "x" << height << ", " << color << endl;
    }

    // 委托构造函数 - 调用主构造函数
    Rectangle(double w, double h) : Rectangle(w, h, "白色") {
        cout << "委托构造函数: " << width << "x" << height << endl;
    }

    // 委托构造函数 - 只传宽度
    Rectangle(double w) : Rectangle(w, w, "白色") {
        cout << "正方形构造函数: " << width << "x" << width << endl;
    }

    // 默认构造函数 - 使用委托
    Rectangle() : Rectangle(1.0, 1.0, "默认") {
        cout << "默认构造函数" << endl;
    }

    double getArea() const {
        return width * height;
    }

    void display() const {
        cout << "矩形: " << width << "x" << height 
             << ", 颜色: " << color 
             << ", 面积: " << getArea() << endl;
    }
};

int main() {
    cout << "=== 创建不同类型的矩形 ===" << endl;
    
    Rectangle rect1;              // 默认构造函数
    Rectangle rect2(5.0, 3.0);    // 带宽高的构造函数
    Rectangle rect3(4.0);         // 正方形构造函数
    Rectangle rect4(6.0, 4.0, "红色"); // 主构造函数
    
    cout << "\n=== 矩形信息 ===" << endl;
    rect1.display();
    rect2.display();
    rect3.display();
    rect4.display();
    
    return 0;
}
```

#### 示例7：explicit构造函数

```cpp
#include <iostream>
#include <string>
using namespace std;

class Container {
private:
    int value;

public:
    // explicit构造函数 - 防止隐式转换
    explicit Container(int v) : value(v) {
        cout << "Container构造函数: " << value << endl;
    }

    // 普通构造函数
    Container(string s) {
        value = s.length();
        cout << "Container(string)构造函数: " << value << endl;
    }

    void display() {
        cout << "容器值: " << value << endl;
    }
};

void processContainer(Container c) {
    cout << "处理容器: ";
    c.display();
}

int main() {
    cout << "=== explicit构造函数示例 ===" << endl;
    
    // 直接初始化 - 允许
    Container c1(42);
    
    // 拷贝初始化 - 对于explicit构造函数不允许
    // Container c2 = 42;  // 这行会编译错误！
    // Container c3 = "hello";  // 这行会编译错误！
    
    // 必须显式调用构造函数
    Container c4 = Container(100);
    Container c5("test");
    
    cout << "\n=== 传递参数 ===" << endl;
    
    // 函数参数传递
    processContainer(Container(200));  // 显式创建对象
    // processContainer(300);  // 这行会编译错误！
    
    c1.display();
    c4.display();
    c5.display();
    
    return 0;
}
```

#### 示例8：移动构造函数（C++11）

```cpp
#include <iostream>
#include <string>
#include <utility> // for std::move
using namespace std;

class BigData {
private:
    int* data;
    size_t size;

public:
    // 普通构造函数
    BigData(size_t s) : size(s) {
        data = new int[size];
        cout << "构造函数分配 " << size << " 个整数" << endl;
        
        // 初始化数据
        for (size_t i = 0; i < size; i++) {
            data[i] = static_cast<int>(i);
        }
    }

    // 拷贝构造函数
    BigData(const BigData& other) : size(other.size) {
        data = new int[size];
        cout << "拷贝构造函数复制 " << size << " 个整数" << endl;
        
        for (size_t i = 0; i < size; i++) {
            data[i] = other.data[i];
        }
    }

    // 移动构造函数 - 接管资源所有权
    BigData(BigData&& other) noexcept : data(other.data), size(other.size) {
        cout << "移动构造函数接管 " << size << " 个整数" << endl;
        
        // 源对象不再拥有资源
        other.data = nullptr;
        other.size = 0;
    }

    // 析构函数
    ~BigData() {
        if (data != nullptr) {
            delete[] data;
            cout << "析构函数释放 " << size << " 个整数" << endl;
        }
    }

    // 移动赋值运算符
    BigData& operator=(BigData&& other) noexcept {
        if (this != &other) {
            // 释放当前资源
            if (data != nullptr) {
                delete[] data;
            }
            
            // 接管新资源
            data = other.data;
            size = other.size;
            
            // 源对象不再拥有资源
            other.data = nullptr;
            other.size = 0;
            
            cout << "移动赋值运算符处理 " << size << " 个整数" << endl;
        }
        return *this;
    }

    void display() const {
        if (data != nullptr && size > 0) {
            cout << "数据: ";
            for (size_t i = 0; i < min(size, static_cast<size_t>(5)); i++) {
                cout << data[i] << " ";
            }
            if (size > 5) cout << "...";
            cout << endl;
        } else {
            cout << "空数据" << endl;
        }
    }
};

int main() {
    cout << "=== 创建大数据对象 ===" << endl;
    BigData data1(1000);
    
    cout << "\n=== 拷贝构造 ===" << endl;
    BigData data2(data1);  // 调用拷贝构造函数
    
    cout << "\n=== 移动构造 ===" << endl;
    BigData data3(std::move(data1));  // 调用移动构造函数
    
    cout << "\n=== 移动赋值 ===" << endl;
    BigData data4(500);
    data4 = std::move(data3);  // 调用移动赋值运算符
    
    cout << "\n=== 显示数据 ===" << endl;
    data2.display();
    data4.display();
    
    // data1和data3现在是空对象
    cout << "\n=== 检查空对象 ===" << endl;
    data1.display();  // 应该显示"空数据"
    data3.display();  // 应该显示"空数据"
    
    return 0;
}
```

### 🏃‍♂️ 实战练习

1. **创建复数类**：设计一个Complex类，包含实部和虚部，实现构造函数、拷贝构造函数和析构函数。

2. **实现字符串类**：创建一个简单的String类，管理字符数组，实现动态内存分配和释放。

3. **图书管理系统**：创建Book和Library类，实现图书的借阅和归还功能，确保正确的内存管理。

4. **数组包装器类**：创建一个Array类，封装整型数组，提供动态数组功能和完整的生命周期管理。

### 🔮 章节悬念

在下一章中，我们将探索继承和多态的精彩世界。您将学会如何创建类的层次结构，如何实现代码的重用，以及如何在运行时确定对象的实际类型。

**思考题**：如果基类有一个虚函数，派生类重写这个函数，当通过基类指针调用时，会执行基类的版本还是派生类的版本？

---

## 第3章：继承和多态

### 🎯 学习目标
- 理解继承的概念和语法
- 掌握访问控制符的作用
- 学会多态的实现方式
- 理解虚函数的工作原理

### 📖 理论讲解

#### 3.1 继承的概念

继承是面向对象编程的重要特性，允许一个类（派生类）继承另一个类（基类）的属性和方法。

**继承的优点：**
- 代码重用
- 减少重复代码
- 建立类的层次结构
- 实现多态

#### 3.2 访问控制

- **public继承**：基类的public成员保持public，protected成员保持protected
- **protected继承**：基类的public和protected成员都变成protected
- **private继承**：基类的public和protected成员都变成private

#### 3.3 多态

多态是指同一个接口可以用于不同的具体实现。在C++中，多态主要通过虚函数实现。

**多态的实现：**
- 基类中声明虚函数
- 派生类重写虚函数
- 通过基类指针或引用调用

### 💻 代码示例

#### 示例1：简单的继承

```cpp
#include <iostream>
#include <string>
using namespace std;

// 基类 - 动物
class Animal {
protected:  // protected访问控制符，派生类可以访问
    string name;
    int age;

public:
    // 构造函数
    Animal(string n, int a) : name(n), age(a) {
        cout << "动物 " << name << " 被创建" << endl;
    }

    // 虚函数
    virtual void makeSound() {
        cout << name << " 发出声音" << endl;
    }

    void displayInfo() {
        cout << "名字: " << name << ", 年龄: " << age << endl;
    }

    // 虚析构函数
    virtual ~Animal() {
        cout << "动物 " << name << " 被销毁" << endl;
    }
};

// 派生类 - 狗
class Dog : public Animal {
private:
    string breed;

public:
    Dog(string n, int a, string b) : Animal(n, a), breed(b) {
        cout << "狗 " << name << " 被创建，品种: " << breed << endl;
    }

    // 重写虚函数
    void makeSound() override {
        cout << name << " 汪汪叫！" << endl;
    }

    void displayBreed() {
        cout << "品种: " << breed << endl;
    }
};

// 派生类 - 猫
class Cat : public Animal {
private:
    string color;

public:
    Cat(string n, int a, string c) : Animal(n, a), color(c) {
        cout << "猫 " << name << " 被创建，颜色: " << color << endl;
    }

    // 重写虚函数
    void makeSound() override {
        cout << name << " 喵喵叫！" << endl;
    }

    void displayColor() {
        cout << "颜色: " << color << endl;
    }
};

int main() {
    cout << "=== 创建动物对象 ===" << endl;
    
    // 创建基类对象
    Animal animal("普通动物", 5);
    animal.makeSound();
    animal.displayInfo();
    
    cout << "\n=== 创建派生类对象 ===" << endl;
    
    // 创建派生类对象
    Dog dog("旺财", 3, "金毛");
    Cat cat("咪咪", 2, "橘色");
    
    cout << "\n=== 派生类对象调用方法 ===" << endl;
    
    dog.makeSound();
    dog.displayInfo();
    dog.displayBreed();
    
    cat.makeSound();
    cat.displayInfo();
    cat.displayColor();
    
    cout << "\n=== 多态演示 ===" << endl;
    
    // 使用基类指针指向派生类对象
    Animal* animals[] = {
        new Dog("大黄", 4, "哈士奇"),
        new Cat("小白", 1, "白色"),
        new Animal("大象", 10)
    };
    
    for (int i = 0; i < 3; i++) {
        animals[i]->makeSound();  // 调用正确的版本
        animals[i]->displayInfo();
        delete animals[i];  // 清理内存
    }
    
    return 0;
}
```

#### 示例2：继承中的构造函数调用顺序

```cpp
#include <iostream>
#include <string>
using namespace std;

class GrandParent {
public:
    GrandParent() {
        cout << "GrandParent构造函数被调用" << endl;
    }
    
    virtual ~GrandParent() {
        cout << "GrandParent析构函数被调用" << endl;
    }
};

class Parent : public GrandParent {
public:
    Parent() {
        cout << "Parent构造函数被调用" << endl;
    }
    
    ~Parent() {
        cout << "Parent析构函数被调用" << endl;
    }
};

class Child : public Parent {
public:
    Child() {
        cout << "Child构造函数被调用" << endl;
    }
    
    ~Child() {
        cout << "Child析构函数被调用" << endl;
    }
};

int main() {
    cout << "=== 创建Child对象 ===" << endl;
    Child child;
    
    cout << "\n=== Child对象被销毁 ===" << endl;
    return 0;
}
```

#### 示例3：访问控制符的影响

```cpp
#include <iostream>
using namespace std;

class Base {
private:
    int privateVar = 1;
    
protected:
    int protectedVar = 2;
    
public:
    int publicVar = 3;
    
    void showBase() {
        cout << "Base - private: " << privateVar 
             << ", protected: " << protectedVar 
             << ", public: " << publicVar << endl;
    }
};

class PublicDerived : public Base {
public:
    void showPublicDerived() {
        // 可以访问protected和public成员
        // cout << "Private: " << privateVar; // 错误！不能访问
        cout << "Protected: " << protectedVar << endl;
        cout << "Public: " << publicVar << endl;
    }
};

class ProtectedDerived : protected Base {
public:
    void showProtectedDerived() {
        // protected继承后，所有继承的成员都是protected
        // cout << "Private: " << privateVar; // 错误！不能访问
        cout << "Protected: " << protectedVar << endl;
        cout << "Public: " << publicVar << endl; // 现在是protected
    }
};

class PrivateDerived : private Base {
public:
    void showPrivateDerived() {
        // private继承后，所有继承的成员都是private
        // cout << "Private: " << privateVar; // 错误！不能访问
        cout << "Protected: " << protectedVar << endl;
        cout << "Public: " << publicVar << endl; // 现在是private
    }
};

int main() {
    cout << "=== Public继承 ===" << endl;
    PublicDerived pub;
    cout << "Public: " << pub.publicVar << endl; // 可以访问
    pub.showPublicDerived();
    
    cout << "\n=== Protected继承 ===" << endl;
    ProtectedDerived prot;
    // cout << "Public: " << prot.publicVar << endl; // 错误！现在受保护
    prot.showProtectedDerived();
    
    cout << "\n=== Private继承 ===" << endl;
    PrivateDerived priv;
    // cout << "Public: " << priv.publicVar << endl; // 错误！现在私有
    priv.showPrivateDerived();
    
    return 0;
}
```

#### 示例4：虚函数的详细使用

```cpp
#include <iostream>
#include <string>
using namespace std;

class Shape {
protected:
    string name;

public:
    Shape(string n) : name(n) {}
    
    virtual double getArea() const = 0;  // 纯虚函数
    virtual double getPerimeter() const = 0;  // 纯虚函数
    
    virtual void display() const {
        cout << "图形: " << name << endl;
    }
    
    virtual ~Shape() {
        cout << "Shape析构函数" << endl;
    }
};

class Rectangle : public Shape {
private:
    double width, height;

public:
    Rectangle(double w, double h) : Shape("矩形"), width(w), height(h) {}
    
    double getArea() const override {
        return width * height;
    }
    
    double getPerimeter() const override {
        return 2 * (width + height);
    }
    
    void display() const override {
        cout << "矩形 - 宽: " << width << ", 高: " << height << endl;
        cout << "面积: " << getArea() << ", 周长: " << getPerimeter() << endl;
    }
    
    ~Rectangle() override {
        cout << "Rectangle析构函数" << endl;
    }
};

class Circle : public Shape {
private:
    double radius;
    const double PI = 3.14159;

public:
    Circle(double r) : Shape("圆形"), radius(r) {}
    
    double getArea() const override {
        return PI * radius * radius;
    }
    
    double getPerimeter() const override {
        return 2 * PI * radius;
    }
    
    void display() const override {
        cout << "圆形 - 半径: " << radius << endl;
        cout << "面积: " << getArea() << ", 周长: " << getPerimeter() << endl;
    }
    
    ~Circle() override {
        cout << "Circle析构函数" << endl;
    }
};

class Triangle : public Shape {
private:
    double side1, side2, side3;

public:
    Triangle(double s1, double s2, double s3) 
        : Shape("三角形"), side1(s1), side2(s2), side3(s3) {}
    
    double getArea() const override {
        // 使用海伦公式
        double s = (side1 + side2 + side3) / 2;
        return sqrt(s * (s - side1) * (s - side2) * (s - side3));
    }
    
    double getPerimeter() const override {
        return side1 + side2 + side3;
    }
    
    void display() const override {
        cout << "三角形 - 边长: " << side1 << ", " << side2 << ", " << side3 << endl;
        cout << "面积: " << getArea() << ", 周长: " << getPerimeter() << endl;
    }
    
    ~Triangle() override {
        cout << "Triangle析构函数" << endl;
    }
};

int main() {
    cout << "=== 创建图形对象 ===" << endl;
    
    // 创建不同类型的图形
    Rectangle rect(5.0, 3.0);
    Circle circle(4.0);
    Triangle triangle(3.0, 4.0, 5.0);
    
    cout << "\n=== 显示图形信息 ===" << endl;
    rect.display();
    circle.display();
    triangle.display();
    
    cout << "\n=== 多态演示 ===" << endl;
    
    // 使用基类指针数组实现多态
    Shape* shapes[] = {
        new Rectangle(6.0, 4.0),
        new Circle(5.0),
        new Triangle(3.0, 4.0, 5.0)
    };
    
    for (int i = 0; i < 3; i++) {
        shapes[i]->display();
        delete shapes[i];  // 虚析构函数确保正确调用
    }
    
    cout << "\n=== 计算总面积 ===" << endl;
    double totalArea = 0;
    for (int i = 0; i < 3; i++) {
        totalArea += shapes[i]->getArea();
    }
    cout << "所有图形的总面积: " << totalArea << endl;
    
    return 0;
}
```

#### 示例5：虚函数表（Vtable）的概念演示

```cpp
#include <iostream>
#include <string>
using namespace std;

class Base {
public:
    virtual void func1() {
        cout << "Base::func1()" << endl;
    }
    
    virtual void func2() {
        cout << "Base::func2()" << endl;
    }
    
    virtual void func3() {
        cout << "Base::func3()" << endl;
    }
    
    virtual ~Base() {}
};

class Derived1 : public Base {
public:
    void func1() override {  // 重写func1
        cout << "Derived1::func1()" << endl;
    }
    
    virtual void func4() {  // 新增func4
        cout << "Derived1::func4()" << endl;
    }
    
    ~Derived1() override {}
};

class Derived2 : public Base {
public:
    void func2() override {  // 重写func2
        cout << "Derived2::func2()" << endl;
    }
    
    virtual void func5() {  // 新增func5
        cout << "Derived2::func5()" << endl;
    }
    
    ~Derived2() override {}
};

int main() {
    cout << "=== 虚函数表演示 ===" << endl;
    
    Base base;
    Derived1 derived1;
    Derived2 derived2;
    
    cout << "\n=== 基类对象 ===" << endl;
    base.func1();
    base.func2();
    base.func3();
    
    cout << "\n=== 派生类1对象 ===" << endl;
    derived1.func1();  // 重写的版本
    derived1.func2();  // 基类的版本
    derived1.func3();  // 基类的版本
    derived1.func4();  // 自己的版本
    
    cout << "\n=== 派生类2对象 ===" << endl;
    derived2.func1();  // 基类的版本
    derived2.func2();  // 重写的版本
    derived2.func3();  // 基类的版本
    derived2.func5();  // 自己的版本
    
    cout << "\n=== 多态调用 ===" << endl;
    
    Base* ptr;
    
    ptr = &base;
    cout << "指针指向Base对象:" << endl;
    ptr->func1();  // Base::func1()
    ptr->func2();  // Base::func2()
    
    ptr = &derived1;
    cout << "指针指向Derived1对象:" << endl;
    ptr->func1();  // Derived1::func1() - 多态！
    ptr->func2();  // Base::func2()
    
    ptr = &derived2;
    cout << "指针指向Derived2对象:" << endl;
    ptr->func1();  // Base::func1()
    ptr->func2();  // Derived2::func2() - 多态！
    
    return 0;
}
```

#### 示例6：抽象类和多态容器

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 抽象类 - 员工
class Employee {
protected:
    string name;
    int employeeId;
    double salary;

public:
    Employee(string n, int id, double s) 
        : name(n), employeeId(id), salary(s) {}
    
    // 纯虚函数
    virtual void work() = 0;
    virtual void takeBreak() = 0;
    virtual string getRole() const = 0;
    
    virtual void displayInfo() const {
        cout << "姓名: " << name << ", ID: " << employeeId 
             << ", 薪资: " << salary << endl;
    }
    
    virtual ~Employee() {}
};

// 具体类 - 程序员
class Programmer : public Employee {
private:
    string programmingLanguage;
    int yearsExperience;

public:
    Programmer(string n, int id, double s, string lang, int exp) 
        : Employee(n, id, s), programmingLanguage(lang), yearsExperience(exp) {}
    
    void work() override {
        cout << name << " 正在用 " << programmingLanguage << " 编程，经验 " 
             << yearsExperience << " 年" << endl;
    }
    
    void takeBreak() override {
        cout << name << " 在喝咖啡休息" << endl;
    }
    
    string getRole() const override {
        return "程序员";
    }
    
    void displayInfo() const override {
        Employee::displayInfo();
        cout << "角色: " << getRole() << endl;
        cout << "编程语言: " << programmingLanguage 
             << ", 经验: " << yearsExperience << " 年" << endl;
    }
};

// 具体类 - 设计师
class Designer : public Employee {
private:
    string designTool;
    bool canCode;

public:
    Designer(string n, int id, double s, string tool, bool canCodeFlag) 
        : Employee(n, id, s), designTool(tool), canCode(canCodeFlag) {}
    
    void work() override {
        cout << name << " 正在用 " << designTool << " 做设计";
        if (canCode) {
            cout << "，也会写一些代码" << endl;
        } else {
            cout << "，专注于视觉设计" << endl;
        }
    }
    
    void takeBreak() override {
        cout << name << " 在浏览设计灵感网站" << endl;
    }
    
    string getRole() const override {
        return "设计师";
    }
    
    void displayInfo() const override {
        Employee::displayInfo();
        cout << "角色: " << getRole() << endl;
        cout << "设计工具: " << designTool 
             << ", 会编程: " << (canCode ? "是" : "否") << endl;
    }
};

// 具体类 - 产品经理
class ProductManager : public Employee {
private:
    string currentProject;
    int teamSize;

public:
    ProductManager(string n, int id, double s, string project, int team) 
        : Employee(n, id, s), currentProject(project), teamSize(team) {}
    
    void work() override {
        cout << name << " 正在管理项目 '" << currentProject 
             << "'，团队有 " << teamSize << " 人" << endl;
    }
    
    void takeBreak() override {
        cout << name << " 在参加产品规划会议" << endl;
    }
    
    string getRole() const override {
        return "产品经理";
    }
    
    void displayInfo() const override {
        Employee::displayInfo();
        cout << "角色: " << getRole() << endl;
        cout << "当前项目: " << currentProject 
             << ", 团队规模: " << teamSize << " 人" << endl;
    }
};

int main() {
    cout << "=== 创建员工 ===" << endl;
    
    // 创建不同类型的员工
    vector<Employee*> employees;
    employees.push_back(new Programmer("张三", 1001, 15000, "C++", 3));
    employees.push_back(new Designer("李四", 1002, 12000, "Photoshop", true));
    employees.push_back(new Programmer("王五", 1003, 18000, "Java", 5));
    employees.push_back(new ProductManager("赵六", 1004, 20000, "AI助手", 8));
    employees.push_back(new Designer("钱七", 1005, 13000, "Figma", false));
    
    cout << "\n=== 工作时间 - 所有员工工作 ===" << endl;
    for (auto employee : employees) {
        employee->work();
    }
    
    cout << "\n=== 休息时间 - 所有员工休息 ===" << endl;
    for (auto employee : employees) {
        employee->takeBreak();
    }
    
    cout << "\n=== 员工详细信息 ===" << endl;
    for (auto employee : employees) {
        employee->displayInfo();
        cout << endl;
    }
    
    cout << "\n=== 计算总薪资 ===" << endl;
    double totalSalary = 0;
    for (auto employee : employees) {
        // 可以访问受保护的salary成员
        totalSalary += employee->salary;  // 注意：这里需要是public或者friend
    }
    cout << "公司总薪资支出: " << totalSalary << "元" << endl;
    
    // 清理内存
    for (auto employee : employees) {
        delete employee;
    }
    
    return 0;
}
```

#### 示例7：虚析构函数的重要性

```cpp
#include <iostream>
using namespace std;

class BaseWithoutVirtual {
public:
    void show() {
        cout << "BaseWithoutVirtual::show()" << endl;
    }
    
    ~BaseWithoutVirtual() {
        cout << "BaseWithoutVirtual析构函数被调用" << endl;
    }
};

class DerivedWithoutVirtual : public BaseWithoutVirtual {
public:
    void show() {
        cout << "DerivedWithoutVirtual::show()" << endl;
    }
    
    ~DerivedWithoutVirtual() {
        cout << "DerivedWithoutVirtual析构函数被调用" << endl;
    }
};

class BaseWithVirtual {
public:
    virtual void show() {
        cout << "BaseWithVirtual::show()" << endl;
    }
    
    virtual ~BaseWithVirtual() {
        cout << "BaseWithVirtual析构函数被调用" << endl;
    }
};

class DerivedWithVirtual : public BaseWithVirtual {
public:
    void show() override {
        cout << "DerivedWithVirtual::show()" << endl;
    }
    
    ~DerivedWithVirtual() override {
        cout << "DerivedWithVirtual析构函数被调用" << endl;
    }
};

int main() {
    cout << "=== 没有虚析构函数的情况（内存泄漏）===" << endl;
    
    BaseWithoutVirtual* ptr1 = new DerivedWithoutVirtual();
    ptr1->show();
    delete ptr1;  // 只会调用BaseWithoutVirtual的析构函数！
    
    cout << "\n=== 有虚析构函数的情况（正确清理）===" << endl;
    
    BaseWithVirtual* ptr2 = new DerivedWithVirtual();
    ptr2->show();
    delete ptr2;  // 会正确调用DerivedWithVirtual的析构函数
    
    return 0;
}
```

### 🏃‍♂️ 实战练习

1. **交通工具层次结构**：创建Vehicle基类，派生出Car、Bicycle、Airplane等类，实现多态行为。

2. **几何图形系统**：创建Shape基类，派生出Rectangle、Circle、Triangle等类，实现面积和周长计算。

3. **银行业务系统**：创建Account基类，派生出CheckingAccount、SavingsAccount等类，实现不同的业务逻辑。

4. **动物乐园**：创建Animal基类，派生出Mammal、Bird、Reptile等类，演示继承和多态的应用。

### 🔮 章节悬念

在下一章中，我们将深入探讨虚函数和抽象类的更多细节，学习如何设计接口类，以及运算符重载的技巧。您将学会如何创建更灵活、更强大的面向对象系统。

**思考题**：如果一个类包含纯虚函数，这个类能实例化吗？这种类有什么特殊的用途？

---

## 第4章：虚函数和抽象类

### 🎯 学习目标
- 深入理解虚函数的工作机制
- 掌握抽象类的设计原则
- 学会纯虚函数的使用
- 理解接口与实现分离的概念

### 📖 理论讲解

#### 4.1 虚函数机制

虚函数通过虚函数表（VTable）实现多态。当调用虚函数时，程序会根据对象的实际类型来选择正确的函数版本。

#### 4.2 纯虚函数

纯虚函数是没有实现的虚函数，用 `= 0` 语法声明。包含纯虚函数的类是抽象类，不能实例化。

#### 4.3 接口设计

抽象类可以用作接口，定义子类必须实现的行为，实现接口与实现的分离。

### 💻 代码示例

#### 示例1：抽象类定义

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 抽象类 - 图形接口
class Shape {
public:
    // 纯虚函数
    virtual double getArea() const = 0;
    virtual double getPerimeter() const = 0;
    virtual string getName() const = 0;
    
    // 普通虚函数 - 有默认实现
    virtual void scale(double factor) {
        cout << getName() << " 按比例 " << factor << " 缩放" << endl;
    }
    
    // 虚析构函数
    virtual ~Shape() {
        cout << "Shape析构函数" << endl;
    }
};

// 具体类 - 圆形
class Circle : public Shape {
private:
    double radius;
    const double PI = 3.14159;
    string name;

public:
    Circle(double r, string n = "圆形") : radius(r), name(n) {}
    
    double getArea() const override {
        return PI * radius * radius;
    }
    
    double getPerimeter() const override {
        return 2 * PI * radius;
    }
    
    string getName() const override {
        return name;
    }
    
    void scale(double factor) override {
        radius *= factor;
        cout << name << " 缩放后半径: " << radius << endl;
    }
    
    void setRadius(double r) {
        radius = r;
    }
    
    double getRadius() const {
        return radius;
    }
    
    ~Circle() override {
        cout << "Circle析构函数" << endl;
    }
};

// 具体类 - 矩形
class Rectangle : public Shape {
private:
    double width, height;
    string name;

public:
    Rectangle(double w, double h, string n = "矩形") 
        : width(w), height(h), name(n) {}
    
    double getArea() const override {
        return width * height;
    }
    
    double getPerimeter() const override {
        return 2 * (width + height);
    }
    
    string getName() const override {
        return name;
    }
    
    void scale(double factor) override {
        width *= factor;
        height *= factor;
        cout << name << " 缩放后尺寸: " << width << " x " << height << endl;
    }
    
    void setDimensions(double w, double h) {
        width = w;
        height = h;
    }
    
    ~Rectangle() override {
        cout << "Rectangle析构函数" << endl;
    }
};

int main() {
    cout << "=== 创建图形对象 ===" << endl;
    
    // Circle和Rectangle都不能直接实例化Shape
    // Shape shape;  // 错误！抽象类不能实例化
    
    Circle circle(5.0);
    Rectangle rectangle(4.0, 6.0);
    
    cout << "\n=== 显示图形信息 ===" << endl;
    circle.scale(2.0);
    rectangle.scale(1.5);
    
    cout << "\n=== 多态演示 ===" << endl;
    
    // 使用抽象类指针
    Shape* shapes[] = {
        new Circle(3.0, "小圆"),
        new Rectangle(2.0, 3.0, "长方形"),
        new Circle(4.0, "大圆")
    };
    
    for (int i = 0; i < 3; i++) {
        cout << shapes[i]->getName() << " - 面积: " 
             << shapes[i]->getArea() << ", 周长: " 
             << shapes[i]->getPerimeter() << endl;
    }
    
    cout << "\n=== 批量缩放 ===" << endl;
    for (int i = 0; i < 3; i++) {
        shapes[i]->scale(1.1);
    }
    
    // 清理内存
    for (int i = 0; i < 3; i++) {
        delete shapes[i];
    }
    
    return 0;
}
```

#### 示例2：多层继承和虚函数

```cpp
#include <iostream>
#include <string>
using namespace std;

// 基类
class Animal {
protected:
    string name;

public:
    Animal(string n) : name(n) {}
    
    virtual void makeSound() {
        cout << name << " 发出声音" << endl;
    }
    
    virtual void move() {
        cout << name << " 在移动" << endl;
    }
    
    virtual string getType() {
        return "动物";
    }
    
    virtual ~Animal() {}
};

// 中间基类
class Mammal : public Animal {
protected:
    bool hasFur;

public:
    Mammal(string n, bool fur) : Animal(n), hasFur(fur) {}
    
    void makeSound() override {
        cout << name << " (哺乳动物) 发出叫声" << endl;
    }
    
    virtual void giveBirth() {
        cout << name << " 产下幼崽" << endl;
    }
    
    string getType() override {
        return "哺乳动物";
    }
    
    ~Mammal() override {}
};

// 派生类
class Dog : public Mammal {
private:
    string breed;

public:
    Dog(string n, bool fur, string b) 
        : Mammal(n, fur), breed(b) {}
    
    void makeSound() override {
        cout << name << " (狗-" << breed << ") 汪汪叫！" << endl;
    }
    
    void move() override {
        cout << name << " 摇着尾巴跑" << endl;
    }
    
    void giveBirth() override {
        cout << name << " 产下小狗崽" << endl;
    }
    
    void wagTail() {
        cout << name << " 开心地摇尾巴" << endl;
    }
    
    string getType() override {
        return "狗";
    }
    
    ~Dog() override {}
};

// 另一个派生类
class Cat : public Mammal {
private:
    bool isIndoor;

public:
    Cat(string n, bool fur, bool indoor) 
        : Mammal(n, fur), isIndoor(indoor) {}
    
    void makeSound() override {
        cout << name << " (猫) 喵喵叫！" << endl;
    }
    
    void move() override {
        cout << name << " 优雅地踱步" << endl;
    }
    
    void giveBirth() override {
        cout << name << " 产下小猫崽" << endl;
    }
    
    void purr() {
        cout << name << " 发出呼噜声" << endl;
    }
    
    string getType() override {
        return "猫";
    }
    
    ~Cat() override {}
};

int main() {
    cout << "=== 多层继承和多态演示 ===" << endl;
    
    // 创建不同层次的对象
    Animal* animals[] = {
        new Animal("普通动物"),
        new Mammal("哺乳动物", true),
        new Dog("旺财", true, "金毛"),
        new Cat("咪咪", true, true)
    };
    
    cout << "\n=== 发出声音 ===" << endl;
    for (int i = 0; i < 4; i++) {
        animals[i]->makeSound();
    }
    
    cout << "\n=== 移动方式 ===" << endl;
    for (int i = 0; i < 4; i++) {
        animals[i]->move();
    }
    
    cout << "\n=== 动物类型 ===" << endl;
    for (int i = 0; i < 4; i++) {
        cout << animals[i]->getType() << endl;
    }
    
    cout << "\n=== 特殊行为演示 ===" << endl;
    
    // 向下转型访问派生类特有方法
    Dog* dog = dynamic_cast<Dog*>(animals[2]);  // 安全转型
    if (dog != nullptr) {
        dog->wagTail();
    }
    
    Cat* cat = dynamic_cast<Cat*>(animals[3]);  // 安全转型
    if (cat != nullptr) {
        cat->purr();
    }
    
    cout << "\n=== 清理内存 ===" << endl;
    for (int i = 0; i < 4; i++) {
        delete animals[i];
    }
    
    return 0;
}
```

#### 示例3：接口模式设计

```cpp
#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 支付接口
class IPayment {
public:
    virtual bool processPayment(double amount) = 0;
    virtual string getPaymentMethod() const = 0;
    virtual ~IPayment() {}
};

// 运输接口
class IShipping {
public:
    virtual bool shipItem(string itemName, string address) = 0;
    virtual double getShippingCost() const = 0;
    virtual ~IShipping() {}
};

// 通知接口
class INotification {
public:
    virtual void sendNotification(string message) = 0;
    virtual string getNotificationType() const = 0;
    virtual ~INotification() {}
};

// 具体实现 - 信用卡支付
class CreditCardPayment : public IPayment {
private:
    string cardNumber;
    string cardHolder;

public:
    CreditCardPayment(string number, string holder) 
        : cardNumber(number), cardHolder(holder) {}
    
    bool processPayment(double amount) override {
        if (amount > 0) {
            cout << "信用卡支付成功: " << amount << "元" << endl;
            cout << "卡号: " << cardNumber.substr(0, 4) << "****" << endl;
            return true;
        }
        return false;
    }
    
    string getPaymentMethod() const override {
        return "信用卡";
    }
    
    ~CreditCardPayment() override {}
};

// 具体实现 - 支付宝支付
class AlipayPayment : public IPayment {
private:
    string account;

public:
    AlipayPayment(string acc) : account(acc) {}
    
    bool processPayment(double amount) override {
        if (amount > 0) {
            cout << "支付宝支付成功: " << amount << "元" << endl;
            cout << "账户: " << account << endl;
            return true;
        }
        return false;
    }
    
    string getPaymentMethod() const override {
        return "支付宝";
    }
    
    ~AlipayPayment() override {}
};

// 具体实现 - 快递运输
class ExpressShipping : public IShipping {
private:
    string company;

public:
    ExpressShipping(string comp) : company(comp) {}
    
    bool shipItem(string itemName, string address) override {
        cout << company << " 快递已发出" << endl;
        cout << "商品: " << itemName << endl;
        cout << "地址: " << address << endl;
        return true;
    }
    
    double getShippingCost() const override {
        return 15.0;
    }
    
    ~ExpressShipping() override {}
};

// 具体实现 - 平邮运输
class RegularShipping : public IShipping {
private:
    int days;

public:
    RegularShipping(int d) : days(d) {}
    
    bool shipItem(string itemName, string address) override {
        cout << "平邮已发出，预计" << days << "天到达" << endl;
        cout << "商品: " << itemName << endl;
        cout << "地址: " << address << endl;
        return true;
    }
    
    double getShippingCost() const override {
        return 8.0;
    }
    
    ~RegularShipping() override {}
};

// 具体实现 - 邮件通知
class EmailNotification : public INotification {
private:
    string email;

public:
    EmailNotification(string e) : email(e) {}
    
    void sendNotification(string message) override {
        cout << "邮件已发送到 " << email << endl;
        cout << "内容: " << message << endl;
    }
    
    string getNotificationType() const override {
        return "邮件";
    }
    
    ~EmailNotification() override {}
};

// 具体实现 - 短信通知
class SMSNotification : public INotification {
private:
    string phone;

public:
    SMSNotification(string p) : phone(p) {}
    
    void sendNotification(string message) override {
        cout << "短信已发送到 " << phone << endl;
        cout << "内容: " << message << endl;
    }
    
    string getNotificationType() const override {
        return "短信";
    }
    
    ~SMSNotification() override {}
};

// 订单类 - 组合多个接口
class Order {
private:
    string orderId;
    double totalAmount;
    string shippingAddress;
    
    // 组合接口对象
    IPayment* payment;
    IShipping* shipping;
    INotification* notification;

public:
    Order(string id, double amount, string address) 
        : orderId(id), totalAmount(amount), shippingAddress(address),
          payment(nullptr), shipping(nullptr), notification(nullptr) {}
    
    void setPayment(IPayment* p) {
        payment = p;
    }
    
    void setShipping(IShipping* s) {
        shipping = s;
    }
    
    void setNotification(INotification* n) {
        notification = n;
    }
    
    bool processOrder() {
        if (!payment || !shipping || !notification) {
            cout << "订单配置不完整!" << endl;
            return false;
        }
        
        cout << "\n=== 处理订单 " << orderId << " ===" << endl;
        
        // 1. 处理支付
        if (!payment->processPayment(totalAmount)) {
            cout << "支付失败!" << endl;
            return false;
        }
        
        // 2. 运输商品
        string itemName = "商品-" + orderId;
        if (!shipping->shipItem(itemName, shippingAddress)) {
            cout << "运输失败!" << endl;
            return false;
        }
        
        // 3. 发送通知
        string message = "订单 " + orderId + " 已处理，总金额: " + 
                        to_string(totalAmount) + "元";
        notification->sendNotification(message);
        
        cout << "订单处理成功!" << endl;
        return true;
    }
    
    double getTotalCost() const {
        double shippingCost = shipping ? shipping->getShippingCost() : 0;
        return totalAmount + shippingCost;
    }
    
    ~Order() {
        cout << "订单 " << orderId << " 已完成" << endl;
    }
};

int main() {
    cout << "=== 电商系统接口模式演示 ===" << endl;
    
    // 创建订单
    Order order("ORD001", 299.99, "北京市朝阳区");
    
    // 配置支付方式
    IPayment* payment = new CreditCardPayment("1234-5678-9012-3456", "张三");
    order.setPayment(payment);
    
    // 配置运输方式
    IShipping* shipping = new ExpressShipping("顺丰");
    order.setShipping(shipping);
    
    // 配置通知方式
    INotification* notification = new EmailNotification("zhangsan@email.com");
    order.setNotification(notification);
    
    // 处理订单
    bool success = order.processOrder();
    
    cout << "\n=== 订单总费用 ===" << endl;
    cout << "总费用: " << order.getTotalCost() << "元" << endl;
    
    // 清理资源
    delete payment;
    delete shipping;
    delete notification;
    
    return 0;
}
```

#### 示例4：虚函数表调试

```cpp
#include <iostream>
#include <string>
using namespace std;

class Base {
public:
    virtual void func1() {
        cout << "Base::func1()" << endl;
    }
    
    virtual void func2() {
        cout << "Base::func2()" << endl;
    }
    
    virtual void func3() {
        cout << "Base::func3()" << endl;
    }
    
    virtual ~Base() {}
};

class Derived : public Base {
public:
    void func1() override {  // 重写func1
        cout << "Derived::func1()" << endl;
    }
    
    virtual void func4() {  // 新增func4
        cout << "Derived::func4()" << endl;
    }
    
    ~Derived() override {}
};

// 类型转换和动态类型识别
void demonstrateTypeIdentification() {
    Base base;
    Derived derived;
    
    Base* ptrBase = &base;
    Base* ptrDerived = &derived;
    
    cout << "=== 类型识别 ===" << endl;
    
    cout << "base的类型: " << typeid(base).name() << endl;
    cout << "derived的类型: " << typeid(