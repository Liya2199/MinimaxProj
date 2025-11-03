# 第2章：Python基础语法详解

> "优雅、简洁、可读——这就是Python的魅力所在。" —— Guido van Rossum

**本章导读**

欢迎来到Python编程的核心章节！在这一章中，我们将深入探索Python的基础语法，这些知识是你未来编程生涯的基石。你将学会：

- 🏷️ **变量与赋值**：理解Python中变量的本质，掌握各种赋值技巧
- 📊 **数据类型**：深入了解数值、字符串、布尔值等基本类型
- ⚙️ **运算符**：熟练使用各种运算符进行计算和比较
- 💬 **输入输出**：学会与用户交互，控制程序的输入和输出

本章的特色：
- ✅ **每个知识点配备5-10个代码示例**，从简单到复杂
- ⚠️ **13个常见陷阱详解**，帮你避开新手易犯的错误
- 🆚 **好代码 vs 坏代码对比**，培养良好的编程习惯
- 🎯 **20个渐进式练习题**，巩固所学知识

**学习建议**
- 💻 准备好编辑器，边学边练
- 🧪 勇于实验，不怕出错
- 📝 记录重点和疑问
- ⏱️ 预计学习时间：8-10小时

让我们开始这段精彩的学习之旅吧！

---

## 2.1 变量与赋值

### 2.1.1 什么是变量？

在Python中，变量不是存储数据的"盒子"，而是指向数据的**标签**或**引用**。这是理解Python的关键！

**生活类比：行李箱与标签**

想象一下机场的行李转盘：
- 行李箱 = 数据对象
- 行李标签 = 变量名
- 一个行李箱可以有多个标签
- 标签可以从一个行李箱移到另一个行李箱

```python
# 示例1：变量是引用
a = [1, 2, 3]  # a是指向列表[1, 2, 3]的标签
b = a          # b也指向同一个列表
print(id(a))   # 查看内存地址
print(id(b))   # 相同的地址！
print(a is b)  # True - 它们是同一个对象

# 修改列表会影响所有引用
b.append(4)
print(a)  # [1, 2, 3, 4] - a也改变了！
print(b)  # [1, 2, 3, 4]
```

**示例2：不可变对象的行为**

```python
# 整数是不可变的
x = 10
y = x
print(x is y)  # True - 指向同一个对象

# 重新赋值会创建新对象
x = 20
print(x is y)  # False - x现在指向新对象
print(y)       # 10 - y不受影响
```

**示例3：可变对象 vs 不可变对象**

```python
# 可变对象：列表、字典、集合
list1 = [1, 2, 3]
list2 = list1
list2.append(4)
print(list1)  # [1, 2, 3, 4] - 被修改了

# 不可变对象：整数、字符串、元组
str1 = "hello"
str2 = str1
str2 = str2 + " world"  # 创建新字符串
print(str1)  # "hello" - 原字符串不变
print(str2)  # "hello world"
```

**示例4：查看对象身份**

```python
# 使用id()函数查看对象的内存地址
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(f"a的地址: {id(a)}")
print(f"b的地址: {id(b)}")  # 与a相同
print(f"c的地址: {id(c)}")  # 不同的地址

print(a is b)  # True - 同一对象
print(a is c)  # False - 不同对象
print(a == c)  # True - 值相同
```

**示例5：变量类型是动态的**

```python
# Python是动态类型语言
x = 42              # x是整数
print(type(x))      # <class 'int'>

x = "现在是字符串"   # x现在是字符串
print(type(x))      # <class 'str'>

x = [1, 2, 3]       # x现在是列表
print(type(x))      # <class 'list'>

# 虽然Python允许这样做，但在实际编程中
# 应保持变量类型的一致性，避免混淆
```

**💡 核心要点**
- ✅ 变量是对象的引用，不是对象本身
- ✅ 多个变量可以引用同一个对象
- ✅ Python使用引用计数进行垃圾回收
- ✅ 可变对象（列表、字典）的赋值需要特别小心

---

### 2.1.2 变量的创建与赋值

Python中的赋值操作非常灵活，提供了多种赋值方式。

**基本赋值语法**

```python
# 示例1：基本赋值
name = "Alice"          # 字符串
age = 25                # 整数
height = 1.68           # 浮点数
is_student = True       # 布尔值
hobbies = ["读书", "旅游"]  # 列表

# 赋值时不需要声明类型
# Python会自动推断类型
```

**示例2：链式赋值（并行赋值）**

```python
# 多个变量赋相同值
x = y = z = 0
print(x, y, z)  # 0 0 0

# 初始化多个标志位
is_active = is_verified = is_admin = False

# ⚠️ 注意：可变对象的链式赋值陷阱
list1 = list2 = list3 = []  # 所有变量指向同一个列表！
list1.append(1)
print(list2)  # [1] - 所有列表都被修改了！

# ✅ 正确做法：分别创建
list1 = []
list2 = []
list3 = []
```

**示例3：多重赋值（解包赋值）**

```python
# 同时为多个变量赋值
name, age, city = "Bob", 30, "Beijing"
print(name, age, city)  # Bob 30 Beijing

# 交换两个变量的值（Python特有的优雅方式）
a = 5
b = 10
print(f"交换前: a={a}, b={b}")
a, b = b, a  # 一行代码完成交换！
print(f"交换后: a={a}, b={b}")

# 从元组解包
person = ("Alice", 25, "Engineer")
name, age, job = person
print(f"{name}是{job}，{age}岁")

# 从列表解包
coordinates = [10, 20, 30]
x, y, z = coordinates
print(f"坐标: ({x}, {y}, {z})")
```

**示例4：使用星号解包**

```python
# * 收集多余的值
first, *middle, last = [1, 2, 3, 4, 5]
print(f"第一个: {first}")   # 1
print(f"中间的: {middle}")  # [2, 3, 4]
print(f"最后一个: {last}")  # 5

# 只要头尾元素
first, *_, last = range(10)
print(f"第一个: {first}, 最后一个: {last}")  # 0, 9

# 忽略不需要的值（使用下划线）
name, _, _, city = ("Alice", 25, "Engineer", "Beijing")
print(f"{name}住在{city}")  # Alice住在Beijing

# 字典解包
user = {"name": "Bob", "age": 30, "city": "Shanghai"}
# 只能在函数调用时解包字典
def greet(name, age, city):
    print(f"{name}, {age}岁, 来自{city}")

greet(**user)  # Bob, 30岁, 来自Shanghai
```

**示例5：海象运算符 := (Python 3.8+)**

```python
# 传统方式：需要两行代码
data = input("请输入数据: ")
if data != "quit":
    print(f"你输入了: {data}")

# 使用海象运算符：在表达式中赋值
if (data := input("请输入数据: ")) != "quit":
    print(f"你输入了: {data}")

# 实际应用：while循环简化
# 传统方式
line = input("输入文本（quit退出）: ")
while line != "quit":
    print(f"你说: {line}")
    line = input("输入文本（quit退出）: ")

# 使用海象运算符
while (line := input("输入文本（quit退出）: ")) != "quit":
    print(f"你说: {line}")

# 列表推导式中使用
# 计算并过滤
numbers = [1, 2, 3, 4, 5]
results = [y for x in numbers if (y := x ** 2) > 10]
print(results)  # [16, 25]
```

**示例6：增量赋值（复合赋值）**

```python
# 基本增量赋值
count = 0
count += 1   # count = count + 1
print(count) # 1

count *= 2   # count = count * 2
print(count) # 2

# 所有算术运算符都支持
x = 10
x += 5   # 加法赋值: 15
x -= 3   # 减法赋值: 12
x *= 2   # 乘法赋值: 24
x /= 4   # 除法赋值: 6.0
x //= 2  # 整除赋值: 3.0
x %= 2   # 取模赋值: 1.0
x **= 3  # 幂运算赋值: 1.0

# 字符串和列表也支持
message = "Hello"
message += " World"  # "Hello World"

numbers = [1, 2, 3]
numbers += [4, 5]    # [1, 2, 3, 4, 5]

# ⚠️ 注意：+= 和 extend() 的区别
list1 = [1, 2, 3]
list1 += [4, 5]      # [1, 2, 3, 4, 5]

list2 = [1, 2, 3]
list2 = list2 + [4, 5]  # 创建新列表
```

**示例7：条件赋值（三元运算符）**

```python
# 基本语法: 值1 if 条件 else 值2
age = 20
status = "成年人" if age >= 18 else "未成年人"
print(status)  # 成年人

# 实际应用：设置默认值
user_input = input("请输入姓名（直接回车使用默认）: ")
name = user_input if user_input else "匿名用户"
print(f"欢迎，{name}！")

# 嵌套条件表达式
score = 85
grade = "优秀" if score >= 90 else "良好" if score >= 80 else "及格" if score >= 60 else "不及格"
print(f"成绩等级: {grade}")

# 取较大/较小值
a, b = 10, 20
max_value = a if a > b else b
min_value = a if a < b else b
print(f"最大值: {max_value}, 最小值: {min_value}")

# ⚠️ 注意：不要过度嵌套，影响可读性
# ❌ 不好：过度嵌套
result = "A" if x > 90 else "B" if x > 80 else "C" if x > 70 else "D"

# ✅ 好：使用if-elif-else
if x > 90:
    result = "A"
elif x > 80:
    result = "B"
elif x > 70:
    result = "C"
else:
    result = "D"
```

**💡 核心要点**
- ✅ Python支持多种赋值方式，让代码更简洁
- ✅ 解包赋值非常强大，善用星号收集多余值
- ✅ 海象运算符让代码更紧凑，但不要滥用
- ✅ 增量赋值（+=）比完整赋值更高效

---

### 2.1.3 变量命名规则与最佳实践

好的变量名是自解释的文档，能让代码更易读、易维护。

**命名规则（必须遵守）**

```python
# 示例1：合法的变量名
user_name = "Alice"      # ✅ 字母、数字、下划线
age2 = 25                # ✅ 不以数字开头即可
_private = 42            # ✅ 可以以下划线开头
userName = "Bob"         # ✅ 驼峰命名（不推荐）
MAX_SIZE = 100           # ✅ 常量用全大写

# 示例2：非法的变量名
# 2nd_place = "Silver"   # ❌ 不能以数字开头
# user-name = "Alice"    # ❌ 不能包含连字符
# class = "A"            # ❌ 不能使用关键字
# my name = "Bob"        # ❌ 不能包含空格
# @variable = 10         # ❌ 不能包含特殊字符

# 示例3：查看所有关键字
import keyword
print(keyword.kwlist)
# ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 
#  'await', 'break', 'class', 'continue', 'def', 'del', ...]
```

**示例4：大小写敏感**

```python
# Python变量名区分大小写
age = 25
Age = 30
AGE = 35

print(age)  # 25
print(Age)  # 30
print(AGE)  # 35

# 这三个是完全不同的变量！
# ⚠️ 实际编程中应避免这种容易混淆的命名
```

**示例5：描述性命名 vs 无意义命名**

```python
# ❌ 不好：无意义的名称
a = 25
x = "John"
temp = 98.6
data = [1, 2, 3]

# ✅ 好：描述性名称
student_age = 25
student_name = "John"
body_temperature_fahrenheit = 98.6
test_scores = [1, 2, 3]

# 代码即文档
# ❌ 不好
def calc(x, y):
    return x * y * 3.14

# ✅ 好
def calculate_cylinder_volume(radius, height):
    PI = 3.14159
    return PI * radius * radius * height
```

**示例6：命名风格：蛇形 vs 驼峰**

```python
# Python官方推荐：蛇形命名法（snake_case）
user_name = "Alice"
total_price = 99.99
max_retry_count = 3
is_authenticated = True

# ❌ 不推荐：驼峰命名（camelCase）- 用于变量
userName = "Alice"      # JavaScript风格
totalPrice = 99.99      # 不符合Python习惯

# ✅ 驼峰命名用于类名（PascalCase）
class StudentInfo:
    pass

class BankAccount:
    pass

# 不同命名风格对比
def user_login():       # ✅ 函数用蛇形
    pass

def UserLogin():        # ❌ 不推荐
    pass

class user_manager:     # ❌ 类名应该用驼峰
    pass

class UserManager:      # ✅ 正确
    pass
```

**示例7：特殊命名约定**

```python
# 1. 私有变量：单下划线前缀（约定）
class MyClass:
    def __init__(self):
        self._internal_value = 10  # "内部使用"的约定
        self.public_value = 20     # 公开属性

# 2. 名称改编：双下划线前缀
class MyClass:
    def __init__(self):
        self.__private = "真正的私有"  # 触发名称改编
        # 实际变成 _MyClass__private

# 3. 魔法方法：双下划线包围
class Point:
    def __init__(self, x, y):  # 构造方法
        self.x = x
        self.y = y
    
    def __str__(self):         # 字符串表示
        return f"Point({self.x}, {self.y})"
    
    def __add__(self, other):  # 加法运算符重载
        return Point(self.x + other.x, self.y + other.y)

# 4. 常量：全大写+下划线
MAX_CONNECTIONS = 100
PI = 3.14159
DATABASE_URL = "localhost:5432"
DEFAULT_TIMEOUT = 30

# 5. 布尔变量：is_ 或 has_ 前缀
is_active = True
is_verified = False
has_permission = True
has_children = False
can_edit = True
```

**示例8：避免使用内置名称**

```python
# ❌ 错误：覆盖内置函数
list = [1, 2, 3]
print = "something"
sum = 100
max = 50
id = 12345

# 现在无法使用这些内置功能了！
# list(range(5))  # TypeError: 'list' object is not callable

# ✅ 正确：使用不同的名称
numbers_list = [1, 2, 3]
output_message = "something"
total_sum = 100
maximum_value = 50
user_id = 12345

# 常见需要避免的内置名称
# type, str, int, float, bool, dict, set, tuple
# input, print, len, min, max, sum, all, any
# open, file, dir, id, iter, next, range
# list, dict, set, object, property, staticmethod
```

**示例9：单字母变量的使用场景**

```python
# ✅ 可接受的单字母变量
# 1. 循环计数器
for i in range(10):
    print(i)

# 2. 数学坐标
x, y = 10, 20
point = (x, y)

# 3. 临时变量
for i, item in enumerate(items):
    print(i, item)

# 4. 约定俗成的变量
n = len(items)  # n表示数量
s = "some string"  # s表示字符串（在某些场景）

# ❌ 应避免的单字母变量
d = {"key": "value"}  # 应使用 config 或 data
l = [1, 2, 3]         # 应使用 numbers 或 items（且容易与1混淆）
o = SomeClass()       # 应使用 instance 或具体名称（容易与0混淆）
```

**示例10：长变量名 vs 短变量名**

```python
# ❌ 太短：不够清晰
t = 30
d = "Beijing"
p = 99.99

# ❌ 太长：冗余
the_maximum_number_of_retries_allowed = 3
the_current_temperature_in_celsius_degrees = 25.5

# ✅ 恰到好处：清晰且简洁
timeout_seconds = 30
destination_city = "Beijing"
product_price = 99.99

max_retries = 3
temperature_celsius = 25.5

# 作用域越大，名称应越描述性
# 局部变量（小作用域）
for i in range(10):  # ✅ i足够了
    pass

# 全局变量（大作用域）
APPLICATION_CONFIG = {...}  # ✅ 应该很描述性
```

**💡 命名最佳实践总结**

```python
# ✅ 推荐的命名规范（PEP 8）
# 1. 变量和函数：蛇形命名（snake_case）
user_name = "Alice"
def calculate_total_price():
    pass

# 2. 类名：帕斯卡命名（PascalCase）
class UserAccount:
    pass

# 3. 常量：全大写+下划线
MAX_SIZE = 100

# 4. 私有属性/方法：单下划线前缀
class MyClass:
    def _internal_method(self):
        pass

# 5. 布尔变量：is/has/can前缀
is_active = True
has_permission = False
can_edit = True

# 6. 避免单字母变量（除了循环计数器）
# 7. 避免使用内置名称
# 8. 名称应自解释，让代码易读
```

**⚠️ 常见命名陷阱**

```python
# 陷阱1：覆盖内置函数
list = [1, 2, 3]  # ❌ 覆盖了list()
# 解决：del list  # 删除变量，恢复内置函数

# 陷阱2：使用保留字
# class = "A"  # ❌ SyntaxError
class_name = "A"  # ✅ 正确

# 陷阱3：名称过于相似，容易混淆
user_data = {...}
userdata = {...}
userData = {...}
# ⚠️ 选择一种风格，保持一致

# 陷阱4：缩写不当
# tp = total_price  # ❌ 不清楚
# usr_nm = user_name  # ❌ 过度缩写
total_price = 100   # ✅ 清晰
user_name = "Alice" # ✅ 清晰

# 陷阱5：拼音命名（仅限中文环境）
# yonghu = "user"  # ❌ 在国际项目中避免
user = "user"      # ✅ 使用英文
```

---

### 2.1.4 变量作用域初探

变量的作用域决定了在代码的哪些部分可以访问该变量。

**示例1：局部作用域 vs 全局作用域**

```python
# 全局变量
global_var = "我是全局变量"

def my_function():
    # 局部变量
    local_var = "我是局部变量"
    print(global_var)  # ✅ 可以访问全局变量
    print(local_var)   # ✅ 可以访问局部变量

my_function()
print(global_var)      # ✅ 可以访问全局变量
# print(local_var)     # ❌ NameError: 局部变量在函数外不可见
```

**示例2：LEGB规则**

Python变量查找顺序：**L**ocal → **E**nclosing → **G**lobal → **B**uilt-in

```python
# Built-in（内置）
# len, print, range 等内置函数

# Global（全局）
x = "global x"

def outer():
    # Enclosing（闭包）
    x = "enclosing x"
    
    def inner():
        # Local（局部）
        x = "local x"
        print(x)  # 打印哪个x？
    
    inner()  # "local x" - 优先使用最近的

outer()

# 如果inner()中没有x，会查找outer()中的x
def outer2():
    x = "enclosing x"
    
    def inner2():
        print(x)  # 查找到enclosing中的x
    
    inner2()  # "enclosing x"

outer2()
```

**示例3：global关键字**

```python
count = 0  # 全局变量

def increment():
    global count  # 声明要修改全局变量
    count += 1

def get_count():
    return count  # 读取全局变量不需要global

increment()
increment()
increment()
print(get_count())  # 3

# ⚠️ 不使用global会报错
def wrong_increment():
    # count += 1  # ❌ UnboundLocalError
    # Python认为count是局部变量，但在赋值前就被引用了
    pass
```

**示例4：nonlocal关键字（闭包）**

```python
def outer():
    x = 10
    
    def inner():
        nonlocal x  # 声明要修改外层函数的变量
        x += 5
        print(f"inner中: x = {x}")
    
    print(f"调用inner前: x = {x}")
    inner()
    print(f"调用inner后: x = {x}")

outer()
# 输出:
# 调用inner前: x = 10
# inner中: x = 15
# 调用inner后: x = 15

# 不使用nonlocal
def outer2():
    x = 10
    
    def inner2():
        x = 15  # 创建新的局部变量，不影响外层的x
        print(f"inner2中: x = {x}")
    
    print(f"调用inner2前: x = {x}")
    inner2()
    print(f"调用inner2后: x = {x}")  # 外层x不变

outer2()
# 输出:
# 调用inner2前: x = 10
# inner2中: x = 15
# 调用inner2后: x = 10
```

**示例5：作用域陷阱**

```python
# 陷阱1：意外创建局部变量
x = 10

def modify():
    # x = x + 1  # ❌ UnboundLocalError
    # 因为有赋值操作，Python认为x是局部变量
    # 但赋值前就引用了x
    pass

# 解决方案
def modify_correct():
    global x
    x = x + 1

# 陷阱2：循环变量的作用域
for i in range(5):
    pass

print(i)  # 4 - Python中循环变量会"泄漏"到外部

# 列表推导式的变量不会泄漏
squares = [x**2 for x in range(5)]
# print(x)  # NameError - x不存在于外部作用域（Python 3）

# 陷阱3：函数默认参数只计算一次
def append_to_list(item, lst=[]):
    lst.append(item)
    return lst

print(append_to_list(1))  # [1]
print(append_to_list(2))  # [1, 2] - 意外！
# 默认参数[]在函数定义时创建，所有调用共享同一个列表
```

**💡 作用域核心要点**
- ✅ 理解LEGB规则：Local → Enclosing → Global → Built-in
- ✅ 修改全局变量需要`global`关键字
- ✅ 修改闭包变量需要`nonlocal`关键字
- ⚠️ 避免在函数内意外创建同名局部变量
- ⚠️ 可变默认参数陷阱（后续详细讲解）

---

### 2.1.5 常见陷阱：可变对象赋值

这是Python中最容易出错的地方之一！

**陷阱1：赋值创建引用，不是副本**

```python
# ❌ 常见错误
list1 = [1, 2, 3]
list2 = list1  # list2和list1指向同一个列表！
list2.append(4)

print(list1)  # [1, 2, 3, 4] - list1也被修改了！
print(list2)  # [1, 2, 3, 4]
print(list1 is list2)  # True - 它们是同一个对象

# ✅ 正确做法1：使用copy()
list1 = [1, 2, 3]
list2 = list1.copy()  # 创建副本
list2.append(4)

print(list1)  # [1, 2, 3] - list1不变
print(list2)  # [1, 2, 3, 4]

# ✅ 正确做法2：使用切片
list1 = [1, 2, 3]
list2 = list1[:]  # 创建副本
list2.append(4)

print(list1)  # [1, 2, 3]
print(list2)  # [1, 2, 3, 4]

# ✅ 正确做法3：使用list()构造函数
list1 = [1, 2, 3]
list2 = list(list1)  # 创建副本
list2.append(4)

print(list1)  # [1, 2, 3]
print(list2)  # [1, 2, 3, 4]
```

**陷阱2：浅拷贝 vs 深拷贝**

```python
import copy

# 浅拷贝：只复制第一层
original = [[1, 2], [3, 4]]
shallow = original.copy()  # 或 original[:]

shallow[0].append(3)  # 修改嵌套列表
print(original)  # [[1, 2, 3], [3, 4]] - 原列表也被修改了！
print(shallow)   # [[1, 2, 3], [3, 4]]

# 深拷贝：递归复制所有层次
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)

deep[0].append(3)  # 修改嵌套列表
print(original)  # [[1, 2], [3, 4]] - 原列表不受影响
print(deep)      # [[1, 2, 3], [3, 4]]

# 实际应用示例
# 场景：创建游戏棋盘
board = [[' ' for _ in range(3)] for _ in range(3)]  # ✅ 正确

# ❌ 错误做法
# row = [' '] * 3
# board = [row] * 3  # 所有行都是同一个列表！
# board[0][0] = 'X'
# print(board)  # [['X', ' ', ' '], ['X', ' ', ' '], ['X', ' ', ' ']]
```

**陷阱3：函数参数的可变对象**

```python
# ❌ 错误：修改传入的可变对象
def add_item_wrong(item, lst):
    lst.append(item)  # 修改了原列表！
    return lst

my_list = [1, 2, 3]
result = add_item_wrong(4, my_list)
print(my_list)  # [1, 2, 3, 4] - 原列表被修改了

# ✅ 正确做法1：在函数内创建副本
def add_item_correct(item, lst):
    new_list = lst.copy()
    new_list.append(item)
    return new_list

my_list = [1, 2, 3]
result = add_item_correct(4, my_list)
print(my_list)  # [1, 2, 3] - 原列表不变
print(result)   # [1, 2, 3, 4]

# ✅ 正确做法2：明确说明会修改参数
def append_item(item, lst):
    """
    向列表添加元素
    ⚠️ 注意：会修改原列表
    """
    lst.append(item)
    return lst  # 返回原列表的引用

# ✅ 正确做法3：使用不可变类型
def add_item_tuple(item, tpl):
    return tpl + (item,)  # 元组是不可变的，返回新元组

my_tuple = (1, 2, 3)
result = add_item_tuple(4, my_tuple)
print(my_tuple)  # (1, 2, 3) - 原元组不变
print(result)    # (1, 2, 3, 4)
```

**陷阱4：字典和集合的可变性**

```python
# 字典也是可变对象
original_dict = {'a': 1, 'b': 2}
copied_dict = original_dict  # 引用，不是副本
copied_dict['c'] = 3

print(original_dict)  # {'a': 1, 'b': 2, 'c': 3} - 被修改了

# ✅ 正确：使用copy()
original_dict = {'a': 1, 'b': 2}
copied_dict = original_dict.copy()
copied_dict['c'] = 3

print(original_dict)  # {'a': 1, 'b': 2}
print(copied_dict)    # {'a': 1, 'b': 2, 'c': 3}

# 集合也是可变对象
original_set = {1, 2, 3}
copied_set = original_set  # 引用
copied_set.add(4)

print(original_set)  # {1, 2, 3, 4} - 被修改了

# ✅ 正确：使用copy()
original_set = {1, 2, 3}
copied_set = original_set.copy()
copied_set.add(4)

print(original_set)  # {1, 2, 3}
print(copied_set)    # {1, 2, 3, 4}
```

**陷阱5：链式赋值与可变对象**

```python
# ❌ 危险：多个变量指向同一个可变对象
x = y = z = []  # 所有变量都指向同一个列表
x.append(1)

print(x)  # [1]
print(y)  # [1] - 意外！
print(z)  # [1] - 意外！

# ✅ 正确：分别创建对象
x = []
y = []
z = []
x.append(1)

print(x)  # [1]
print(y)  # []
print(z)  # []

# 或使用列表推导式
lists = [[] for _ in range(3)]
lists[0].append(1)
print(lists)  # [[1], [], []]
```

**💡 可变对象陷阱总结**
- ⚠️ 赋值（=）创建引用，不创建副本
- ⚠️ 修改可变对象会影响所有引用
- ✅ 需要副本时使用`.copy()`或`[:]`
- ✅ 嵌套结构使用`copy.deepcopy()`
- ✅ 函数参数传递可变对象时要小心
- ✅ 避免链式赋值可变对象

---

## 2.2 基本数据类型

数据类型定义了数据的种类和可以对数据执行的操作。Python是强类型语言（不会自动进行不兼容的类型转换），同时也是动态类型语言（变量类型在运行时确定）。

### 2.2.1 数值类型

Python提供三种数值类型：整数（int）、浮点数（float）和复数（complex）。

**整数（int）- 无限精度**

```python
# 示例1：整数基础
age = 25
year = 2025
count = 0
negative = -100

# Python 3的整数支持任意精度，只受内存限制
big_number = 123456789012345678901234567890
print(big_number * 2)  # 完全正常，不会溢出

# 示例2：不同进制表示
binary = 0b1010      # 二进制，值为10
octal = 0o12         # 八进制，值为10
hexadecimal = 0xA    # 十六进制，值为10

print(binary, octal, hexadecimal)  # 10 10 10

# 转换为不同进制字符串
num = 42
print(bin(num))   # '0b101010'
print(oct(num))   # '0o52'
print(hex(num))   # '0x2a'

# 示例3：使用下划线提高可读性（Python 3.6+）
million = 1_000_000
billion = 1_000_000_000
credit_card = 1234_5678_9012_3456

print(million)  # 1000000（下划线只是为了阅读，不影响值）

# 示例4：整数运算
a = 10
b = 3

print(a + b)   # 13  加法
print(a - b)   # 7   减法
print(a * b)   # 30  乘法
print(a / b)   # 3.333...  除法（返回浮点数）
print(a // b)  # 3   整除（向下取整）
print(a % b)   # 1   取模（余数）
print(a ** b)  # 1000  幂运算（10的3次方）

# 示例5：整除的特殊情况
print(17 // 5)   # 3
print(-17 // 5)  # -4（向下取整，不是截断）
print(17 // -5)  # -4
print(-17 // -5) # 3

# 取模运算
print(17 % 5)    # 2
print(-17 % 5)   # 3
print(17 % -5)   # -3
print(-17 % -5)  # -2

# 实际应用：判断奇偶
number = 17
if number % 2 == 0:
    print("偶数")
else:
    print("奇数")  # 输出这个
```

**浮点数（float）- 双精度浮点**

```python
# 示例1：浮点数基础
price = 19.99
temperature = -5.5
pi = 3.14159

# 科学计数法
speed_of_light = 3e8        # 3 × 10^8 = 300000000.0
planck_constant = 6.626e-34  # 6.626 × 10^-34
avogadro = 6.022e23         # 6.022 × 10^23

print(speed_of_light)     # 300000000.0
print(planck_constant)    # 6.626e-34

# 示例2：特殊浮点值
infinity = float('inf')      # 正无穷
neg_infinity = float('-inf') # 负无穷
not_a_number = float('nan')  # 非数字

print(infinity > 1000000)    # True
print(neg_infinity < -1000000)  # True
print(not_a_number == not_a_number)  # False（NaN不等于自己）

import math
print(math.isnan(not_a_number))  # True
print(math.isinf(infinity))      # True

# 示例3：浮点数运算
a = 10.5
b = 3.2

print(a + b)  # 13.7
print(a - b)  # 7.3
print(a * b)  # 33.6
print(a / b)  # 3.28125
print(a // b) # 3.0
print(a % b)  # 0.8999999999999995
print(a ** b) # 1838.4547...

# 示例4：浮点数精度问题 ⚠️ 重要！
print(0.1 + 0.2)  # 0.30000000000000004（不是0.3！）
print(0.1 + 0.2 == 0.3)  # False

# 为什么会这样？
# 计算机使用二进制存储浮点数
# 0.1和0.2无法用二进制精确表示
# 类似十进制无法精确表示1/3（0.333...）

# ✅ 解决方案1：使用decimal模块
from decimal import Decimal

result = Decimal('0.1') + Decimal('0.2')
print(result)  # 0.3
print(result == Decimal('0.3'))  # True

# 金融计算必须使用Decimal
price = Decimal('19.99')
quantity = Decimal('3')
total = price * quantity
print(total)  # 59.97（精确）

# ✅ 解决方案2：使用round()
result = round(0.1 + 0.2, 10)
expected = round(0.3, 10)
print(result == expected)  # True

# ✅ 解决方案3：使用math.isclose()
import math
print(math.isclose(0.1 + 0.2, 0.3))  # True

# 可以设置容差
print(math.isclose(0.1 + 0.2, 0.3, rel_tol=1e-9))  # True

# 示例5：整数与浮点数的转换
# 整数 → 浮点数
x = 10
y = float(x)
print(y, type(y))  # 10.0 <class 'float'>

# 浮点数 → 整数（截断小数部分）
a = 3.14
b = int(a)
print(b, type(b))  # 3 <class 'int'>

c = -3.14
d = int(c)
print(d)  # -3（向零截断）

# 四舍五入
print(round(3.14))    # 3
print(round(3.5))     # 4
print(round(3.6))     # 4
print(round(4.5))     # 4（偶数舍入）
print(round(5.5))     # 6（偶数舍入）

# 指定小数位数
print(round(3.14159, 2))  # 3.14
print(round(3.14159, 3))  # 3.142
```

**复数（complex）- 支持复数运算**

```python
# 示例1：创建复数
z1 = 3 + 4j  # j表示虚数单位
z2 = complex(3, 4)  # 使用构造函数

print(z1)  # (3+4j)
print(z2)  # (3+4j)
print(z1 == z2)  # True

# 示例2：访问实部和虚部
z = 3 + 4j
print(z.real)  # 3.0
print(z.imag)  # 4.0

# 示例3：复数运算
z1 = 3 + 4j
z2 = 1 + 2j

print(z1 + z2)  # (4+6j)
print(z1 - z2)  # (2+2j)
print(z1 * z2)  # (-5+10j)
print(z1 / z2)  # (2.2+0.4j)

# 共轭复数
print(z1.conjugate())  # (3-4j)

# 模（绝对值）
print(abs(z1))  # 5.0（√(3²+4²)）

# 示例4：实际应用
# 电路分析、信号处理、量子计算等领域
impedance = 50 + 30j  # 阻抗
print(f"阻抗: {abs(impedance):.2f} Ω")
```

**💡 数值类型核心要点**
- ✅ 整数支持任意精度，不会溢出
- ⚠️ 浮点数有精度问题，金融计算使用Decimal
- ✅ 除法（/）总返回浮点数，整除（//）向下取整
- ✅ 复数用于科学计算

---

### 2.2.2 字符串类型（str）

字符串是**不可变的**Unicode字符序列，是Python中最常用的数据类型之一。

**创建字符串的多种方式**

```python
# 示例1：单引号和双引号
name1 = 'Alice'
name2 = "Bob"
print(name1, name2)  # Alice Bob

# 两者完全等价，选择哪个取决于字符串内容
message1 = "He said 'Hello'"   # 包含单引号用双引号
message2 = 'She said "Hi"'     # 包含双引号用单引号

# 或使用转义字符
message3 = "He said \"Hello\""
message4 = 'She said \'Hi\''

# 示例2：三引号 - 多行字符串
poem = """
床前明月光，
疑是地上霜。
举头望明月，
低头思故乡。
"""
print(poem)

# 三引号也可以用单引号
docstring = '''
这是文档字符串
可以跨越多行
通常用于函数说明
'''

# 示例3：原始字符串（忽略转义）
# 普通字符串中 \n 表示换行
path1 = "C:\new\test"  # ⚠️ \n 和 \t 会被解释为换行和制表符
print(path1)  # C:
              # ew    est

# 使用原始字符串
path2 = r"C:\new\test"  # r前缀表示原始字符串
print(path2)  # C:\new\test

# 正则表达式中常用原始字符串
import re
pattern = r"\d{3}-\d{4}"  # 匹配电话号码

# 示例4：f-字符串（格式化，Python 3.6+）
name = "Alice"
age = 25
score = 95.5

# 基本用法
message = f"我叫{name}，今年{age}岁"
print(message)  # 我叫Alice，今年25岁

# 表达式计算
print(f"明年我{age + 1}岁")  # 明年我26岁
print(f"{name}的成绩是{score}")  # Alice的成绩是95.5

# 格式化输出
print(f"{score:.1f}")      # 95.5（保留1位小数）
print(f"{score:>10.2f}")   # 右对齐，宽度10，2位小数
print(f"{score:<10.2f}")   # 左对齐
print(f"{score:^10.2f}")   # 居中对齐

# 千分位分隔符
big_num = 1000000
print(f"{big_num:,}")      # 1,000,000
print(f"{big_num:_.2f}")   # 1_000_000.00

# 示例5：字符串拼接
# 方法1：+运算符
first = "Hello"
last = "World"
message = first + " " + last  # "Hello World"

# 方法2：join()（推荐，更高效）
words = ["Hello", "World", "Python"]
message = " ".join(words)  # "Hello World Python"

# 大量拼接用join，不要用+
# ❌ 低效
result = ""
for i in range(1000):
    result += str(i)  # 每次创建新字符串

# ✅ 高效
result = "".join(str(i) for i in range(1000))

# 示例6：字符串乘法
separator = "=" * 50
print(separator)  # ==================================================

# 创建分隔线
print("-" * 20)  # --------------------
print("*" * 10)  # **********
```

**字符串索引与切片**

```python
# 示例1：字符串索引
text = "Python"

# 正向索引（从0开始）
print(text[0])   # 'P'
print(text[1])   # 'y'
print(text[5])   # 'n'

# 负向索引（从-1开始）
print(text[-1])  # 'n'
print(text[-2])  # 'o'
print(text[-6])  # 'P'

# 索引越界会报错
# print(text[10])  # IndexError

# 示例2：字符串切片 [start:stop:step]
text = "Python Programming"

# 基本切片
print(text[0:6])    # 'Python'
print(text[:6])     # 'Python'（start默认为0）
print(text[7:])     # 'Programming'（stop默认为末尾）
print(text[:])      # 'Python Programming'（完整复制）

# 指定步长
print(text[::2])    # 'Pto rgamn'（每隔一个字符）
print(text[::3])    # 'Ph orm'

# 反转字符串
print(text[::-1])   # 'gnimmargorP nohtyP'

# 负索引切片
print(text[-11:])   # 'Programming'
print(text[:-12])   # 'Python'

# 示例3：切片技巧
text = "Hello, World!"

# 获取前3个字符
print(text[:3])     # 'Hel'

# 获取后3个字符
print(text[-3:])    # 'ld!'

# 去掉第一个和最后一个字符
print(text[1:-1])   # 'ello, World'

# 提取奇数位置的字符
print(text[::2])    # 'Hlo ol!'

# 提取偶数位置的字符
print(text[1::2])   # 'el,Wrd'

# 示例4：字符串是不可变的
text = "Python"
# text[0] = 'J'  # ❌ TypeError: 字符串不支持修改

# 如果需要修改，创建新字符串
text = 'J' + text[1:]
print(text)  # 'Jython'
```

**常用字符串方法**

```python
# 示例1：大小写转换
text = "  Hello, World!  "

print(text.upper())       # '  HELLO, WORLD!  '
print(text.lower())       # '  hello, world!  '
print(text.title())       # '  Hello, World!  '
print(text.capitalize())  # '  hello, world!  '
print(text.swapcase())    # '  hELLO, wORLD!  '

# 示例2：去除空格
print(text.strip())       # 'Hello, World!'（两端）
print(text.lstrip())      # 'Hello, World!  '（左端）
print(text.rstrip())      # '  Hello, World!'（右端）

# 去除指定字符
url = "https://www.example.com/"
print(url.strip("https://"))  # 'www.example.com/'
print(url.rstrip("/"))        # 'https://www.example.com'

# 示例3：查找和替换
text = "Python is awesome. Python is powerful."

# 查找子串
print(text.find("Python"))        # 0（首次出现的索引）
print(text.find("awesome"))       # 10
print(text.find("Java"))          # -1（未找到）

# 计数
print(text.count("Python"))       # 2
print(text.count("is"))           # 2

# 替换
new_text = text.replace("Python", "JavaScript")
print(new_text)  # 'JavaScript is awesome. JavaScript is powerful.'

# 替换指定次数
new_text = text.replace("Python", "Java", 1)
print(new_text)  # 'Java is awesome. Python is powerful.'

# 示例4：分割和连接
# 分割
text = "apple,banana,cherry,date"
fruits = text.split(",")
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

# 按行分割
lines = """line1
line2
line3"""
print(lines.split("\n"))  # ['line1', 'line2', 'line3']
print(lines.splitlines()) # ['line1', 'line2', 'line3']（更好）

# 连接
words = ["Hello", "World", "Python"]
sentence = " ".join(words)
print(sentence)  # 'Hello World Python'

# 路径连接
import os
path = os.path.join("folder", "subfolder", "file.txt")
print(path)  # 'folder/subfolder/file.txt'（Unix）
             # 'folder\subfolder\file.txt'（Windows）

# 示例5：检查方法
text = "Hello World"

# 开头和结尾
print(text.startswith("Hello"))   # True
print(text.endswith("World"))     # True
print(text.startswith(("Hi", "Hello")))  # True（元组）

# 包含检查
print("World" in text)            # True
print("Python" in text)           # False

# 类型检查
print("12345".isdigit())          # True
print("abc123".isdigit())         # False
print("hello".isalpha())          # True
print("hello123".isalpha())       # False
print("hello123".isalnum())       # True（字母或数字）
print("   ".isspace())            # True
print("Hello World".istitle())    # True

# 示例6：对齐和填充
text = "Python"

# 左对齐
print(text.ljust(20))       # 'Python              '
print(text.ljust(20, '-'))  # 'Python--------------'

# 右对齐
print(text.rjust(20))       # '              Python'
print(text.rjust(20, '*'))  # '**************Python'

# 居中
print(text.center(20))      # '       Python       '
print(text.center(20, '=')) # '=======Python======='

# 补零（用于数字）
num = "42"
print(num.zfill(5))         # '00042'

# 示例7：高级格式化
# format()方法
name = "Alice"
age = 25
message = "My name is {} and I'm {} years old".format(name, age)
print(message)

# 指定位置
message = "My name is {0} and I'm {1} years old. {0} is my name.".format(name, age)
print(message)

# 命名参数
message = "My name is {name} and I'm {age} years old".format(name="Bob", age=30)
print(message)

# 格式化规格
print("{:.2f}".format(3.14159))      # '3.14'
print("{:>10}".format("right"))      # '     right'
print("{:<10}".format("left"))       # 'left      '
print("{:^10}".format("center"))     # '  center  '
print("{:0>5}".format("42"))         # '00042'

# 示例8：字符串与列表互转
# 字符串 → 列表
text = "Python"
char_list = list(text)
print(char_list)  # ['P', 'y', 't', 'h', 'o', 'n']

# 列表 → 字符串
chars = ['P', 'y', 't', 'h', 'o', 'n']
text = "".join(chars)
print(text)  # 'Python'
```

**字符串实用技巧**

```python
# 示例1：反转字符串
text = "Hello"
reversed_text = text[::-1]
print(reversed_text)  # 'olleH'

# 示例2：检查回文
def is_palindrome(s):
    s = s.lower().replace(" ", "")  # 转小写，去空格
    return s == s[::-1]

print(is_palindrome("A man a plan a canal Panama"))  # True
print(is_palindrome("Hello"))  # False

# 示例3：统计字符频率
text = "hello world"
char_count = {}
for char in text:
    if char != " ":
        char_count[char] = char_count.get(char, 0) + 1

print(char_count)  # {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}

# 使用Counter（更简单）
from collections import Counter
char_count = Counter(text.replace(" ", ""))
print(char_count)  # Counter({'l': 3, 'o': 2, 'h': 1, 'e': 1, 'w': 1, 'r': 1, 'd': 1})

# 示例4：移除多余空格
text = "  Hello    World   Python  "
# 方法1：split + join
clean = " ".join(text.split())
print(clean)  # 'Hello World Python'

# 方法2：正则表达式
import re
clean = re.sub(r'\s+', ' ', text.strip())
print(clean)  # 'Hello World Python'

# 示例5：首字母大写
def capitalize_words(s):
    return " ".join(word.capitalize() for word in s.split())

print(capitalize_words("hello world python"))  # 'Hello World Python'
```

**💡 字符串核心要点**
- ✅ 字符串是不可变的，修改会创建新字符串
- ✅ 索引从0开始，负索引从-1开始
- ✅ 切片语法：[start:stop:step]
- ✅ f-字符串是最方便的格式化方式
- ✅ join()比+更高效用于拼接多个字符串
- ⚠️ 字符串不能原地修改，需要创建新字符串

---

### 2.2.3 布尔类型（bool）

布尔值只有两个：`True`和`False`（注意首字母大写）。

**布尔值基础**

```python
# 示例1：创建布尔值
is_active = True
is_admin = False

print(type(is_active))  # <class 'bool'>

# 示例2：比较运算返回布尔值
age = 25
print(age > 18)   # True
print(age == 30)  # False
print(age != 25)  # False

# 示例3：布尔运算
# and：两边都为True才返回True
print(True and True)    # True
print(True and False)   # False
print(False and False)  # False

# or：任一边为True就返回True
print(True or False)    # True
print(False or False)   # False

# not：取反
print(not True)         # False
print(not False)        # True

# 示例4：组合使用
age = 25
has_license = True
is_sober = True

can_drive = age >= 18 and has_license and is_sober
print(can_drive)  # True

# 示例5：短路求值
def expensive_check():
    print("执行了昂贵的检查")
    return True

# and：第一个为False，不执行第二个
result = False and expensive_check()  # 不打印
print(result)  # False

# or：第一个为True，不执行第二个
result = True or expensive_check()  # 不打印
print(result)  # True

# 实际应用
data = None
# if data != None and len(data) > 0:  # 如果data是None，len(data)会报错
if data and len(data) > 0:  # ✅ 安全：data为None时不执行len(data)
    print("数据非空")
```

**真值测试（Truthy and Falsy）**

```python
# 示例1：假值（Falsy）- 以下值在布尔上下文中为False
# False, None, 0, 0.0, "", [], {}, set(), ()

# 测试空值
if []:
    print("不会执行")
else:
    print("空列表是False")  # 执行

if "":
    print("不会执行")
else:
    print("空字符串是False")  # 执行

if 0:
    print("不会执行")
else:
    print("0是False")  # 执行

if None:
    print("不会执行")
else:
    print("None是False")  # 执行

# 示例2：真值（Truthy）- 其他所有值
if [1, 2, 3]:
    print("非空列表是True")  # 执行

if "Hello":
    print("非空字符串是True")  # 执行

if 42:
    print("非零数字是True")  # 执行

# 示例3：实用技巧
# 检查列表是否为空
items = []
if not items:  # ✅ Pythonic
    print("列表为空")

# ❌ 不推荐
if len(items) == 0:
    print("列表为空")

# 检查字符串是否为空
name = ""
if not name:  # ✅ 简洁
    print("名字为空")

# 设置默认值
user_input = ""
name = user_input or "匿名用户"  # 如果user_input为空，使用"匿名用户"
print(name)  # '匿名用户'

# 示例4：布尔运算符的返回值
# and返回第一个假值，或最后一个值
print(0 and 5)      # 0
print(5 and 10)     # 10
print(5 and 0)      # 0
print("" and "hi")  # ""
print("hi" and "bye")  # "bye"

# or返回第一个真值，或最后一个值
print(0 or 5)       # 5
print(5 or 10)      # 5
print(0 or False)   # False
print("" or "hi")   # "hi"
print("hi" or "bye")  # "hi"

# 实际应用：提供默认值
def greet(name=None):
    name = name or "Guest"  # 如果name为None，使用"Guest"
    print(f"Hello, {name}!")

greet()        # Hello, Guest!
greet("Alice") # Hello, Alice!

# 示例5：bool()函数
# 将任何值转换为布尔值
print(bool(0))         # False
print(bool(1))         # True
print(bool(""))        # False
print(bool("Hello"))   # True
print(bool([]))        # False
print(bool([1, 2]))    # True
print(bool(None))      # False

# 示例6：比较链
# Python支持链式比较
age = 25
if 18 <= age < 65:
    print("工作年龄")  # 执行

# 等价于
if age >= 18 and age < 65:
    print("工作年龄")

# 多重比较
x = 5
if 0 < x < 10:
    print("x在0到10之间")  # 执行

# 可以任意链接
if 1 < 2 < 3 < 4:
    print("递增序列")  # 执行
```

**💡 布尔类型核心要点**
- ✅ `True`和`False`首字母大写
- ✅ 空值（空列表、空字符串、0、None）为False
- ✅ 非空值为True
- ✅ 善用短路求值提高性能
- ✅ 使用`if not items`而非`if len(items) == 0`

---

## 2.3 运算符详解

运算符是执行特定操作的符号。Python提供了丰富的运算符类型。

### 2.3.1 算术运算符

```python
# 示例1：基本算术运算
a = 10
b = 3

print(a + b)   # 13  加法
print(a - b)   # 7   减法
print(a * b)   # 30  乘法
print(a / b)   # 3.333...  除法（总是返回浮点数）
print(a // b)  # 3   整除（向下取整）
print(a % b)   # 1   取模（余数）
print(a ** b)  # 1000  幂运算（10的3次方）

# 示例2：除法 vs 整除
print(10 / 3)   # 3.3333333333333335
print(10 // 3)  # 3

# ⚠️ 注意：Python 3的除法总是返回浮点数
print(10 / 5)   # 2.0（不是2）
print(type(10 / 5))  # <class 'float'>

# 整除是向下取整，不是截断
print(7 // 2)    # 3
print(-7 // 2)   # -4（不是-3！）
print(7 // -2)   # -4
print(-7 // -2)  # 3

# 示例3：取模运算的实际应用
# 判断奇偶
number = 17
if number % 2 == 0:
    print("偶数")
else:
    print("奇数")  # 输出

# 循环索引
items = ["a", "b", "c", "d", "e"]
for i in range(10):
    index = i % len(items)
    print(items[index])  # 循环访问列表元素

# 示例4：幂运算
print(2 ** 3)    # 8
print(2 ** 10)   # 1024
print(10 ** 6)   # 1000000

# 平方根
print(9 ** 0.5)  # 3.0
print(16 ** 0.5) # 4.0

# 也可以用math.sqrt()
import math
print(math.sqrt(9))  # 3.0

# 示例5：字符串和列表的算术运算
# 字符串重复
print("Python" * 3)  # 'PythonPythonPython'
print("-" * 50)      # '--------------------------------------------------'

# 列表重复
print([1, 2, 3] * 3)  # [1, 2, 3, 1, 2, 3, 1, 2, 3]

# 字符串/列表拼接
print("Hello" + " " + "World")  # 'Hello World'
print([1, 2] + [3, 4])          # [1, 2, 3, 4]

# ⚠️ 注意：不能对不同类型使用+
# print("Age: " + 25)  # TypeError
print("Age: " + str(25))  # ✅ 'Age: 25'

# 示例6：运算符优先级
result = 2 + 3 * 4      # 14（先乘后加）
result = (2 + 3) * 4    # 20（括号优先）

result = 2 ** 3 ** 2    # 512（幂运算从右到左）
# 等价于 2 ** (3 ** 2) = 2 ** 9 = 512

# 复杂表达式应该拆分或加括号
# ❌ 难以阅读
result = 2 + 3 * 4 ** 2 // 5 - 1

# ✅ 更清晰
power = 4 ** 2          # 16
multiply = 3 * power    # 48
divide = multiply // 5  # 9
result = 2 + divide - 1 # 10
```

### 2.3.2 比较运算符

```python
# 示例1：基本比较
a = 10
b = 20

print(a == b)   # False  等于
print(a != b)   # True   不等于
print(a > b)    # False  大于
print(a < b)    # True   小于
print(a >= b)   # False  大于或等于
print(a <= b)   # True   小于或等于

# 示例2：字符串比较（字典序）
print("apple" < "banana")  # True
print("Apple" < "apple")   # True（大写字母ASCII值更小）
print("10" < "2")          # True（字符串比较，不是数字比较）

# 示例3：链式比较（Python特有）
age = 25

# 传统方式
if age >= 18 and age < 65:
    print("工作年龄")

# 链式比较（更优雅）
if 18 <= age < 65:
    print("工作年龄")  # 执行

# 多重链式
x = 5
if 0 < x <= 10:
    print("x在1到10之间")  # 执行

# 示例4：== vs is
# ==比较值，is比较身份（内存地址）
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)   # True（值相同）
print(a is b)   # False（不同对象）
print(a is c)   # True（同一对象）

# ⚠️ 小整数缓存（-5到256）
x = 256
y = 256
print(x is y)   # True（Python内部优化）

x = 257
y = 257
print(x is y)   # False（超出缓存范围）

# ✅ None的比较应使用is
value = None
if value is None:  # 推荐
    print("值为None")

if value == None:  # 不推荐
    print("值为None")

# 示例5：比较不同类型
# Python 3不允许比较不兼容的类型
# print(10 < "20")  # TypeError

# 但可以比较数值类型
print(10 == 10.0)  # True
print(10 < 10.5)   # True

# 示例6：布尔值的比较
# True等于1，False等于0
print(True == 1)    # True
print(False == 0)   # True
print(True + True)  # 2
print(True * 5)     # 5
```

### 2.3.3 逻辑运算符

```python
# 示例1：and运算符
# 两边都为True时返回True
age = 25
has_license = True

if age >= 18 and has_license:
    print("可以驾驶")  # 执行

# 示例2：or运算符
# 任一边为True时返回True
is_weekend = True
is_holiday = False

if is_weekend or is_holiday:
    print("可以休息")  # 执行

# 示例3：not运算符
# 反转布尔值
is_raining = False

if not is_raining:
    print("不下雨")  # 执行

# 示例4：复杂逻辑
age = 25
is_student = True
income = 30000

# 学生或低收入者可以获得折扣
if is_student or income < 50000:
    print("享受折扣")  # 执行

# 成年且有收入的学生
if age >= 18 and is_student and income > 0:
    print("可以申请学生信用卡")  # 执行

# 示例5：短路求值
def expensive_operation():
    print("执行昂贵操作")
    return True

# and：第一个为False，不执行后面的
result = False and expensive_operation()  # 不打印
print(result)  # False

# or：第一个为True，不执行后面的
result = True or expensive_operation()  # 不打印
print(result)  # True

# 实际应用：避免错误
data = None
# ❌ 错误
# if len(data) > 0:  # AttributeError

# ✅ 正确：利用短路求值
if data and len(data) > 0:
    print("数据非空")

# 示例6：逻辑运算符的返回值
# and返回第一个假值，或最后一个值
print(5 and 10)     # 10
print(0 and 5)      # 0
print(5 and 0)      # 0

# or返回第一个真值，或最后一个值
print(5 or 10)      # 5
print(0 or 5)       # 5
print(0 or False)   # False

# 提供默认值
name = ""
display_name = name or "匿名用户"
print(display_name)  # '匿名用户'

user_input = input("请输入姓名: ") or "Guest"
print(f"你好, {user_input}!")

# 示例7：组合多个条件
# 使用括号提高可读性
is_adult = age >= 18
has_permission = is_student or is_admin
can_access = is_adult and has_permission

if can_access:
    print("允许访问")

# 或者内联
if (age >= 18) and (is_student or is_admin):
    print("允许访问")
```

### 2.3.4 赋值运算符

```python
# 示例1：基本赋值
x = 10

# 示例2：复合赋值运算符
x = 10
x += 5   # x = x + 5，结果：15
x -= 3   # x = x - 3，结果：12
x *= 2   # x = x * 2，结果：24
x /= 4   # x = x / 4，结果：6.0
x //= 2  # x = x // 2，结果：3.0
x %= 2   # x = x % 2，结果：1.0
x **= 3  # x = x ** 3，结果：1.0

# 示例3：字符串和列表的复合赋值
# 字符串
message = "Hello"
message += " World"  # message = message + " World"
print(message)  # 'Hello World'

# 列表
numbers = [1, 2, 3]
numbers += [4, 5]  # numbers = numbers + [4, 5]
print(numbers)  # [1, 2, 3, 4, 5]

# ⚠️ 注意：+= 和 extend() 的区别
list1 = [1, 2, 3]
list1 += [4, 5]  # 原地修改
print(list1)  # [1, 2, 3, 4, 5]

list2 = [1, 2, 3]
list2 = list2 + [4, 5]  # 创建新列表
print(list2)  # [1, 2, 3, 4, 5]

# 对于不可变对象（如元组），id会改变
t = (1, 2, 3)
print(id(t))
t += (4, 5)  # 创建新元组
print(id(t))  # 不同的id

# 示例4：海象运算符 :=（Python 3.8+）
# 在表达式中赋值
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 传统方式
filtered = []
for n in numbers:
    square = n ** 2
    if square > 25:
        filtered.append(square)

# 使用海象运算符
filtered = [square for n in numbers if (square := n ** 2) > 25]
print(filtered)  # [36, 49, 64, 81, 100]

# while循环中的应用
# 传统方式
line = input("输入文本: ")
while line != "quit":
    print(f"你说: {line}")
    line = input("输入文本: ")

# 使用海象运算符
while (line := input("输入文本: ")) != "quit":
    print(f"你说: {line}")
```

### 2.3.5 成员运算符

```python
# 示例1：in运算符
# 列表
fruits = ["apple", "banana", "cherry"]
print("apple" in fruits)      # True
print("grape" in fruits)      # False

# 字符串
text = "Python is awesome"
print("Python" in text)       # True
print("Java" in text)         # False

# 字典（检查键）
person = {"name": "Alice", "age": 25}
print("name" in person)       # True
print("Alice" in person)      # False（Alice是值，不是键）
print("Alice" in person.values())  # True

# 集合
numbers = {1, 2, 3, 4, 5}
print(3 in numbers)           # True

# 示例2：not in运算符
print("grape" not in fruits)  # True
print("Python" not in text)   # False

# 示例3：实际应用
# 验证输入
valid_choices = ["yes", "no", "maybe"]
user_input = input("请选择(yes/no/maybe): ")

if user_input in valid_choices:
    print(f"你选择了: {user_input}")
else:
    print("无效选择")

# 过滤黑名单
blacklist = ["spam", "ads", "scam"]
message = "This is a spam message"

if any(word in message.lower() for word in blacklist):
    print("包含违禁词")

# 示例4：性能对比
# in在集合中查找比列表快得多
# 列表：O(n)
# 集合：O(1)

# ❌ 慢（列表）
large_list = list(range(100000))
print(99999 in large_list)  # 需要遍历

# ✅ 快（集合）
large_set = set(range(100000))
print(99999 in large_set)  # 几乎瞬间
```

### 2.3.6 身份运算符

```python
# 示例1：is运算符
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)       # True（同一对象）
print(a is c)       # False（不同对象）
print(a == c)       # True（值相同）

print(id(a))        # 查看内存地址
print(id(b))        # 与a相同
print(id(c))        # 不同的地址

# 示例2：is not运算符
print(a is not c)   # True

# 示例3：None的比较
value = None

# ✅ 正确：使用is
if value is None:
    print("值为None")

# ❌ 不推荐：使用==
if value == None:
    print("值为None")

# 示例4：小整数缓存
# Python缓存了-5到256的整数
x = 256
y = 256
print(x is y)  # True

x = 257
y = 257
print(x is y)  # False（可能，取决于实现）

# 示例5：字符串驻留
# 短字符串会被驻留
s1 = "hello"
s2 = "hello"
print(s1 is s2)  # True

# 长字符串或包含特殊字符可能不驻留
s1 = "hello world with many words"
s2 = "hello world with many words"
print(s1 is s2)  # 可能是False

# 示例6：常见陷阱
# ❌ 错误：使用is比较值
a = 1000
b = 1000
if a is b:  # 不要这样做！
    print("相等")

# ✅ 正确：使用==比较值
if a == b:
    print("相等")

# is只应该用于：
# 1. None检查
# 2. 单例对象检查
# 3. 检查是否是同一个对象实例
```

### 2.3.7 位运算符（了解即可）

```python
# 示例1：按位与（&）
a = 10   # 二进制：1010
b = 4    # 二进制：0100
print(a & b)   # 0（二进制：0000）

# 示例2：按位或（|）
print(a | b)   # 14（二进制：1110）

# 示例3：按位异或（^）
print(a ^ b)   # 14（二进制：1110）

# 示例4：按位取反（~）
print(~a)      # -11

# 示例5：左移（<<）
print(a << 1)  # 20（乘以2）
print(a << 2)  # 40（乘以4）

# 示例6：右移（>>）
print(a >> 1)  # 5（除以2）
print(a >> 2)  # 2（除以4）

# 实际应用：权限系统
READ = 1    # 0001
WRITE = 2   # 0010
EXECUTE = 4 # 0100

# 组合权限
permission = READ | WRITE  # 0011
print(permission)  # 3

# 检查权限
if permission & READ:
    print("有读权限")

if permission & EXECUTE:
    print("有执行权限")
else:
    print("无执行权限")
```

### 2.3.8 运算符优先级

```python
# 运算符优先级（从高到低）：
# 1. **（幂运算）
# 2. ~, +x, -x（按位取反、正负号）
# 3. *, /, //, %（乘、除、整除、取模）
# 4. +, -（加、减）
# 5. <<, >>（位移）
# 6. &（按位与）
# 7. ^（按位异或）
# 8. |（按位或）
# 9. ==, !=, >, >=, <, <=, is, is not, in, not in（比较）
# 10. not（逻辑非）
# 11. and（逻辑与）
# 12. or（逻辑或）

# 示例
result = 2 + 3 * 4      # 14（先乘后加）
result = (2 + 3) * 4    # 20（括号优先）

result = 2 ** 3 ** 2    # 512（2 ** (3 ** 2)）
result = (2 ** 3) ** 2  # 64

# ✅ 使用括号提高可读性
# ❌ 难以阅读
if age > 18 and has_license or is_admin and not is_banned:
    pass

# ✅ 更清晰
if (age > 18 and has_license) or (is_admin and not is_banned):
    pass

# 或拆分成变量
is_adult_driver = age > 18 and has_license
is_valid_admin = is_admin and not is_banned
if is_adult_driver or is_valid_admin:
    pass
```

**💡 运算符核心要点**
- ✅ `/`总返回浮点数，`//`是整除
- ✅ `==`比较值，`is`比较身份
- ✅ 链式比较让代码更简洁
- ✅ 利用短路求值提高性能
- ⚠️ 复杂表达式应使用括号或拆分

---

## 2.4 输入与输出

程序需要与用户交互，这就需要输入输出功能。

### 2.4.1 输入：input()函数

```python
# 示例1：基本输入
name = input("请输入你的名字: ")
print(f"你好, {name}!")

# ⚠️ 注意：input()总是返回字符串
age = input("请输入年龄: ")  # 输入"25"
print(type(age))  # <class 'str'>

# 示例2：类型转换
# 字符串 → 整数
age_str = input("请输入年龄: ")
age = int(age_str)
print(f"明年你{age + 1}岁")

# 简化写法
age = int(input("请输入年龄: "))

# 示例3：输入验证
# ❌ 不安全
# age = int(input("请输入年龄: "))  # 输入abc会报错

# ✅ 安全：异常处理
while True:
    try:
        age = int(input("请输入年龄: "))
        if 0 < age < 150:
            break
        else:
            print("年龄必须在1到149之间")
    except ValueError:
        print("请输入有效的数字")

print(f"你的年龄是{age}")

# 示例4：多个输入
# 一次输入一个
name = input("请输入姓名: ")
age = int(input("请输入年龄: "))
city = input("请输入城市: ")

# 一次输入多个（空格分隔）
print("请输入姓名、年龄、城市（空格分隔）：")
name, age, city = input().split()
age = int(age)

# 示例5：输入数字列表
# 用户输入：1 2 3 4 5
numbers_str = input("请输入数字（空格分隔）: ")
numbers = [int(x) for x in numbers_str.split()]
print(numbers)  # [1, 2, 3, 4, 5]

# 示例6：密码输入（隐藏显示）
import getpass
password = getpass.getpass("请输入密码: ")
print("密码已接收")

# 示例7：空输入处理
user_input = input("请输入姓名（直接回车使用默认）: ")
name = user_input if user_input else "Guest"
# 或使用or
name = user_input or "Guest"
print(f"欢迎，{name}！")
```

### 2.4.2 输出：print()函数

```python
# 示例1：基本输出
print("Hello, World!")
print(42)
print(3.14)
print([1, 2, 3])

# 示例2：多个参数
name = "Alice"
age = 25
print("姓名:", name, "年龄:", age)
# 输出：姓名: Alice 年龄: 25

# 示例3：sep参数（分隔符）
print("Python", "Java", "C++")
# 输出：Python Java C++（默认空格分隔）

print("Python", "Java", "C++", sep=", ")
# 输出：Python, Java, C++

print("2025", "11", "02", sep="-")
# 输出：2025-11-02

print("Hello", "World", sep="")
# 输出：HelloWorld

# 示例4：end参数（结尾字符）
# 默认end="\n"（换行）
print("第一行")
print("第二行")
# 输出：
# 第一行
# 第二行

# 自定义end
print("第一行", end=" ")
print("第二行")
# 输出：第一行 第二行

# 进度条效果
import time
for i in range(10):
    print(".", end="", flush=True)
    time.sleep(0.1)
print()  # 最后换行

# 示例5：file参数（输出到文件）
# 输出到文件
with open("output.txt", "w") as f:
    print("这行文本会写入文件", file=f)
    print("第二行", file=f)

# 示例6：格式化输出
# 方法1：f-字符串（推荐）
name = "Alice"
age = 25
print(f"我叫{name}，今年{age}岁")

# 方法2：format()
print("我叫{}，今年{}岁".format(name, age))

# 方法3：%格式化（旧式）
print("我叫%s，今年%d岁" % (name, age))

# 示例7：格式化规格
pi = 3.14159

# 保留小数位数
print(f"{pi:.2f}")      # 3.14
print(f"{pi:.4f}")      # 3.1416

# 对齐
name = "Python"
print(f"{name:>20}")    # 右对齐，宽度20
print(f"{name:<20}")    # 左对齐
print(f"{name:^20}")    # 居中
print(f"{name:*^20}")   # 居中，填充*

# 千分位分隔符
num = 1000000
print(f"{num:,}")       # 1,000,000
print(f"{num:_}")       # 1_000_000

# 百分比
ratio = 0.856
print(f"{ratio:.2%}")   # 85.60%

# 示例8：彩色输出（ANSI转义序列）
# 颜色代码
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

print(f"{RED}这是红色文本{RESET}")
print(f"{GREEN}这是绿色文本{RESET}")
print(f"{YELLOW}警告信息{RESET}")

# 示例9：打印特殊字符
# 转义字符
print("第一行\n第二行")      # 换行
print("姓名\t年龄")          # 制表符
print("引号：\"Hello\"")     # 引号
print("反斜杠：\\")          # 反斜杠

# Unicode字符
print("\u2764")  # ❤
print("\u2600")  # ☀
print("\U0001F600")  # 😀

# 示例10：调试输出
# 变量名和值
name = "Alice"
age = 25
# f-字符串的=（Python 3.8+）
print(f"{name=}, {age=}")
# 输出：name='Alice', age=25

# 示例11：打印到标准错误
import sys
print("普通输出", file=sys.stdout)  # 标准输出
print("错误信息", file=sys.stderr)  # 标准错误

# 示例12：禁用print
# 有时需要临时禁用所有print
import os
import sys

# 重定向到/dev/null
# sys.stdout = open(os.devnull, 'w')
# print("这不会显示")
# sys.stdout = sys.__stdout__  # 恢复
# print("这会显示")
```

**💡 输入输出核心要点**
- ✅ `input()`总返回字符串，需要转换类型
- ✅ 输入验证很重要，使用try-except
- ✅ `print()`的sep和end参数很有用
- ✅ f-字符串是最方便的格式化方式
- ✅ 调试时善用`print(f"{variable=}")`

---

## 2.5 常见陷阱与最佳实践

### 陷阱1：可变默认参数 ⚠️

**问题：**使用可变对象作为函数默认参数时，所有调用共享同一个对象。

```python
# ❌ 错误示例
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("apple"))   # ['apple']
print(add_item("banana"))  # ['apple', 'banana'] - 意外！
print(add_item("cherry"))  # ['apple', 'banana', 'cherry']

# 原因：默认参数在函数定义时创建，只创建一次

# ✅ 正确做法
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("apple"))   # ['apple']
print(add_item("banana"))  # ['banana'] - 符合预期
```

### 陷阱2：浅拷贝 vs 深拷贝

```python
import copy

# 浅拷贝：只复制第一层
original = [[1, 2], [3, 4]]
shallow = original.copy()
shallow[0].append(3)
print(original)  # [[1, 2, 3], [3, 4]] - 被修改了！

# 深拷贝：递归复制所有层次
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)
deep[0].append(3)
print(original)  # [[1, 2], [3, 4]] - 不受影响
```

### 陷阱3：覆盖内置名称

```python
# ❌ 覆盖内置函数
list = [1, 2, 3]
# list(range(5))  # TypeError: 'list' object is not callable

# ✅ 使用不同名称
numbers_list = [1, 2, 3]

# 常见需要避免的：
# list, dict, set, str, int, float, bool
# input, print, len, min, max, sum, all, any
```

### 陷阱4：迭代时修改列表

```python
# ❌ 错误
numbers = [1, 2, 3, 4, 5, 6]
for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        # del numbers[i]  # IndexError

# ✅ 正确做法1：列表推导式
numbers = [1, 2, 3, 4, 5, 6]
numbers = [n for n in numbers if n % 2 != 0]

# ✅ 正确做法2：遍历副本
numbers = [1, 2, 3, 4, 5, 6]
for n in numbers[:]:
    if n % 2 == 0:
        numbers.remove(n)
```

### 陷阱5：浮点数精度

```python
# ❌ 问题
print(0.1 + 0.2 == 0.3)  # False

# ✅ 解决方案1：Decimal
from decimal import Decimal
result = Decimal('0.1') + Decimal('0.2')
print(result == Decimal('0.3'))  # True

# ✅ 解决方案2：math.isclose()
import math
print(math.isclose(0.1 + 0.2, 0.3))  # True
```

### 陷阱6：== vs is

```python
# ❌ 错误：使用is比较值
a = 1000
b = 1000
if a is b:  # 可能是False
    print("相等")

# ✅ 正确：使用==比较值
if a == b:  # True
    print("相等")

# is只用于None、True、False
if value is None:
    print("值为None")
```

### 陷阱7：作用域混淆

```python
count = 0

def increment():
    # count += 1  # ❌ UnboundLocalError
    global count  # ✅ 需要global关键字
    count += 1
```

### 陷阱8：字符串拼接性能

```python
# ❌ 低效
result = ""
for i in range(10000):
    result += str(i)

# ✅ 高效
result = "".join(str(i) for i in range(10000))
```

---

## 2.6 好代码 vs 坏代码对比

### 对比1：变量命名

```python
# ❌ 坏代码
a = 25
x = "John"
temp = 98.6
data = [1, 2, 3]

# ✅ 好代码
student_age = 25
student_name = "John"
body_temperature_fahrenheit = 98.6
test_scores = [1, 2, 3]
```

### 对比2：魔法数字

```python
# ❌ 坏代码
if age >= 18:
    discount = price * 0.85

# ✅ 好代码
ADULT_AGE = 18
STUDENT_DISCOUNT = 0.85

if age >= ADULT_AGE:
    discount = price * STUDENT_DISCOUNT
```

### 对比3：条件判断

```python
# ❌ 坏代码：多余的比较
if is_active == True:
    print("激活")

if items != []:
    print("有数据")

# ✅ 好代码：简洁的判断
if is_active:
    print("激活")

if items:
    print("有数据")
```

### 对比4：字符串拼接

```python
# ❌ 坏代码：使用+拼接
name = "Alice"
age = 25
city = "Beijing"
message = "My name is " + name + ", I'm " + str(age) + " years old, from " + city

# ✅ 好代码：使用f-字符串
message = f"My name is {name}, I'm {age} years old, from {city}"
```

### 对比5：列表操作

```python
# ❌ 坏代码：手动索引
numbers = [1, 2, 3, 4, 5]
result = []
for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        result.append(numbers[i] * 2)

# ✅ 好代码：列表推导式
numbers = [1, 2, 3, 4, 5]
result = [n * 2 for n in numbers if n % 2 == 0]
```

### 对比6：默认值处理

```python
# ❌ 坏代码
def greet(name):
    if name is None:
        name = "Guest"
    return f"Hello, {name}!"

# ✅ 好代码
def greet(name="Guest"):
    return f"Hello, {name}!"

# 或者使用or运算符
def greet(name=None):
    name = name or "Guest"
    return f"Hello, {name}!"
```

### 对比7：异常处理

```python
# ❌ 坏代码：忽略异常
try:
    age = int(input("输入年龄: "))
except:
    pass  # 什么都不做

# ✅ 好代码：具体异常处理
try:
    age = int(input("输入年龄: "))
except ValueError:
    print("请输入有效的数字")
    age = 0
```

### 对比8：函数返回

```python
# ❌ 坏代码：不必要的else
def is_adult(age):
    if age >= 18:
        return True
    else:
        return False

# ✅ 好代码：直接返回布尔值
def is_adult(age):
    return age >= 18
```

### 对比9：循环遍历

```python
# ❌ 坏代码：使用索引遍历
fruits = ["apple", "banana", "cherry"]
for i in range(len(fruits)):
    print(fruits[i])

# ✅ 好代码：直接遍历
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# 如果需要索引
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")
```

### 对比10：检查空值

```python
# ❌ 坏代码
if len(items) == 0:
    print("列表为空")

if name == "":
    print("名字为空")

# ✅ 好代码
if not items:
    print("列表为空")

if not name:
    print("名字为空")
```

---

### 陷阱9：整除的向下取整

```python
# ⚠️ Python的整除是向下取整，不是截断
print(7 // 2)    # 3
print(-7 // 2)   # -4（不是-3！）

# 如果需要向零截断
import math
print(math.trunc(-7 / 2))  # -3

# ✅ 理解向下取整的含义
# 向下取整：总是朝负无穷方向
# 7 // 2 = 3.5向下 = 3
# -7 // 2 = -3.5向下 = -4
```

### 陷阱10：字典的键必须是不可变的

```python
# ❌ 错误：使用列表作为键
# my_dict = {[1, 2]: "value"}  # TypeError: unhashable type: 'list'

# ✅ 正确：使用不可变类型
my_dict = {(1, 2): "value"}  # 元组可以作为键
my_dict = {"1,2": "value"}   # 字符串可以作为键
my_dict = {1: "value"}       # 数字可以作为键

# 可以作为键的类型：int, float, str, tuple, frozenset
# 不能作为键的类型：list, dict, set
```

### 陷阱11：链式比较的陷阱

```python
# ⚠️ 看起来对，实际错
a = 5
# if 1 < a > 3:  # 这不是"a大于1或a大于3"！
#     pass

# 正确理解
# 1 < a > 3 等价于 (1 < a) and (a > 3)
# 所以 a=5 时：(1 < 5) and (5 > 3) = True and True = True

# ❌ 常见错误理解
x = 2
if 1 < x > 3:  # 想表达"x在1和3之外"
    print("错误！")  # 不会执行，因为2不满足 x > 3

# ✅ 正确写法
if x < 1 or x > 3:
    print("x在1和3之外")
```

### 陷阱12：整数除法的类型变化

```python
# Python 3 中除法总是返回浮点数
result = 10 / 5
print(result)        # 2.0（不是2）
print(type(result))  # <class 'float'>

# 这可能导致问题
numbers = [1, 2, 3, 4, 5]
middle = 10 / 2  # 5.0
# print(numbers[middle])  # TypeError: list indices must be integers

# ✅ 使用整除
middle = 10 // 2  # 5
print(numbers[middle])  # 正常工作

# 或者显式转换
middle = int(10 / 2)
```

### 陷阱13：input()返回字符串

```python
# ❌ 常见错误
age = input("请输入年龄: ")  # 用户输入 "25"
# if age > 18:  # TypeError: '>' not supported between str and int

# ✅ 正确做法：类型转换
age = int(input("请输入年龄: "))
if age > 18:
    print("成年人")

# 或者先验证
age_str = input("请输入年龄: ")
if age_str.isdigit():
    age = int(age_str)
    if age > 18:
        print("成年人")
else:
    print("请输入有效的数字")
```

**💡 陷阱总结**
1. ⚠️ 可变默认参数陷阱
2. ⚠️ 浅拷贝 vs 深拷贝
3. ⚠️ 覆盖内置名称
4. ⚠️ 迭代时修改列表
5. ⚠️ 浮点数精度问题
6. ⚠️ == vs is 的混淆
7. ⚠️ 作用域混淆
8. ⚠️ 字符串拼接性能
9. ⚠️ 整除的向下取整
10. ⚠️ 字典键的可变性
11. ⚠️ 链式比较的误解
12. ⚠️ 整数除法类型变化
13. ⚠️ input()返回字符串

---

## 2.7 本章练习题

### 基础练习（1-8题）

**练习1：变量交换**
```python
# 任务：不使用临时变量，交换两个变量的值
a = 10
b = 20
# 在这里编写代码
# 预期结果：a=20, b=10
```

<details>
<summary>💡 提示</summary>
使用Python的多重赋值特性
</details>

<details>
<summary>✅ 参考答案</summary>

```python
a = 10
b = 20
a, b = b, a
print(f"a={a}, b={b}")  # a=20, b=10
```
</details>

---

**练习2：数据类型识别**
```python
# 任务：判断以下值的数据类型
values = [42, 3.14, "Hello", True, [1, 2, 3], None]
# 打印每个值及其类型
```

<details>
<summary>✅ 参考答案</summary>

```python
values = [42, 3.14, "Hello", True, [1, 2, 3], None]
for value in values:
    print(f"{value} 是 {type(value)}")

# 输出：
# 42 是 <class 'int'>
# 3.14 是 <class 'float'>
# Hello 是 <class 'str'>
# True 是 <class 'bool'>
# [1, 2, 3] 是 <class 'list'>
# None 是 <class 'NoneType'>
```
</details>

---

**练习3：温度转换**
```python
# 任务：编写程序，将摄氏温度转换为华氏温度
# 公式：F = C × 9/5 + 32
# 要求：使用input()接收用户输入
```

<details>
<summary>✅ 参考答案</summary>

```python
celsius = float(input("请输入摄氏温度: "))
fahrenheit = celsius * 9/5 + 32
print(f"{celsius}°C = {fahrenheit:.2f}°F")

# 示例运行：
# 请输入摄氏温度: 25
# 25.0°C = 77.00°F
```
</details>

---

**练习4：奇偶判断**
```python
# 任务：判断用户输入的数字是奇数还是偶数
# 要求：使用取模运算符
```

<details>
<summary>✅ 参考答案</summary>

```python
number = int(input("请输入一个整数: "))
if number % 2 == 0:
    print(f"{number}是偶数")
else:
    print(f"{number}是奇数")
```
</details>

---

**练习5：字符串操作**
```python
# 任务：给定一个字符串，完成以下操作
# 1. 转换为大写
# 2. 转换为小写
# 3. 统计字符个数
# 4. 反转字符串

text = "Python Programming"
```

<details>
<summary>✅ 参考答案</summary>

```python
text = "Python Programming"

# 1. 大写
print(f"大写: {text.upper()}")

# 2. 小写
print(f"小写: {text.lower()}")

# 3. 字符个数
print(f"字符数: {len(text)}")

# 4. 反转
print(f"反转: {text[::-1]}")

# 输出：
# 大写: PYTHON PROGRAMMING
# 小写: python programming
# 字符数: 18
# 反转: gnimmargorP nohtyP
```
</details>

---

**练习6：列表操作**
```python
# 任务：创建一个列表，包含1到10的所有数字
# 然后筛选出所有偶数，并计算它们的和
```

<details>
<summary>✅ 参考答案</summary>

```python
# 方法1：传统方式
numbers = list(range(1, 11))
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

total = sum(even_numbers)
print(f"偶数: {even_numbers}")
print(f"总和: {total}")

# 方法2：列表推导式（更简洁）
numbers = list(range(1, 11))
even_numbers = [n for n in numbers if n % 2 == 0]
total = sum(even_numbers)
print(f"偶数: {even_numbers}")
print(f"总和: {total}")

# 输出：
# 偶数: [2, 4, 6, 8, 10]
# 总和: 30
```
</details>

---

**练习7：布尔逻辑**
```python
# 任务：判断一个年份是否是闰年
# 规则：
# 1. 能被4整除但不能被100整除
# 2. 或者能被400整除
# 例如：2000是闰年，1900不是，2024是

year = 2024
```

<details>
<summary>✅ 参考答案</summary>

```python
year = int(input("请输入年份: "))

# 方法1：清晰的逻辑
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year}是闰年")
else:
    print(f"{year}不是闰年")

# 方法2：使用函数
def is_leap_year(year):
    """判断是否是闰年"""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

year = 2024
print(f"{year}是闰年" if is_leap_year(year) else f"{year}不是闰年")
```
</details>

---

**练习8：格式化输出**
```python
# 任务：创建一个学生信息表格
# 姓名、年龄、成绩，要求对齐显示

students = [
    ("Alice", 20, 95.5),
    ("Bob", 22, 87.3),
    ("Charlie", 21, 92.0)
]
```

<details>
<summary>✅ 参考答案</summary>

```python
students = [
    ("Alice", 20, 95.5),
    ("Bob", 22, 87.3),
    ("Charlie", 21, 92.0)
]

# 打印表头
print(f"{'姓名':<10} {'年龄':<5} {'成绩':<6}")
print("-" * 25)

# 打印数据
for name, age, score in students:
    print(f"{name:<10} {age:<5} {score:<6.1f}")

# 输出：
# 姓名         年龄    成绩
# -------------------------
# Alice      20    95.5
# Bob        22    87.3
# Charlie    21    92.0
```
</details>

---

### 进阶练习（9-15题）

**练习9：回文检查**
```python
# 任务：判断一个字符串是否是回文
# 回文：正读反读都一样，如"level"、"A man a plan a canal Panama"
# 要求：忽略空格和大小写
```

<details>
<summary>✅ 参考答案</summary>

```python
def is_palindrome(text):
    """检查是否是回文"""
    # 转换为小写并移除空格
    cleaned = text.lower().replace(" ", "")
    # 比较原字符串和反转字符串
    return cleaned == cleaned[::-1]

# 测试
test_cases = [
    "level",
    "Hello",
    "A man a plan a canal Panama",
    "race car",
    "Python"
]

for text in test_cases:
    result = "是" if is_palindrome(text) else "不是"
    print(f"'{text}' {result}回文")

# 输出：
# 'level' 是回文
# 'Hello' 不是回文
# 'A man a plan a canal Panama' 是回文
# 'race car' 是回文
# 'Python' 不是回文
```
</details>

---

**练习10：数字金字塔**
```python
# 任务：打印数字金字塔
# 输入：层数n=5
# 输出：
#     1
#    121
#   12321
#  1234321
# 123454321
```

<details>
<summary>✅ 参考答案</summary>

```python
def print_number_pyramid(n):
    """打印数字金字塔"""
    for i in range(1, n + 1):
        # 打印前导空格
        print(" " * (n - i), end="")
        
        # 打印递增数字
        for j in range(1, i + 1):
            print(j, end="")
        
        # 打印递减数字
        for j in range(i - 1, 0, -1):
            print(j, end="")
        
        print()  # 换行

# 测试
print_number_pyramid(5)
```
</details>

---

**练习11：统计字符频率**
```python
# 任务：统计字符串中每个字符出现的次数
# 输入："hello world"
# 输出：{'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
# 要求：忽略空格
```

<details>
<summary>✅ 参考答案</summary>

```python
def count_characters(text):
    """统计字符频率"""
    char_count = {}
    for char in text:
        if char != " ":  # 忽略空格
            char_count[char] = char_count.get(char, 0) + 1
    return char_count

# 测试
text = "hello world"
result = count_characters(text)
print(result)

# 使用Counter（更简洁）
from collections import Counter
text = "hello world"
result = Counter(text.replace(" ", ""))
print(dict(result))

# 输出：
# {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}
```
</details>

---

**练习12：数字猜谜游戏**
```python
# 任务：实现一个简单的猜数字游戏
# 1. 程序随机生成1-100之间的数字
# 2. 用户猜数字
# 3. 给出"太大"、"太小"或"正确"的提示
# 4. 统计猜测次数
```

<details>
<summary>✅ 参考答案</summary>

```python
import random

def guess_number_game():
    """猜数字游戏"""
    # 生成1-100的随机数
    target = random.randint(1, 100)
    attempts = 0
    
    print("欢迎来到猜数字游戏！")
    print("我已经想好了一个1-100之间的数字。")
    
    while True:
        try:
            guess = int(input("请输入你的猜测: "))
            attempts += 1
            
            if guess < target:
                print("太小了！再试一次。")
            elif guess > target:
                print("太大了！再试一次。")
            else:
                print(f"恭喜！你猜对了！数字是{target}")
                print(f"你总共猜了{attempts}次。")
                break
        except ValueError:
            print("请输入有效的数字！")

# 运行游戏
# guess_number_game()
```
</details>

---

**练习13：列表去重**
```python
# 任务：从列表中移除重复元素，保持原有顺序
# 输入：[1, 2, 2, 3, 4, 3, 5, 1]
# 输出：[1, 2, 3, 4, 5]
# 要求：不使用set()（因为set会改变顺序）
```

<details>
<summary>✅ 参考答案</summary>

```python
def remove_duplicates(lst):
    """移除重复元素，保持顺序"""
    result = []
    seen = set()
    
    for item in lst:
        if item not in seen:
            result.append(item)
            seen.add(item)
    
    return result

# 测试
numbers = [1, 2, 2, 3, 4, 3, 5, 1]
unique = remove_duplicates(numbers)
print(f"原列表: {numbers}")
print(f"去重后: {unique}")

# 输出：
# 原列表: [1, 2, 2, 3, 4, 3, 5, 1]
# 去重后: [1, 2, 3, 4, 5]
```
</details>

---

**练习14：计算器**
```python
# 任务：实现一个简单的命令行计算器
# 要求：
# 1. 支持加减乘除
# 2. 持续运行，直到用户输入"quit"
# 3. 处理除零错误和无效输入
```

<details>
<summary>✅ 参考答案</summary>

```python
def calculator():
    """简单计算器"""
    print("欢迎使用计算器！")
    print("支持的运算：+, -, *, /")
    print("输入'quit'退出")
    
    while True:
        expression = input("\n请输入表达式（例如：5 + 3）: ")
        
        if expression.lower() == "quit":
            print("再见！")
            break
        
        try:
            # 分割表达式
            parts = expression.split()
            if len(parts) != 3:
                print("错误：格式应为 '数字 运算符 数字'")
                continue
            
            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])
            
            # 执行运算
            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("错误：除数不能为0")
                    continue
                result = num1 / num2
            else:
                print(f"错误：不支持的运算符'{operator}'")
                continue
            
            print(f"结果：{result}")
        
        except ValueError:
            print("错误：请输入有效的数字")
        except Exception as e:
            print(f"错误：{e}")

# 运行计算器
# calculator()
```
</details>

---

**练习15：找出最大连续子数组和**
```python
# 任务：找出数组中和最大的连续子数组
# 输入：[-2, 1, -3, 4, -1, 2, 1, -5, 4]
# 输出：6（子数组[4, -1, 2, 1]的和）
# 提示：使用Kadane算法
```

<details>
<summary>✅ 参考答案</summary>

```python
def max_subarray_sum(nums):
    """找出最大连续子数组和（Kadane算法）"""
    if not nums:
        return 0
    
    max_sum = current_sum = nums[0]
    start = end = temp_start = 0
    
    for i in range(1, len(nums)):
        # 如果当前和小于0，重新开始
        if current_sum < 0:
            current_sum = nums[i]
            temp_start = i
        else:
            current_sum += nums[i]
        
        # 更新最大和
        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i
    
    print(f"最大子数组: {nums[start:end+1]}")
    return max_sum

# 测试
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
result = max_subarray_sum(nums)
print(f"最大和: {result}")

# 输出：
# 最大子数组: [4, -1, 2, 1]
# 最大和: 6
```
</details>

---

### 挑战练习（16-20题）

**练习16：罗马数字转换**
```python
# 任务：将整数转换为罗马数字
# 规则：I=1, V=5, X=10, L=50, C=100, D=500, M=1000
# 输入：1994
# 输出："MCMXCIV"
```

<details>
<summary>✅ 参考答案</summary>

```python
def int_to_roman(num):
    """整数转罗马数字"""
    # 值和符号的映射（从大到小）
    values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    
    result = ""
    for i in range(len(values)):
        count = num // values[i]
        if count:
            result += symbols[i] * count
            num -= values[i] * count
    
    return result

# 测试
test_numbers = [3, 4, 9, 58, 1994, 3999]
for num in test_numbers:
    print(f"{num} = {int_to_roman(num)}")

# 输出：
# 3 = III
# 4 = IV
# 9 = IX
# 58 = LVIII
# 1994 = MCMXCIV
# 3999 = MMMCMXCIX
```
</details>

---

**练习17：单词统计**
```python
# 任务：统计文本中每个单词出现的次数
# 要求：
# 1. 忽略大小写
# 2. 移除标点符号
# 3. 按频率降序排列
# 输入："Hello, world! Hello Python. Python is awesome."
```

<details>
<summary>✅ 参考答案</summary>

```python
import string
from collections import Counter

def word_frequency(text):
    """统计单词频率"""
    # 转小写
    text = text.lower()
    
    # 移除标点符号
    text = text.translate(str.maketrans("", "", string.punctuation))
    
    # 分割单词
    words = text.split()
    
    # 统计频率
    word_count = Counter(words)
    
    # 按频率排序
    sorted_words = word_count.most_common()
    
    return sorted_words

# 测试
text = "Hello, world! Hello Python. Python is awesome."
result = word_frequency(text)

print("单词频率统计：")
for word, count in result:
    print(f"{word}: {count}")

# 输出：
# 单词频率统计：
# hello: 2
# python: 2
# world: 1
# is: 1
# awesome: 1
```
</details>

---

**练习18：二分查找**
```python
# 任务：实现二分查找算法
# 输入：有序列表 [1, 3, 5, 7, 9, 11, 13, 15]，目标值 7
# 输出：索引 3
# 如果未找到，返回 -1
```

<details>
<summary>✅ 参考答案</summary>

```python
def binary_search(arr, target):
    """二分查找"""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

# 测试
numbers = [1, 3, 5, 7, 9, 11, 13, 15]
test_values = [7, 11, 2, 16]

for value in test_values:
    index = binary_search(numbers, value)
    if index != -1:
        print(f"找到{value}，索引为{index}")
    else:
        print(f"未找到{value}")

# 输出：
# 找到7，索引为3
# 找到11，索引为5
# 未找到2
# 未找到16
```
</details>

---

**练习19：矩阵转置**
```python
# 任务：实现矩阵转置
# 输入：
# [[1, 2, 3],
#  [4, 5, 6],
#  [7, 8, 9]]
# 输出：
# [[1, 4, 7],
#  [2, 5, 8],
#  [3, 6, 9]]
```

<details>
<summary>✅ 参考答案</summary>

```python
def transpose_matrix(matrix):
    """矩阵转置"""
    # 方法1：列表推导式
    rows = len(matrix)
    cols = len(matrix[0])
    
    transposed = [[matrix[r][c] for r in range(rows)] for c in range(cols)]
    return transposed

# 方法2：使用zip
def transpose_matrix_zip(matrix):
    """使用zip实现转置"""
    return [list(row) for row in zip(*matrix)]

# 测试
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("原矩阵：")
for row in matrix:
    print(row)

print("\n转置后：")
transposed = transpose_matrix(matrix)
for row in transposed:
    print(row)

# 输出：
# 原矩阵：
# [1, 2, 3]
# [4, 5, 6]
# [7, 8, 9]
# 
# 转置后：
# [1, 4, 7]
# [2, 5, 8]
# [3, 6, 9]
```
</details>

---

**练习20：文本处理综合**
```python
# 任务：实现一个文本分析工具，包含以下功能：
# 1. 统计总字符数（包括空格）
# 2. 统计单词数
# 3. 统计句子数（以.!?结尾）
# 4. 找出最长的单词
# 5. 计算平均单词长度

text = """Python is a high-level programming language. 
It is widely used for web development, data analysis, and machine learning. 
Python's syntax is clear and readable!"""
```

<details>
<summary>✅ 参考答案</summary>

```python
import string
import re

def analyze_text(text):
    """文本分析工具"""
    # 1. 总字符数
    total_chars = len(text)
    
    # 2. 单词数
    # 移除标点符号，分割单词
    words = re.findall(r'\b\w+\b', text.lower())
    word_count = len(words)
    
    # 3. 句子数
    sentences = re.split(r'[.!?]+', text)
    # 过滤空字符串
    sentences = [s.strip() for s in sentences if s.strip()]
    sentence_count = len(sentences)
    
    # 4. 最长的单词
    longest_word = max(words, key=len)
    
    # 5. 平均单词长度
    avg_word_length = sum(len(word) for word in words) / word_count if word_count > 0 else 0
    
    # 打印结果
    print("="*50)
    print("文本分析结果")
    print("="*50)
    print(f"总字符数: {total_chars}")
    print(f"单词数: {word_count}")
    print(f"句子数: {sentence_count}")
    print(f"最长的单词: '{longest_word}' ({len(longest_word)}个字母)")
    print(f"平均单词长度: {avg_word_length:.2f}")
    print("="*50)
    
    # 返回结果字典
    return {
        "total_chars": total_chars,
        "word_count": word_count,
        "sentence_count": sentence_count,
        "longest_word": longest_word,
        "avg_word_length": avg_word_length
    }

# 测试
text = """Python is a high-level programming language. 
It is widely used for web development, data analysis, and machine learning. 
Python's syntax is clear and readable!"""

results = analyze_text(text)

# 输出：
# ==================================================
# 文本分析结果
# ==================================================
# 总字符数: 152
# 单词数: 23
# 句子数: 3
# 最长的单词: 'programming' (11个字母)
# 平均单词长度: 5.65
# ==================================================
```
</details>

---

## 本章小结

恭喜你完成了Python基础语法的学习！让我们回顾一下本章的核心内容：

### 🎯 核心知识点

**1. 变量与赋值**
- ✅ 变量是对象的引用，不是对象本身
- ✅ Python支持多种赋值方式：链式赋值、解包赋值、海象运算符
- ✅ 理解LEGB作用域规则
- ⚠️ 小心可变对象的赋值陷阱

**2. 数据类型**
- ✅ 数值类型：int（无限精度）、float（注意精度）、complex
- ✅ 字符串：不可变、丰富的方法、f-字符串格式化
- ✅ 布尔类型：真值测试、短路求值
- ⚠️ 理解可变与不可变类型的区别

**3. 运算符**
- ✅ 算术：`/`返回float，`//`整除，`%`取模，`**`幂运算
- ✅ 比较：`==`比较值，`is`比较身份，支持链式比较
- ✅ 逻辑：`and`、`or`、`not`，利用短路求值
- ✅ 成员：`in`、`not in`
- ⚠️ 注意运算符优先级

**4. 输入输出**
- ✅ `input()`总返回字符串，需要类型转换
- ✅ `print()`的sep、end、file参数
- ✅ f-字符串是最方便的格式化方式
- ⚠️ 输入验证很重要

### 🚨 13个常见陷阱

1. 可变默认参数
2. 浅拷贝 vs 深拷贝
3. 覆盖内置名称
4. 迭代时修改列表
5. 浮点数精度
6. == vs is
7. 作用域混淆
8. 字符串拼接性能
9. 整除的向下取整
10. 字典键的可变性
11. 链式比较的误解
12. 整数除法类型变化
13. input()返回字符串

### 📚 最佳实践

**代码风格**
- ✅ 使用描述性变量名
- ✅ 遵循PEP 8命名规范
- ✅ 避免魔法数字，使用常量
- ✅ 善用f-字符串和列表推导式

**性能优化**
- ✅ 大量字符串拼接使用`join()`
- ✅ 成员检查优先使用set而非list
- ✅ 避免不必要的类型转换

**代码质量**
- ✅ 输入验证和异常处理
- ✅ 简洁的布尔判断
- ✅ 合理使用注释和文档字符串

### 🎓 学习成果检验

完成本章后，你应该能够：
- ✅ 熟练使用Python的基本数据类型
- ✅ 理解变量的引用机制
- ✅ 正确使用各种运算符
- ✅ 编写清晰、规范的代码
- ✅ 识别并避免常见陷阱
- ✅ 独立完成20道练习题

### 🚀 下一步

掌握了基础语法后，你已经具备了：
- 📝 编写简单Python程序的能力
- 🔍 阅读和理解他人代码的基础
- 🛠️ 调试基本错误的技能

在第3章，我们将学习**控制流**，包括：
- 条件语句（if-elif-else）
- 循环语句（for、while）
- 异常处理（try-except）
- 推导式（列表、字典、集合）

这些知识将让你能够编写更复杂、更强大的程序！

---

## 推荐资源

**官方文档**
- [Python官方教程](https://docs.python.org/zh-cn/3/tutorial/)
- [PEP 8 代码风格指南](https://peps.python.org/pep-0008/)

**在线练习**
- [LeetCode Python题库](https://leetcode.com/)
- [HackerRank Python挑战](https://www.hackerrank.com/domains/python)

**深入阅读**
- 《流畅的Python》- Luciano Ramalho
- 《Python Cookbook》- David Beazley

---

**💪 继续加油！编程能力的提升需要大量练习，不要害怕犯错，每个bug都是学习的机会！**

---

*本章完成于2025年11月2日*  
*下一章预告：第3章 - Python控制流详解*
