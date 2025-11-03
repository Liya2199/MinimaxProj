# 第5章：函数基础与应用

> "任何技术都应该从简单到复杂，函数是将复杂问题分解为简单问题的第一把钥匙。"

---

## 本章导读

在前面的章节中，我们学习了Python的基础语法、数据类型和控制流。现在，你已经可以编写一些简单的程序了。但是，当程序越来越复杂时，你会发现代码变得难以管理和维护。这时候，**函数**就成为了你最好的朋友。

**本章将带你探索：**
- 🎯 函数是什么，为什么它如此重要
- 🛠️ 如何定义和调用函数
- 🎨 6种参数类型的完整用法
- 🔍 变量作用域的LEGB规则
- ⚠️ 可变默认参数的经典陷阱
- 🔐 闭包的神奇特性
- ⚡ Lambda函数的简洁之美
- 🎭 高阶函数的强大能力
- 💡 装饰器的神秘预告（引发好奇）

**学习目标：**
完成本章后，你将能够：
1. ✅ 熟练定义和调用各种类型的函数
2. ✅ 理解并正确使用6种参数类型
3. ✅ 掌握变量作用域规则
4. ✅ 避免常见的函数设计陷阱
5. ✅ 运用函数解决实际问题
6. ✅ 为学习装饰器等高级特性打下基础

**阅读时间：** 约60-90分钟  
**实践时间：** 建议2-3小时

---

## 5.1 函数的本质：从混乱到优雅

### 5.1.1 为什么需要函数？

想象一下，你正在编写一个学生成绩管理程序。如果不使用函数，代码可能是这样的：

```python
# ❌ 不使用函数：代码重复、难以维护
print("=" * 50)
print("欢迎使用成绩管理系统")
print("=" * 50)

# 计算平均分
scores1 = [85, 90, 78, 92, 88]
total1 = 0
for score in scores1:
    total1 += score
average1 = total1 / len(scores1)
print(f"第一组平均分: {average1}")

# ... 50行代码后 ...

# 又要计算平均分
scores2 = [76, 88, 95, 82, 79]
total2 = 0
for score in scores2:
    total2 += score
average2 = total2 / len(scores2)
print(f"第二组平均分: {average2}")

# 再次打印分隔线
print("=" * 50)
print("数据处理完成")
print("=" * 50)
```

问题显而易见：
- 💔 **代码重复**：打印分隔线的代码出现了多次
- 💔 **难以维护**：如果要修改分隔线样式，需要改多处
- 💔 **可读性差**：代码冗长，不知道哪些是核心逻辑
- 💔 **易出错**：重复代码可能不一致

现在，让我们用函数来重构：

```python
# ✅ 使用函数：清晰、简洁、易维护
def print_separator(message):
    """打印带消息的分隔线"""
    print("=" * 50)
    print(message)
    print("=" * 50)

def calculate_average(scores):
    """计算平均分"""
    return sum(scores) / len(scores)

# 使用函数
print_separator("欢迎使用成绩管理系统")

scores1 = [85, 90, 78, 92, 88]
average1 = calculate_average(scores1)
print(f"第一组平均分: {average1}")

scores2 = [76, 88, 95, 82, 79]
average2 = calculate_average(scores2)
print(f"第二组平均分: {average2}")

print_separator("数据处理完成")
```

**改进效果：**
- ✨ 代码减少了约40%
- ✨ 核心逻辑一目了然
- ✨ 修改样式只需改一处
- ✨ 函数名即文档，自解释

### 5.1.2 函数的核心价值

函数的价值远不止"避免重复"那么简单。它带来的是**编程思维的升级**：

**1. 抽象能力：隐藏实现细节**

```python
# 调用者不需要知道如何计算，只需要知道"它能计算"
average = calculate_average([85, 90, 78])
```

**2. 封装能力：将相关代码组织在一起**

```python
def process_student_data(name, scores):
    """处理学生数据的所有逻辑都在这里"""
    average = calculate_average(scores)
    grade = get_grade(average)
    return {
        "name": name,
        "average": average,
        "grade": grade
    }
```

**3. 模块化：将大问题分解为小问题**

```python
# 复杂的程序被分解为多个简单函数
def main():
    data = load_data()           # 加载数据
    processed = process_data(data)  # 处理数据
    save_results(processed)      # 保存结果
```

**4. 可重用性：一次编写，多处使用**

```python
# 同一个函数可以在不同场景使用
print(calculate_average([85, 90, 78]))
print(calculate_average([76, 88, 95, 82]))
print(calculate_average([92, 88, 91, 95, 89]))
```

**5. 可测试性：独立验证每个功能**

```python
# 可以单独测试每个函数
assert calculate_average([10, 20, 30]) == 20
assert calculate_average([0, 100]) == 50
```

**6. 可维护性：修改局部而非整体**

```python
# 升级算法只需修改函数内部
def calculate_average(scores):
    # 新增：过滤掉无效分数
    valid_scores = [s for s in scores if 0 <= s <= 100]
    return sum(valid_scores) / len(valid_scores)
```

### 5.1.3 函数的生活类比

为了更好地理解函数，我们可以将它类比为生活中的场景：

**函数 = 烤箱**
- **输入（参数）**：面团、温度、时间
- **处理过程**：加热烘烤
- **输出（返回值）**：面包

```python
def bake(dough, temperature, time):
    """烤箱函数"""
    # 内部处理过程
    result = f"在{temperature}度烤{time}分钟"
    return f"美味的{dough}面包（{result}）"

bread = bake("全麦", 180, 30)
print(bread)  # 美味的全麦面包（在180度烤30分钟）
```

**函数 = 自动售货机**
- **投币（参数）**：金额
- **按钮（函数名）**：选择商品
- **出货（返回值）**：商品

```python
def vending_machine(money, item_code):
    """自动售货机函数"""
    items = {
        "A1": ("可乐", 3.5),
        "B2": ("薯片", 5.0),
        "C3": ("巧克力", 4.0)
    }
    
    if item_code in items:
        item_name, price = items[item_code]
        if money >= price:
            change = money - price
            return f"这是你的{item_name}，找零{change}元"
    return "购买失败"

result = vending_machine(5, "A1")
print(result)  # 这是你的可乐，找零1.5元
```

---

## 5.2 函数定义与调用：从入门到精通

### 5.2.1 函数的基本结构

Python中定义函数的语法非常简洁：

```python
def function_name(parameters):
    """文档字符串（Docstring）：描述函数功能"""
    # 函数体：具体实现
    # ...
    return result  # 返回值（可选）
```

**语法要点：**
1. `def` 关键字：定义函数
2. `function_name`：函数名（遵循变量命名规则）
3. `(parameters)`：参数列表（可以为空）
4. `:`：冒号不能省略
5. **缩进**：函数体必须缩进（通常4个空格）
6. `return`：返回结果（可选）

### 5.2.2 最简单的函数：无参数、无返回值

```python
def greet():
    """打印问候语"""
    print("Hello, World!")

# 调用函数
greet()  # 输出：Hello, World!
greet()  # 可以多次调用
```

**注意事项：**
- 定义函数只是"告诉Python这个函数长什么样"，不会执行
- 只有调用函数时，函数体内的代码才会执行
- 函数名后的 `()` 不能省略，否则只是引用函数对象

```python
print(greet)    # <function greet at 0x...>（函数对象）
print(greet())  # Hello, World! 然后打印None
```

### 5.2.3 有参数的函数：让函数更灵活

```python
def greet_person(name):
    """打印个性化问候语
    
    参数:
        name (str): 要问候的人的名字
    """
    print(f"Hello, {name}!")

# 调用函数并传入参数
greet_person("Alice")   # Hello, Alice!
greet_person("Bob")     # Hello, Bob!
greet_person("Charlie") # Hello, Charlie!
```

**多个参数：**

```python
def greet_with_time(name, time_of_day):
    """根据时间段打印问候语"""
    print(f"Good {time_of_day}, {name}!")

greet_with_time("Alice", "morning")    # Good morning, Alice!
greet_with_time("Bob", "afternoon")    # Good afternoon, Bob!
greet_with_time("Charlie", "evening")  # Good evening, Charlie!
```

### 5.2.4 有返回值的函数：获取处理结果

函数可以通过 `return` 语句返回一个值给调用者：

```python
def add(a, b):
    """返回两个数的和
    
    参数:
        a (int/float): 第一个数
        b (int/float): 第二个数
    
    返回:
        int/float: 两数之和
    """
    result = a + b
    return result

# 接收返回值
sum_result = add(3, 5)
print(sum_result)  # 8

# 返回值可以直接用于表达式
total = add(10, 20) + add(5, 15)
print(total)  # 50
```

**return的特性：**

```python
def check_even(number):
    """检查是否为偶数"""
    if number % 2 == 0:
        return True
    return False  # else可以省略

result = check_even(4)
print(result)  # True
```

**早期返回（Early Return）：**

```python
def divide(a, b):
    """安全的除法"""
    if b == 0:
        return None  # 提前返回，避免除零错误
    return a / b

print(divide(10, 2))  # 5.0
print(divide(10, 0))  # None
```

**没有return语句的函数：**

```python
def say_hello():
    print("Hello!")
    # 没有return语句

result = say_hello()  # Hello!
print(result)         # None（函数默认返回None）
```

### 5.2.5 返回多个值：元组解包的妙用

Python函数可以返回多个值（实际上是返回一个元组）：

```python
def get_user_info():
    """返回用户信息"""
    name = "Alice"
    age = 25
    city = "Beijing"
    return name, age, city  # 返回元组

# 接收多个返回值
user_name, user_age, user_city = get_user_info()
print(user_name)  # Alice
print(user_age)   # 25
print(user_city)  # Beijing

# 也可以作为元组接收
user_info = get_user_info()
print(user_info)  # ('Alice', 25, 'Beijing')
print(type(user_info))  # <class 'tuple'>
```

**实用案例：同时返回多个计算结果**

```python
def calculate_stats(numbers):
    """计算统计数据：总和、平均值、最大值、最小值"""
    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    return total, average, maximum, minimum

scores = [85, 90, 78, 92, 88]
sum_score, avg_score, max_score, min_score = calculate_stats(scores)

print(f"总分: {sum_score}")      # 总分: 433
print(f"平均分: {avg_score}")    # 平均分: 86.6
print(f"最高分: {max_score}")    # 最高分: 92
print(f"最低分: {min_score}")    # 最低分: 78
```

**返回字典（更清晰的方式）：**

```python
def calculate_stats_dict(numbers):
    """返回字典形式的统计数据"""
    return {
        "total": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers),
        "count": len(numbers)
    }

scores = [85, 90, 78, 92, 88]
stats = calculate_stats_dict(scores)

print(f"总分: {stats['total']}")      # 总分: 433
print(f"平均分: {stats['average']}")  # 平均分: 86.6
print(f"数据个数: {stats['count']}")  # 数据个数: 5
```

### 5.2.6 文档字符串（Docstring）：让函数自解释

文档字符串是函数的"说明书"，遵循特定格式可以提高代码质量：

```python
def calculate_area(radius):
    """
    计算圆的面积。
    
    这个函数使用公式 A = πr² 来计算圆的面积。
    
    参数:
        radius (float): 圆的半径，必须大于0
    
    返回:
        float: 圆的面积
    
    异常:
        ValueError: 如果半径小于或等于0
    
    示例:
        >>> calculate_area(5)
        78.53981633974483
        >>> calculate_area(10)
        314.1592653589793
    """
    import math
    
    if radius <= 0:
        raise ValueError("半径必须大于0")
    
    return math.pi * radius ** 2

# 访问文档字符串
print(calculate_area.__doc__)

# 使用help()函数
help(calculate_area)
```

**文档字符串最佳实践：**

```python
def process_data(data, method="average", ignore_errors=True):
    """
    处理数据列表。
    
    Args:
        data (list): 要处理的数据列表
        method (str, optional): 处理方法。默认为"average"
            可选值: "average", "sum", "max", "min"
        ignore_errors (bool, optional): 是否忽略错误。默认为True
    
    Returns:
        float: 处理后的结果
        None: 如果处理失败且ignore_errors=True
    
    Raises:
        ValueError: 如果method不在支持的方法中
        TypeError: 如果data不是列表
    
    Examples:
        >>> process_data([1, 2, 3, 4, 5])
        3.0
        >>> process_data([1, 2, 3], method="sum")
        6
    """
    pass  # 实现省略
```

---

## 5.3 六种参数类型完全指南

Python的函数参数系统非常灵活，提供了6种参数类型。掌握这些参数类型，你就能设计出既灵活又易用的函数。

### 5.3.1 位置参数（Positional Arguments）

最基础的参数类型，按照**定义顺序**传递值。

```python
def describe_pet(animal_type, pet_name, age):
    """描述宠物信息
    
    参数必须按顺序传递：动物类型、宠物名、年龄
    """
    print(f"我有一只{age}岁的{animal_type}，名叫{pet_name}")

# 位置参数必须按顺序传递
describe_pet("狗", "旺财", 3)      # 我有一只3岁的狗，名叫旺财
describe_pet("猫", "咪咪", 2)      # 我有一只2岁的猫，名叫咪咪

# ❌ 错误：顺序错误导致结果混乱
describe_pet("旺财", "狗", 3)      # 我有一只3岁的旺财，名叫狗（不符合预期）

# ❌ 错误：参数数量不匹配
# describe_pet("狗", "旺财")       # TypeError: 缺少1个位置参数
```

**位置参数的特点：**
- ✅ 简单直接，适合参数少且含义明确的函数
- ✅ 调用时代码简洁
- ⚠️ 必须按顺序传递，容易出错
- ⚠️ 参数多时难以记住顺序

### 5.3.2 关键字参数（Keyword Arguments）

通过**参数名**传递值，顺序无关。

```python
def describe_pet(animal_type, pet_name, age):
    """描述宠物信息"""
    print(f"我有一只{age}岁的{animal_type}，名叫{pet_name}")

# 使用关键字参数，顺序无关
describe_pet(animal_type="狗", pet_name="旺财", age=3)
describe_pet(pet_name="咪咪", age=2, animal_type="猫")  # 顺序变了也没问题
describe_pet(age=1, animal_type="兔子", pet_name="白白")

# 混合使用：位置参数必须在关键字参数之前
describe_pet("狗", pet_name="旺财", age=3)        # ✅ 正确
# describe_pet(animal_type="狗", "旺财", age=3)  # ❌ SyntaxError
```

**关键字参数的优势：**

```python
# 对比：哪个更清晰？
create_user("Alice", 25, "alice@example.com", True, "admin")  # 看不出每个参数的含义

create_user(
    name="Alice",
    age=25,
    email="alice@example.com",
    is_active=True,
    role="admin"
)  # 一目了然
```

### 5.3.3 默认参数（Default Arguments）

为参数提供默认值，使其成为可选参数。

```python
def greet(name, greeting="你好"):
    """打印问候语
    
    参数:
        name (str): 要问候的人
        greeting (str): 问候语，默认为"你好"
    """
    print(f"{greeting}, {name}!")

# 使用默认值
greet("Alice")              # 你好, Alice!

# 覆盖默认值
greet("Bob", "Hi")          # Hi, Bob!
greet("Charlie", greeting="Hello")  # Hello, Charlie!
```

**设计良好的默认参数：**

```python
def create_user(username, role="user", is_active=True, max_login_attempts=3):
    """创建用户
    
    大多数用户是普通用户，活跃状态，3次登录机会
    这些都设置为默认值，简化调用
    """
    user = {
        "username": username,
        "role": role,
        "is_active": is_active,
        "max_login_attempts": max_login_attempts
    }
    return user

# 创建普通用户（使用所有默认值）
user1 = create_user("alice")
print(user1)
# {'username': 'alice', 'role': 'user', 'is_active': True, 'max_login_attempts': 3}

# 创建管理员用户（只覆盖role）
user2 = create_user("bob", role="admin")
print(user2)
# {'username': 'bob', 'role': 'admin', 'is_active': True, 'max_login_attempts': 3}

# 创建受限用户（自定义多个参数）
user3 = create_user("charlie", is_active=False, max_login_attempts=1)
```

**默认参数的顺序规则：**

```python
# ✅ 正确：默认参数在位置参数之后
def function(a, b, c=10, d=20):
    pass

# ❌ 错误：默认参数不能在位置参数之前
# def function(a, b=10, c, d=20):  # SyntaxError
#     pass
```

### 5.3.4 ⚠️ 可变默认参数陷阱

这是Python中最经典的陷阱之一！

**❌ 错误示例：使用可变对象作为默认参数**

```python
def add_item(item, items=[]):
    """向列表中添加项目"""
    items.append(item)
    return items

# 第一次调用
result1 = add_item("apple")
print(result1)  # ['apple'] ✅ 看起来正常

# 第二次调用
result2 = add_item("banana")
print(result2)  # ['apple', 'banana'] ❌ 惊喜！不是预期的['banana']

# 第三次调用
result3 = add_item("cherry")
print(result3)  # ['apple', 'banana', 'cherry'] ❌ 继续累积

# 验证：三个结果是同一个对象
print(result1 is result2 is result3)  # True
print(id(result1), id(result2), id(result3))  # 相同的内存地址
```

**原因分析：**

```python
# 默认参数在函数定义时只计算一次
def show_problem(items=[]):
    print(f"items的id: {id(items)}")
    items.append("new")
    return items

print("第一次调用:")
show_problem()  # items的id: 140234567891234

print("第二次调用:")
show_problem()  # items的id: 140234567891234（同一个对象！）

print("第三次调用:")
show_problem()  # items的id: 140234567891234（还是同一个对象！）
```

**✅ 正确做法：使用None作为默认值**

```python
def add_item(item, items=None):
    """正确的实现"""
    if items is None:
        items = []  # 每次调用都创建新列表
    items.append(item)
    return items

result1 = add_item("apple")
print(result1)  # ['apple'] ✅

result2 = add_item("banana")
print(result2)  # ['banana'] ✅ 符合预期

result3 = add_item("cherry")
print(result3)  # ['cherry'] ✅ 符合预期
```

**其他可变类型也要注意：**

```python
# ❌ 错误：字典作为默认参数
def add_config(key, value, config={}):
    config[key] = value
    return config

# ✅ 正确
def add_config(key, value, config=None):
    if config is None:
        config = {}
    config[key] = value
    return config

# ❌ 错误：集合作为默认参数
def add_to_set(item, items=set()):
    items.add(item)
    return items

# ✅ 正确
def add_to_set(item, items=None):
    if items is None:
        items = set()
    items.add(item)
    return items
```

**记忆口诀：**
> "默认参数用可变，麻烦迟早要来找。  
> None作为默认值，函数内部再创建。"

### 5.3.5 可变位置参数（*args）

接受**任意数量**的位置参数，打包成元组。

```python
def sum_all(*numbers):
    """计算任意数量数字的总和
    
    参数:
        *numbers: 任意数量的数字
    
    返回:
        数字总和
    """
    print(f"接收到的参数类型: {type(numbers)}")  # <class 'tuple'>
    print(f"接收到的参数: {numbers}")
    
    total = 0
    for num in numbers:
        total += num
    return total

# 传入不同数量的参数
print(sum_all(1, 2, 3))              # 6
print(sum_all(1, 2, 3, 4, 5))        # 15
print(sum_all(10, 20, 30, 40, 50, 60))  # 210
print(sum_all())                      # 0（没有参数也可以）
```

**更简洁的实现：**

```python
def sum_all(*numbers):
    """使用内置sum函数"""
    return sum(numbers)

def multiply_all(*numbers):
    """计算所有数字的乘积"""
    result = 1
    for num in numbers:
        result *= num
    return result

print(multiply_all(2, 3, 4))  # 24
```

**混合使用位置参数和*args：**

```python
def greet_all(greeting, *names):
    """用同一个问候语问候多个人
    
    参数:
        greeting (str): 问候语（必须参数）
        *names: 要问候的人（可变参数）
    """
    for name in names:
        print(f"{greeting}, {name}!")

greet_all("Hello", "Alice", "Bob", "Charlie")
# Hello, Alice!
# Hello, Bob!
# Hello, Charlie!
```

**解包列表到*args：**

```python
def sum_all(*numbers):
    return sum(numbers)

scores = [85, 90, 78, 92, 88]

# 方法1：一个个传递（繁琐）
# result = sum_all(85, 90, 78, 92, 88)

# 方法2：使用*解包列表
result = sum_all(*scores)  # 等价于 sum_all(85, 90, 78, 92, 88)
print(result)  # 433
```

### 5.3.6 可变关键字参数（**kwargs）

接受**任意数量**的关键字参数，打包成字典。

```python
def build_profile(first_name, last_name, **user_info):
    """构建用户档案
    
    参数:
        first_name (str): 名
        last_name (str): 姓
        **user_info: 任意额外信息
    """
    profile = {
        "first_name": first_name,
        "last_name": last_name
    }
    profile.update(user_info)
    return profile

# 传入不同的额外信息
user1 = build_profile("Albert", "Einstein", age=76, field="physics")
print(user1)
# {'first_name': 'Albert', 'last_name': 'Einstein', 'age': 76, 'field': 'physics'}

user2 = build_profile(
    "Marie", "Curie",
    age=66,
    field="chemistry",
    nationality="Polish",
    awards=["Nobel Prize in Physics", "Nobel Prize in Chemistry"]
)
print(user2)
# 包含所有传入的信息
```

**打印函数的高级版本：**

```python
def debug_print(message, **options):
    """带选项的打印函数
    
    支持的选项:
        - prefix: 前缀
        - suffix: 后缀
        - uppercase: 是否大写
        - repeat: 重复次数
    """
    output = message
    
    # 处理各种选项
    if options.get("uppercase", False):
        output = output.upper()
    
    prefix = options.get("prefix", "")
    suffix = options.get("suffix", "")
    output = f"{prefix}{output}{suffix}"
    
    repeat = options.get("repeat", 1)
    for _ in range(repeat):
        print(output)

# 使用不同的选项
debug_print("hello")                    # hello
debug_print("hello", uppercase=True)    # HELLO
debug_print("hello", prefix=">>> ")     # >>> hello
debug_print("hello", prefix="[INFO] ", suffix=" !", repeat=2)
# [INFO] hello !
# [INFO] hello !
```

**解包字典到**kwargs：**

```python
def create_user(**user_data):
    print(f"创建用户: {user_data}")

# 方式1：直接传递关键字参数
create_user(name="Alice", age=25, email="alice@example.com")

# 方式2：解包字典
user_dict = {
    "name": "Bob",
    "age": 30,
    "email": "bob@example.com",
    "role": "admin"
}
create_user(**user_dict)  # 解包字典
```

### 5.3.7 参数组合使用：完整示例

所有参数类型可以组合使用，但必须遵循特定顺序：

```python
def complex_function(
    a, b,                    # 1. 位置参数
    *args,                   # 2. 可变位置参数
    c=10,                    # 3. 默认参数
    d=20,                    # 3. 默认参数
    **kwargs                 # 4. 可变关键字参数
):
    """演示所有参数类型的组合使用"""
    print(f"位置参数 a: {a}")
    print(f"位置参数 b: {b}")
    print(f"可变位置参数 *args: {args}")
    print(f"默认参数 c: {c}")
    print(f"默认参数 d: {d}")
    print(f"可变关键字参数 **kwargs: {kwargs}")
    print("-" * 50)

# 各种调用方式
complex_function(1, 2)
# 位置参数 a: 1
# 位置参数 b: 2
# 可变位置参数 *args: ()
# 默认参数 c: 10
# 默认参数 d: 20
# 可变关键字参数 **kwargs: {}

complex_function(1, 2, 3, 4, 5)
# 位置参数 a: 1
# 位置参数 b: 2
# 可变位置参数 *args: (3, 4, 5)
# 默认参数 c: 10
# 默认参数 d: 20
# 可变关键字参数 **kwargs: {}

complex_function(1, 2, 3, 4, c=100, d=200, x=999, y=888)
# 位置参数 a: 1
# 位置参数 b: 2
# 可变位置参数 *args: (3, 4)
# 默认参数 c: 100
# 默认参数 d: 200
# 可变关键字参数 **kwargs: {'x': 999, 'y': 888}
```

**记住参数顺序：**

```
位置参数 → *args → 默认参数 → **kwargs
必须      可选    可选        可选
```

### 5.3.8 仅位置参数和仅关键字参数（Python 3.8+）

Python 3.8引入了更精确的参数控制。

**仅位置参数（/ 之前）：**

```python
def greet(name, /, greeting="Hello"):
    """name必须通过位置传递"""
    print(f"{greeting}, {name}!")

# ✅ 正确：位置传递
greet("Alice")              # Hello, Alice!
greet("Bob", "Hi")          # Hi, Bob!

# ❌ 错误：不能使用关键字
# greet(name="Charlie")     # TypeError
```

**仅关键字参数（* 之后）：**

```python
def calculate(a, b, *, operation):
    """operation必须通过关键字传递"""
    if operation == "add":
        return a + b
    elif operation == "multiply":
        return a * b

# ✅ 正确：关键字传递
result = calculate(3, 4, operation="add")      # 7
result = calculate(3, 4, operation="multiply") # 12

# ❌ 错误：不能使用位置传递
# result = calculate(3, 4, "add")  # TypeError
```

**组合使用：**

```python
def func(pos_only, /, standard, *, kwd_only):
    """
    pos_only: 仅位置参数
    standard: 标准参数（位置或关键字都可以）
    kwd_only: 仅关键字参数
    """
    print(f"仅位置: {pos_only}")
    print(f"标准参数: {standard}")
    print(f"仅关键字: {kwd_only}")

# 各种合法调用
func(1, 2, kwd_only=3)                # ✅
func(1, standard=2, kwd_only=3)       # ✅

# 非法调用
# func(pos_only=1, standard=2, kwd_only=3)  # ❌ pos_only不能用关键字
# func(1, 2, 3)                               # ❌ kwd_only必须用关键字
```

**使用场景：**

```python
# 场景1：避免参数名被误用
def len(obj, /):
    """内置len函数的简化版
    
    obj必须是位置参数，这样即使用户传入的对象有'obj'属性也不会冲突
    """
    pass

# 场景2：强制使用关键字提高可读性
def create_server(host, port, *, ssl=False, timeout=30, max_connections=100):
    """创建服务器
    
    ssl、timeout、max_connections必须使用关键字，提高代码可读性
    """
    pass

# 对比：
create_server("localhost", 8080, False, 30, 100)  # ❌ 不清楚每个参数含义
create_server("localhost", 8080, ssl=False, timeout=30, max_connections=100)  # ✅ 清晰
```

---

## 5.4 变量作用域：LEGB规则详解

### 5.4.1 什么是作用域？

作用域（Scope）决定了变量的"可见范围"，即在代码的哪些地方可以访问该变量。

```python
# 全局作用域
global_var = "我在全局"

def my_function():
    # 局部作用域
    local_var = "我在函数内"
    print(global_var)  # ✅ 可以访问全局变量
    print(local_var)   # ✅ 可以访问局部变量

my_function()
print(global_var)      # ✅ 可以访问全局变量
# print(local_var)     # ❌ NameError: 不能访问局部变量
```

### 5.4.2 LEGB规则：变量查找顺序

Python使用**LEGB规则**来查找变量：

1. **L**ocal（局部）：函数内部
2. **E**nclosing（闭包）：外层函数
3. **G**lobal（全局）：模块级别
4. **B**uilt-in（内置）：Python内置命名空间

```python
# B: Built-in（内置）
# Python内置的名称，如len、print、int等

# G: Global（全局）
global_var = "全局变量"

def outer_function():
    # E: Enclosing（闭包）
    enclosing_var = "闭包变量"
    
    def inner_function():
        # L: Local（局部）
        local_var = "局部变量"
        
        # 变量查找顺序演示
        print(local_var)      # L: 局部变量
        print(enclosing_var)  # E: 闭包变量
        print(global_var)     # G: 全局变量
        print(len([1, 2, 3])) # B: 内置函数len
    
    inner_function()

outer_function()
```

**可视化图解：**

```
┌─────────────────────────────────────────┐
│ Built-in Scope (内置作用域)              │
│ len, print, int, str, list, dict...    │
│ ┌───────────────────────────────────┐   │
│ │ Global Scope (全局作用域)          │   │
│ │ global_var, outer_function        │   │
│ │ ┌─────────────────────────────┐   │   │
│ │ │ Enclosing Scope (闭包作用域)│   │   │
│ │ │ enclosing_var                │   │   │
│ │ │ ┌───────────────────────┐   │   │   │
│ │ │ │ Local Scope (局部作用域│   │   │   │
│ │ │ │ local_var             │   │   │   │
│ │ │ │                       │   │   │   │
│ │ │ │ ← 变量查找方向（从内到外）│   │   │   │
│ │ │ └───────────────────────┘   │   │   │
│ │ └─────────────────────────────┘   │   │
│ └───────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

### 5.4.3 局部作用域（Local）

函数内部定义的变量。

```python
def calculate():
    x = 10  # 局部变量
    y = 20  # 局部变量
    result = x + y
    return result

print(calculate())  # 30
# print(x)          # ❌ NameError: x不存在于全局作用域
```

**局部变量的生命周期：**

```python
def show_lifecycle():
    temp = "我只存活在函数调用期间"
    print(f"函数内部: {temp}")
    return temp

result = show_lifecycle()  # temp被创建
print(f"返回值: {result}")  # 保存了temp的值
# print(temp)              # ❌ temp已经被销毁
```

### 5.4.4 闭包作用域（Enclosing）

嵌套函数中的外层函数作用域。

```python
def outer():
    x = "outer的x"
    
    def inner():
        # inner可以访问outer的变量
        print(f"inner访问: {x}")
    
    inner()
    print(f"outer访问: {x}")

outer()
# inner访问: outer的x
# outer访问: outer的x
```

**修改闭包变量：nonlocal关键字**

```python
def counter():
    count = 0  # 闭包变量
    
    def increment():
        # count += 1  # ❌ UnboundLocalError
        nonlocal count  # ✅ 声明要修改外层函数的变量
        count += 1
        return count
    
    return increment

# 使用闭包
my_counter = counter()
print(my_counter())  # 1
print(my_counter())  # 2
print(my_counter())  # 3
```

### 5.4.5 全局作用域（Global）

模块级别的变量。

```python
# 全局变量
user_count = 0

def register_user(name):
    global user_count  # 声明要修改全局变量
    user_count += 1
    print(f"用户 {name} 注册成功，当前用户数: {user_count}")

register_user("Alice")  # 用户 Alice 注册成功，当前用户数: 1
register_user("Bob")    # 用户 Bob 注册成功，当前用户数: 2
print(f"总用户数: {user_count}")  # 总用户数: 2
```

**不使用global的后果：**

```python
count = 0

def wrong_increment():
    count = count + 1  # ❌ UnboundLocalError
    # Python看到赋值操作，认为count是局部变量
    # 但在赋值前就使用了count，所以报错

def correct_increment():
    global count
    count = count + 1  # ✅ 正确
```

**全局变量的最佳实践：**

```python
# ❌ 不推荐：过度使用全局变量
score = 0

def add_points(points):
    global score
    score += points

def remove_points(points):
    global score
    score -= points

# ✅ 推荐：使用参数和返回值
def add_points(current_score, points):
    return current_score + points

def remove_points(current_score, points):
    return current_score - points

score = 0
score = add_points(score, 10)
score = remove_points(score, 3)
```

### 5.4.6 内置作用域（Built-in）

Python内置的名称空间。

```python
# 内置函数
print(len([1, 2, 3]))  # 3
print(max([1, 5, 3]))  # 5

# 内置类型
x = int("42")
y = str(123)
z = list(range(5))

# ⚠️ 不要覆盖内置名称
# list = [1, 2, 3]  # ❌ 危险！覆盖了内置的list
# print = "hello"   # ❌ 危险！覆盖了内置的print
```

**查看内置名称：**

```python
import builtins
print(dir(builtins))
# ['ArithmeticError', 'AssertionError', ... 'len', 'list', 'max', 'min', ...]
```

### 5.4.7 作用域陷阱与最佳实践

**陷阱1：意外创建局部变量**

```python
x = 10  # 全局变量

def modify():
    x = 20  # 创建了新的局部变量，而不是修改全局变量！
    print(f"函数内部: {x}")

modify()            # 函数内部: 20
print(f"全局: {x}")  # 全局: 10（没有被修改）
```

**陷阱2：可变对象的修改**

```python
numbers = [1, 2, 3]  # 全局列表

def add_number(num):
    numbers.append(num)  # ✅ 可以修改列表内容（不是重新赋值）

def replace_list():
    # numbers = [4, 5, 6]  # ❌ 创建局部变量
    global numbers
    numbers = [4, 5, 6]    # ✅ 修改全局变量

add_number(4)
print(numbers)  # [1, 2, 3, 4]

replace_list()
print(numbers)  # [4, 5, 6]
```

**最佳实践：**

```python
# 1. 尽量避免使用全局变量
# 2. 如果必须使用，遵循命名约定

# 全局常量：全大写
MAX_CONNECTIONS = 100
API_KEY = "your-api-key"

# 全局变量：添加前缀
_app_config = {}  # 下划线表示"内部使用"

# 3. 使用函数参数和返回值代替全局变量
def process_data(data, config):  # ✅ 参数传递
    # 处理逻辑
    return processed_data  # 返回结果
```

---

*（由于篇幅限制，内容将继续...）*

## 5.5 闭包：函数的记忆能力

### 5.5.1 什么是闭包？

闭包（Closure）是一个函数，它"记住"了创建它时的环境（外层函数的变量）。

```python
def outer(x):
    def inner(y):
        return x + y  # inner函数"记住"了x
    return inner

# 创建闭包
add_5 = outer(5)   # x=5被"记住"
add_10 = outer(10) # x=10被"记住"

# 使用闭包
print(add_5(3))   # 8  (5 + 3)
print(add_5(7))   # 12 (5 + 7)
print(add_10(3))  # 13 (10 + 3)
```

**闭包的三个条件：**
1. 必须有嵌套函数（内部函数）
2. 内部函数必须引用外部函数的变量
3. 外部函数必须返回内部函数

### 5.5.2 闭包的实用案例

**案例1：计数器**

```python
def make_counter():
    count = 0  # 这个变量被闭包"记住"
    
    def counter():
        nonlocal count
        count += 1
        return count
    
    return counter

# 创建独立的计数器
counter1 = make_counter()
counter2 = make_counter()

print(counter1())  # 1
print(counter1())  # 2
print(counter1())  # 3

print(counter2())  # 1（独立的计数器）
print(counter2())  # 2
```

**案例2：配置生成器**

```python
def make_multiplier(factor):
    """创建乘法函数"""
    def multiply(number):
        return number * factor
    return multiply

# 创建不同的乘法函数
double = make_multiplier(2)
triple = make_multiplier(3)
ten_times = make_multiplier(10)

print(double(5))      # 10
print(triple(5))      # 15
print(ten_times(5))   # 50
```

**案例3：函数工厂**

```python
def make_greeting(greeting):
    """创建问候函数"""
    def greet(name):
        return f"{greeting}, {name}!"
    return greet

# 创建不同语言的问候函数
say_hello = make_greeting("Hello")
say_nihao = make_greeting("你好")
say_bonjour = make_greeting("Bonjour")

print(say_hello("Alice"))    # Hello, Alice!
print(say_nihao("小明"))      # 你好, 小明!
print(say_bonjour("Marie"))  # Bonjour, Marie!
```

### 5.5.3 闭包的高级应用

**数据隐藏与封装：**

```python
def create_bank_account(initial_balance):
    """创建银行账户（使用闭包保护余额）"""
    balance = initial_balance  # 私有变量，外部无法直接访问
    
    def deposit(amount):
        """存款"""
        nonlocal balance
        if amount > 0:
            balance += amount
            return f"存款成功，当前余额: {balance}"
        return "存款金额必须大于0"
    
    def withdraw(amount):
        """取款"""
        nonlocal balance
        if 0 < amount <= balance:
            balance -= amount
            return f"取款成功，当前余额: {balance}"
        return "余额不足或金额无效"
    
    def get_balance():
        """查询余额"""
        return balance
    
    # 返回操作接口
    return {
        "deposit": deposit,
        "withdraw": withdraw,
        "get_balance": get_balance
    }

# 使用银行账户
account = create_bank_account(1000)

print(account["deposit"](500))      # 存款成功，当前余额: 1500
print(account["withdraw"](300))     # 取款成功，当前余额: 1200
print(account["get_balance"]())     # 1200

# 无法直接访问balance
# print(balance)  # ❌ NameError
```

---

## 5.6 Lambda函数：简洁的匿名函数

### 5.6.1 Lambda函数基础

Lambda函数是一种简化的函数定义方式，适用于简单的单行函数。

**语法：**
```python
lambda 参数: 表达式
```

**对比普通函数：**

```python
# 普通函数
def add(x, y):
    return x + y

# Lambda函数
add_lambda = lambda x, y: x + y

# 使用效果相同
print(add(3, 5))        # 8
print(add_lambda(3, 5)) # 8
```

### 5.6.2 Lambda函数的应用场景

**场景1：作为参数传递**

```python
numbers = [1, 5, 3, 9, 2, 8, 4]

# 使用lambda作为排序键
sorted_numbers = sorted(numbers, key=lambda x: -x)  # 降序
print(sorted_numbers)  # [9, 8, 5, 4, 3, 2, 1]

# 对字典列表排序
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78}
]

# 按分数排序
by_score = sorted(students, key=lambda s: s["score"])
print([s["name"] for s in by_score])  # ['Charlie', 'Alice', 'Bob']

# 按名字排序
by_name = sorted(students, key=lambda s: s["name"])
print([s["name"] for s in by_name])  # ['Alice', 'Bob', 'Charlie']
```

**场景2：与内置函数配合**

```python
# map：对每个元素应用函数
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# filter：过滤元素
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # [2, 4]

# 组合使用
result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))
print(result)  # [4, 16]（偶数的平方）
```

### 5.6.3 Lambda的限制

Lambda函数只能包含**单个表达式**，不能包含语句。

```python
# ✅ 可以：简单表达式
square = lambda x: x ** 2
is_even = lambda x: x % 2 == 0
get_first = lambda lst: lst[0] if lst else None

# ❌ 不可以：多行代码
# complex = lambda x:
#     temp = x * 2
#     return temp + 10  # SyntaxError

# ❌ 不可以：包含语句
# printer = lambda x: print(x)  # 虽然能运行，但不推荐

# ✅ 对于复杂逻辑，使用普通函数
def complex_function(x):
    temp = x * 2
    return temp + 10
```

### 5.6.4 Lambda vs 普通函数

**何时使用Lambda：**
- ✅ 函数逻辑非常简单（一行搞定）
- ✅ 函数只使用一次（作为参数传递）
- ✅ 提高代码简洁性

**何时使用普通函数：**
- ✅ 函数逻辑复杂
- ✅ 函数需要复用
- ✅ 需要文档字符串
- ✅ 需要调试（lambda函数没有名字，调试困难）

```python
# Lambda适用场景
sorted_items = sorted(items, key=lambda x: x["price"])

# 普通函数更好的场景
def calculate_discount(item):
    """计算折扣价格
    
    逻辑：
    - 会员打9折
    - 价格>100打95折
    - 可以叠加
    """
    price = item["price"]
    if item.get("is_member"):
        price *= 0.9
    if price > 100:
        price *= 0.95
    return price

sorted_items = sorted(items, key=calculate_discount)
```

---

## 5.7 高阶函数：函数是一等公民

### 5.7.1 函数作为参数

在Python中，函数可以像普通值一样传递。

```python
def apply_operation(a, b, operation):
    """应用指定的操作函数"""
    return operation(a, b)

# 定义不同的操作
def add(x, y):
    return x + y

def multiply(x, y):
    return x * y

def power(x, y):
    return x ** y

# 使用不同的操作函数
print(apply_operation(3, 4, add))       # 7
print(apply_operation(3, 4, multiply))  # 12
print(apply_operation(3, 4, power))     # 81
```

**实用案例：数据处理管道**

```python
def process_data(data, *processors):
    """通过多个处理器处理数据"""
    result = data
    for processor in processors:
        result = processor(result)
    return result

# 定义处理器
def remove_spaces(text):
    return text.replace(" ", "")

def to_uppercase(text):
    return text.upper()

def add_prefix(text):
    return f"[PROCESSED] {text}"

# 使用处理管道
text = "hello world"
result = process_data(text, remove_spaces, to_uppercase, add_prefix)
print(result)  # [PROCESSED] HELLOWORLD
```

### 5.7.2 函数作为返回值

函数可以创建并返回新函数。

```python
def make_power_function(exponent):
    """创建幂函数"""
    def power(base):
        return base ** exponent
    return power

# 创建不同的幂函数
square = make_power_function(2)
cube = make_power_function(3)
fourth_power = make_power_function(4)

print(square(5))        # 25
print(cube(5))          # 125
print(fourth_power(5))  # 625
```

**实用案例：验证器生成器**

```python
def make_validator(min_value, max_value):
    """创建范围验证器"""
    def validator(value):
        return min_value <= value <= max_value
    return validator

# 创建不同的验证器
is_valid_age = make_validator(0, 150)
is_valid_score = make_validator(0, 100)
is_valid_percentage = make_validator(0, 100)

print(is_valid_age(25))      # True
print(is_valid_age(200))     # False
print(is_valid_score(85))    # True
print(is_valid_score(105))   # False
```

### 5.7.3 内置高阶函数

**map()：映射**

```python
# 对每个元素应用函数
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)  # [2, 4, 6, 8, 10]

# 多个可迭代对象
numbers1 = [1, 2, 3]
numbers2 = [10, 20, 30]
sums = list(map(lambda x, y: x + y, numbers1, numbers2))
print(sums)  # [11, 22, 33]
```

**filter()：过滤**

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # [2, 4, 6, 8, 10]

# 过滤字符串
words = ["apple", "banana", "a", "cherry", "ab", "date"]
long_words = list(filter(lambda w: len(w) > 3, words))
print(long_words)  # ['apple', 'banana', 'cherry', 'date']
```

**reduce()：归约**

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# 计算乘积
product = reduce(lambda x, y: x * y, numbers)
print(product)  # 120 (1*2*3*4*5)

# 找最大值
maximum = reduce(lambda x, y: x if x > y else y, numbers)
print(maximum)  # 5
```

---

## 5.8 装饰器预告：函数的魔法外衣

### 5.8.1 为什么需要装饰器？

想象一下，你有很多函数需要添加相同的功能（比如计时、日志、权限检查），怎么办？

```python
# ❌ 笨办法：在每个函数里重复代码
import time

def func1():
    start = time.time()
    # 实际功能
    time.sleep(1)
    end = time.time()
    print(f"func1耗时: {end-start}秒")

def func2():
    start = time.time()
    # 实际功能
    time.sleep(1)
    end = time.time()
    print(f"func2耗时: {end-start}秒")

# 代码重复，难以维护
```

**装饰器能做什么？**

装饰器可以在**不修改原函数代码**的情况下，为函数添加额外功能！

```python
# ✨ 使用装饰器（预告）
@timer  # 这就是装饰器！
def my_function():
    time.sleep(1)

my_function()  # 自动计时！
```

### 5.8.2 装饰器的神秘面纱

```python
# 💡 装饰器的"魔法"
```python
# 装饰器的基本形式（别担心，后续章节会详细讲解）
def timer(func):
    """计时装饰器"""
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__}执行耗时: {end-start:.4f}秒")
        return result
    return wrapper

# 使用装饰器
@timer
def slow_function():
    import time
    time.sleep(1)
    return "完成"

# 调用函数，自动计时！
result = slow_function()  # slow_function执行耗时: 1.0012秒
```

### 5.8.3 装饰器能做什么？

**1. 性能监控**
```python
@timer
def process_data(data):
    # 处理数据
    pass
```

**2. 日志记录**
```python
@log
def calculate(a, b):
    return a + b
# 自动记录：calculate(3, 5) -> 8
```

**3. 权限验证**
```python
@require_admin
def delete_user(user_id):
    # 只有管理员才能执行
    pass
```

**4. 缓存结果**
```python
@cache
def expensive_calculation(n):
    # 计算结果会被缓存
    pass
```

### 5.8.4 悬念预告

装饰器是Python最强大的特性之一，它使用了我们本章学到的所有知识：
- ✅ 函数作为参数
- ✅ 函数作为返回值
- ✅ 闭包
- ✅ *args和**kwargs

**在第11章《装饰器的魔法》中，你将学会：**
- 💫 如何创建自己的装饰器
- 💫 带参数的装饰器
- 💫 装饰器链
- 💫 类装饰器
- 💫 装饰器的实战应用

**现在先记住：** 装饰器是在不修改函数代码的情况下，为函数增加功能的优雅方式！

---

## 5.9 实用案例：真实场景中的函数

### 5.9.1 案例1：温度转换器

**需求：** 创建一个温度转换工具，支持摄氏度、华氏度、开尔文之间的相互转换。

```python
def celsius_to_fahrenheit(celsius):
    """摄氏度转华氏度
    
    公式: F = C × 9/5 + 32
    
    参数:
        celsius (float): 摄氏温度
    
    返回:
        float: 华氏温度
    
    示例:
        >>> celsius_to_fahrenheit(0)
        32.0
        >>> celsius_to_fahrenheit(100)
        212.0
    """
    return celsius * 9/5 + 32

def fahrenheit_to_celsius(fahrenheit):
    """华氏度转摄氏度
    
    公式: C = (F - 32) × 5/9
    """
    return (fahrenheit - 32) * 5/9

def celsius_to_kelvin(celsius):
    """摄氏度转开尔文
    
    公式: K = C + 273.15
    """
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    """开尔文转摄氏度
    
    公式: C = K - 273.15
    """
    return kelvin - 273.15

def fahrenheit_to_kelvin(fahrenheit):
    """华氏度转开尔文"""
    celsius = fahrenheit_to_celsius(fahrenheit)
    return celsius_to_kelvin(celsius)

def kelvin_to_fahrenheit(kelvin):
    """开尔文转华氏度"""
    celsius = kelvin_to_celsius(kelvin)
    return celsius_to_fahrenheit(celsius)

# 通用转换函数
def convert_temperature(value, from_unit, to_unit):
    """通用温度转换函数
    
    参数:
        value (float): 温度值
        from_unit (str): 源单位 ('C', 'F', 'K')
        to_unit (str): 目标单位 ('C', 'F', 'K')
    
    返回:
        float: 转换后的温度
    """
    # 转换映射表
    converters = {
        ('C', 'F'): celsius_to_fahrenheit,
        ('C', 'K'): celsius_to_kelvin,
        ('F', 'C'): fahrenheit_to_celsius,
        ('F', 'K'): fahrenheit_to_kelvin,
        ('K', 'C'): kelvin_to_celsius,
        ('K', 'F'): kelvin_to_fahrenheit,
    }
    
    # 相同单位直接返回
    if from_unit == to_unit:
        return value
    
    # 查找转换函数
    converter = converters.get((from_unit, to_unit))
    if converter:
        return converter(value)
    else:
        raise ValueError(f"不支持从{from_unit}到{to_unit}的转换")

# 使用示例
print("=" * 60)
print("温度转换器")
print("=" * 60)

# 基础转换
print(f"0°C = {celsius_to_fahrenheit(0)}°F")       # 32.0°F
print(f"100°C = {celsius_to_fahrenheit(100)}°F")   # 212.0°F
print(f"32°F = {fahrenheit_to_celsius(32)}°C")     # 0.0°C
print(f"0°C = {celsius_to_kelvin(0)}K")            # 273.15K

# 通用转换
print(f"\n25°C = {convert_temperature(25, 'C', 'F'):.2f}°F")  # 77.00°F
print(f"77°F = {convert_temperature(77, 'F', 'C'):.2f}°C")    # 25.00°C
print(f"300K = {convert_temperature(300, 'K', 'C'):.2f}°C")   # 26.85°C

# 交互式温度转换器
def temperature_converter_cli():
    """命令行温度转换器"""
    print("\n" + "=" * 60)
    print("交互式温度转换器")
    print("=" * 60)
    print("支持单位: C (摄氏度), F (华氏度), K (开尔文)")
    print("输入 'quit' 退出")
    print("=" * 60)
    
    while True:
        try:
            # 获取输入
            user_input = input("\n请输入温度和单位 (如: 25 C): ")
            if user_input.lower() == 'quit':
                print("感谢使用！")
                break
            
            # 解析输入
            parts = user_input.split()
            if len(parts) != 2:
                print("格式错误！请使用格式: 数值 单位")
                continue
            
            value = float(parts[0])
            from_unit = parts[1].upper()
            
            if from_unit not in ['C', 'F', 'K']:
                print("单位错误！请使用 C, F 或 K")
                continue
            
            # 转换到所有其他单位
            units = ['C', 'F', 'K']
            print(f"\n转换结果:")
            for to_unit in units:
                if to_unit != from_unit:
                    result = convert_temperature(value, from_unit, to_unit)
                    print(f"  {value}{from_unit} = {result:.2f}{to_unit}")
        
        except ValueError as e:
            print(f"输入错误: {e}")
        except Exception as e:
            print(f"发生错误: {e}")

# 取消注释运行交互式转换器
# temperature_converter_cli()
```

### 5.9.2 案例2：BMI计算器

**需求：** 计算身体质量指数（BMI）并给出健康评估。

```python
def calculate_bmi(weight, height, unit='metric'):
    """计算BMI（身体质量指数）
    
    参数:
        weight (float): 体重
        height (float): 身高
        unit (str): 单位系统
            - 'metric': 公制 (kg, m)
            - 'imperial': 英制 (lb, in)
    
    返回:
        float: BMI值
    
    示例:
        >>> calculate_bmi(70, 1.75)  # 70kg, 1.75m
        22.86
        >>> calculate_bmi(154, 69, 'imperial')  # 154lb, 69in
        22.75
    """
    if unit == 'metric':
        # BMI = 体重(kg) / 身高²(m)
        bmi = weight / (height ** 2)
    elif unit == 'imperial':
        # BMI = (体重(lb) / 身高²(in)) × 703
        bmi = (weight / (height ** 2)) * 703
    else:
        raise ValueError("单位必须是 'metric' 或 'imperial'")
    
    return round(bmi, 2)

def get_bmi_category(bmi):
    """根据BMI值获取分类
    
    分类标准（WHO）:
        < 18.5: 体重过轻
        18.5 - 24.9: 正常体重
        25.0 - 29.9: 超重
        >= 30.0: 肥胖
    """
    if bmi < 18.5:
        return "体重过轻", "😟"
    elif 18.5 <= bmi < 25:
        return "正常体重", "😊"
    elif 25 <= bmi < 30:
        return "超重", "😐"
    else:
        return "肥胖", "😰"

def get_health_advice(bmi):
    """根据BMI提供健康建议"""
    category, _ = get_bmi_category(bmi)
    
    advice = {
        "体重过轻": [
            "建议增加营养摄入",
            "适当进行力量训练",
            "咨询营养师制定增重计划",
            "确保充足睡眠"
        ],
        "正常体重": [
            "保持当前的健康习惯",
            "继续均衡饮食",
            "保持适量运动",
            "定期体检"
        ],
        "超重": [
            "控制每日热量摄入",
            "增加有氧运动",
            "减少高糖高脂食物",
            "咨询医生或营养师"
        ],
        "肥胖": [
            "建议咨询医生",
            "制定科学的减重计划",
            "增加运动量（从低强度开始）",
            "改善饮食习惯",
            "定期监测健康指标"
        ]
    }
    
    return advice.get(category, [])

def calculate_ideal_weight(height, unit='metric'):
    """计算理想体重范围（基于BMI 18.5-24.9）
    
    参数:
        height (float): 身高
        unit (str): 单位系统
    
    返回:
        tuple: (最小理想体重, 最大理想体重)
    """
    if unit == 'metric':
        min_weight = 18.5 * (height ** 2)
        max_weight = 24.9 * (height ** 2)
    elif unit == 'imperial':
        min_weight = (18.5 * (height ** 2)) / 703
        max_weight = (24.9 * (height ** 2)) / 703
    else:
        raise ValueError("单位必须是 'metric' 或 'imperial'")
    
    return round(min_weight, 1), round(max_weight, 1)

def bmi_report(weight, height, unit='metric', name=None):
    """生成完整的BMI报告
    
    参数:
        weight (float): 体重
        height (float): 身高
        unit (str): 单位系统
        name (str): 姓名（可选）
    """
    # 计算BMI
    bmi = calculate_bmi(weight, height, unit)
    category, emoji = get_bmi_category(bmi)
    advice = get_health_advice(bmi)
    min_ideal, max_ideal = calculate_ideal_weight(height, unit)
    
    # 单位显示
    weight_unit = "kg" if unit == 'metric' else "lb"
    height_unit = "m" if unit == 'metric' else "in"
    
    # 生成报告
    print("\n" + "=" * 70)
    if name:
        print(f"BMI健康报告 - {name}")
    else:
        print("BMI健康报告")
    print("=" * 70)
    
    print(f"\n📊 基本信息:")
    print(f"  体重: {weight} {weight_unit}")
    print(f"  身高: {height} {height_unit}")
    
    print(f"\n📈 BMI结果:")
    print(f"  BMI值: {bmi}")
    print(f"  分类: {category} {emoji}")
    
    print(f"\n🎯 理想体重范围:")
    print(f"  {min_ideal} - {max_ideal} {weight_unit}")
    
    if weight < min_ideal:
        diff = min_ideal - weight
        print(f"  建议增重: {diff:.1f} {weight_unit}")
    elif weight > max_ideal:
        diff = weight - max_ideal
        print(f"  建议减重: {diff:.1f} {weight_unit}")
    else:
        print(f"  ✅ 您的体重在理想范围内！")
    
    print(f"\n💡 健康建议:")
    for i, tip in enumerate(advice, 1):
        print(f"  {i}. {tip}")
    
    print("=" * 70)
    print("⚠️  注意: 本报告仅供参考，不能替代专业医疗建议")
    print("=" * 70)

# 使用示例
print("\n【示例1：公制单位】")
bmi_report(70, 1.75, 'metric', "张三")

print("\n【示例2：英制单位】")
bmi_report(154, 69, 'imperial', "John")

# 交互式BMI计算器
def bmi_calculator_cli():
    """命令行BMI计算器"""
    print("\n" + "=" * 70)
    print("交互式BMI计算器")
    print("=" * 70)
    
    while True:
        try:
            # 选择单位
            print("\n请选择单位系统:")
            print("1. 公制 (kg, m)")
            print("2. 英制 (lb, in)")
            print("0. 退出")
            
            choice = input("请选择 (0-2): ")
            
            if choice == '0':
                print("感谢使用！")
                break
            
            if choice not in ['1', '2']:
                print("无效选择！")
                continue
            
            unit = 'metric' if choice == '1' else 'imperial'
            weight_unit = "kg" if unit == 'metric' else "lb"
            height_unit = "m" if unit == 'metric' else "in"
            
            # 获取输入
            name = input("\n请输入姓名（可选，直接回车跳过）: ").strip()
            weight = float(input(f"请输入体重 ({weight_unit}): "))
            height = float(input(f"请输入身高 ({height_unit}): "))
            
            # 验证输入
            if weight <= 0 or height <= 0:
                print("体重和身高必须大于0！")
                continue
            
            # 生成报告
            bmi_report(weight, height, unit, name if name else None)
            
        except ValueError:
            print("输入错误！请输入有效的数字。")
        except Exception as e:
            print(f"发生错误: {e}")

# 取消注释运行交互式计算器
# bmi_calculator_cli()
```

### 5.9.3 案例3：文本分析器

```python
def analyze_text(text):
    """分析文本并返回统计信息
    
    参数:
        text (str): 要分析的文本
    
    返回:
        dict: 包含各种统计信息的字典
    """
    # 基本统计
    char_count = len(text)
    char_count_no_spaces = len(text.replace(" ", ""))
    word_count = len(text.split())
    line_count = text.count('\n') + 1
    
    # 字符频率统计
    char_freq = {}
    for char in text.lower():
        if char.isalpha():
            char_freq[char] = char_freq.get(char, 0) + 1
    
    # 单词频率统计
    words = text.lower().split()
    word_freq = {}
    for word in words:
        # 去除标点符号
        clean_word = ''.join(c for c in word if c.isalnum())
        if clean_word:
            word_freq[clean_word] = word_freq.get(clean_word, 0) + 1
    
    # 最常见的单词（前5个）
    top_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:5]
    
    # 平均单词长度
    avg_word_length = sum(len(word) for word in words) / len(words) if words else 0
    
    return {
        "char_count": char_count,
        "char_count_no_spaces": char_count_no_spaces,
        "word_count": word_count,
        "line_count": line_count,
        "char_freq": char_freq,
        "word_freq": word_freq,
        "top_words": top_words,
        "avg_word_length": avg_word_length
    }

def print_text_analysis(text):
    """打印文本分析结果"""
    stats = analyze_text(text)
    
    print("\n" + "=" * 60)
    print("文本分析报告")
    print("=" * 60)
    
    print(f"\n📊 基本统计:")
    print(f"  总字符数: {stats['char_count']}")
    print(f"  字符数（不含空格）: {stats['char_count_no_spaces']}")
    print(f"  单词数: {stats['word_count']}")
    print(f"  行数: {stats['line_count']}")
    print(f"  平均单词长度: {stats['avg_word_length']:.2f}")
    
    print(f"\n🔝 最常用的单词:")
    for i, (word, count) in enumerate(stats['top_words'], 1):
        print(f"  {i}. '{word}' - 出现 {count} 次")
    
    print("=" * 60)

# 使用示例
sample_text = """
Python is an amazing programming language.
Python is easy to learn and powerful.
Many developers love Python for its simplicity.
Python can be used for web development, data science, and more.
"""

print_text_analysis(sample_text)
```

---

## 5.10 函数设计练习题（30题）

### 基础练习（1-10题）

**1. 问候函数**
```python
# 编写一个函数，接受姓名作为参数，打印个性化问候语
def greet(name):
    # 你的代码
    pass

# 测试
greet("Alice")  # 应输出: Hello, Alice!
```

**2. 求最大值**
```python
# 编写函数，返回两个数中的较大值（不使用内置max函数）
def find_max(a, b):
    # 你的代码
    pass

# 测试
print(find_max(10, 5))   # 应输出: 10
print(find_max(3, 15))   # 应输出: 15
```

**3. 判断奇偶**
```python
# 编写函数，判断一个数是奇数还是偶数
def is_even(number):
    # 你的代码（返回True或False）
    pass

# 测试
print(is_even(4))   # 应输出: True
print(is_even(7))   # 应输出: False
```

**4. 计算阶乘**
```python
# 编写函数，计算n的阶乘
def factorial(n):
    # 你的代码
    pass

# 测试
print(factorial(5))  # 应输出: 120
print(factorial(0))  # 应输出: 1
```

**5. 字符串反转**
```python
# 编写函数，反转字符串
def reverse_string(text):
    # 你的代码
    pass

# 测试
print(reverse_string("hello"))  # 应输出: olleh
```

**6. 计算平均分**
```python
# 编写函数，计算列表中所有数字的平均值
def calculate_average(numbers):
    # 你的代码
    pass

# 测试
print(calculate_average([85, 90, 78, 92, 88]))  # 应输出: 86.6
```

**7. 统计字符**
```python
# 编写函数，统计字符串中某个字符出现的次数
def count_char(text, char):
    # 你的代码
    pass

# 测试
print(count_char("hello world", "l"))  # 应输出: 3
```

**8. 判断回文**
```python
# 编写函数，判断字符串是否为回文（正读反读都一样）
def is_palindrome(text):
    # 你的代码
    pass

# 测试
print(is_palindrome("level"))  # 应输出: True
print(is_palindrome("hello"))  # 应输出: False
```

**9. 生成列表**
```python
# 编写函数，生成从1到n的所有偶数列表
def get_even_numbers(n):
    # 你的代码
    pass

# 测试
print(get_even_numbers(10))  # 应输出: [2, 4, 6, 8, 10]
```

**10. 合并字符串**
```python
# 编写函数，用指定分隔符连接列表中的字符串
def join_strings(strings, separator=" "):
    # 你的代码
    pass

# 测试
print(join_strings(["Hello", "World"]))        # 应输出: Hello World
print(join_strings(["a", "b", "c"], "-"))      # 应输出: a-b-c
```

### 进阶练习（11-20题）

**11. 斐波那契数列**
```python
# 编写函数，返回斐波那契数列的前n项
def fibonacci(n):
    # 你的代码
    pass

# 测试
print(fibonacci(10))  # 应输出: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

**12. 质数判断**
```python
# 编写函数，判断一个数是否为质数
def is_prime(n):
    # 你的代码
    pass

# 测试
print(is_prime(7))   # 应输出: True
print(is_prime(10))  # 应输出: False
```

**13. 列表去重**
```python
# 编写函数，去除列表中的重复元素（保持顺序）
def remove_duplicates(lst):
    # 你的代码
    pass

# 测试
print(remove_duplicates([1, 2, 2, 3, 1, 4, 3]))  # 应输出: [1, 2, 3, 4]
```

**14. 字典合并**
```python
# 编写函数，合并两个字典（后者覆盖前者的同名键）
def merge_dicts(dict1, dict2):
    # 你的代码
    pass

# 测试
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
print(merge_dicts(d1, d2))  # 应输出: {'a': 1, 'b': 3, 'c': 4}
```

**15. 单词统计**
```python
# 编写函数，统计文本中每个单词出现的次数
def count_words(text):
    # 你的代码（返回字典）
    pass

# 测试
text = "hello world hello python world"
print(count_words(text))
# 应输出: {'hello': 2, 'world': 2, 'python': 1}
```

**16. 扁平化嵌套列表**
```python
# 编写函数，将嵌套列表扁平化
def flatten(nested_list):
    # 你的代码
    pass

# 测试
print(flatten([[1, 2], [3, 4], [5]]))  # 应输出: [1, 2, 3, 4, 5]
```

**17. 生成密码**
```python
# 编写函数，生成指定长度的随机密码（包含字母和数字）
def generate_password(length=8):
    # 你的代码
    pass

# 测试
print(generate_password(12))  # 应输出: 如 "aB3dE7fG9hJ2"
```

**18. 分组元素**
```python
# 编写函数，将列表按指定大小分组
def chunk_list(lst, size):
    # 你的代码
    pass

# 测试
print(chunk_list([1, 2, 3, 4, 5, 6, 7], 3))
# 应输出: [[1, 2, 3], [4, 5, 6], [7]]
```

**19. 计算器函数**
```python
# 编写函数，根据运算符计算两个数
def calculator(a, b, operation):
    # operation可以是: '+', '-', '*', '/'
    # 你的代码
    pass

# 测试
print(calculator(10, 5, '+'))   # 应输出: 15
print(calculator(10, 5, '*'))   # 应输出: 50
```

**20. 找出缺失的数字**
```python
# 编写函数，找出1到n中缺失的数字
# 给定列表包含1到n之间的n-1个不重复数字
def find_missing_number(numbers, n):
    # 你的代码
    pass

# 测试
print(find_missing_number([1, 2, 4, 5], 5))  # 应输出: 3
```

### 高级练习（21-30题）

**21. 装饰器练习：计时器**
```python
# 编写一个装饰器，测量函数执行时间
def timer_decorator(func):
    # 你的代码
    pass

# 测试
@timer_decorator
def slow_function():
    import time
    time.sleep(1)

slow_function()  # 应显示执行时间
```

**22. 闭包：计数器生成器**
```python
# 编写函数，创建独立的计数器
def make_counter(start=0, step=1):
    # 你的代码（使用闭包）
    pass

# 测试
counter1 = make_counter(0, 1)
counter2 = make_counter(10, 2)
print(counter1())  # 1
print(counter1())  # 2
print(counter2())  # 12
```

**23. 高阶函数：自定义map**
```python
# 实现自己的map函数
def my_map(func, iterable):
    # 你的代码
    pass

# 测试
result = my_map(lambda x: x**2, [1, 2, 3, 4])
print(list(result))  # [1, 4, 9, 16]
```

**24. 递归：二分查找**
```python
# 编写递归函数，在有序列表中查找元素
def binary_search(arr, target, left=0, right=None):
    # 你的代码
    pass

# 测试
numbers = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(numbers, 7))   # 应输出: 3（索引）
print(binary_search(numbers, 10))  # 应输出: -1（未找到）
```

**25. 缓存函数**
```python
# 实现一个带缓存的斐波那契函数
def fibonacci_cached(n, cache={}):
    # 你的代码
    pass

# 测试
print(fibonacci_cached(100))  # 应快速返回结果
```

**26. 柯里化函数**
```python
# 实现函数柯里化
def curry_add(a):
    def add_b(b):
        def add_c(c):
            return a + b + c
        return add_c
    return add_b

# 测试
print(curry_add(1)(2)(3))  # 应输出: 6
```

**27. 参数验证装饰器**
```python
# 编写装饰器，验证函数参数类型
def validate_types(*expected_types):
    # 你的代码
    pass

# 测试
@validate_types(int, int)
def add(a, b):
    return a + b

print(add(3, 5))      # 应输出: 8
# add("3", 5)         # 应抛出TypeError
```

**28. 函数组合**
```python
# 实现函数组合工具
def compose(*functions):
    """组合多个函数，从右到左执行"""
    # 你的代码
    pass

# 测试
def add_one(x):
    return x + 1

def double(x):
    return x * 2

def square(x):
    return x ** 2

# square(double(add_one(5))) = square(double(6)) = square(12) = 144
combined = compose(square, double, add_one)
print(combined(5))  # 应输出: 144
```

**29. 重试装饰器**
```python
# 编写装饰器，在函数失败时自动重试
def retry(max_attempts=3):
    # 你的代码
    pass

# 测试
@retry(max_attempts=3)
def unstable_function():
    import random
    if random.random() < 0.7:
        raise ValueError("Random failure")
    return "Success"

# 应最多重试3次
```

**30. 动态参数函数**
```python
# 编写函数，接受任意数量的数字和任意数量的运算
def flexible_calculator(*numbers, operations=None):
    """
    operations是一个函数列表，依次应用到所有数字上
    如果没有提供operations，返回数字总和
    """
    # 你的代码
    pass

# 测试
print(flexible_calculator(1, 2, 3, 4, 5))  # 应输出: 15（求和）
print(flexible_calculator(1, 2, 3, 4, operations=[lambda x: x**2]))
# 应输出: [1, 4, 9, 16]（每个数字的平方）
```

---

## 5.11 本章总结与进阶指引

### 5.11.1 核心知识回顾

**✅ 你已经掌握：**

1. **函数基础**
   - 函数的定义、调用、返回值
   - 文档字符串的编写规范
   - 多返回值的使用

2. **六种参数类型**
   - 位置参数：按顺序传递
   - 关键字参数：通过名称传递
   - 默认参数：提供默认值
   - *args：可变位置参数
   - **kwargs：可变关键字参数
   - 仅位置/仅关键字参数：精确控制参数传递方式

3. **变量作用域**
   - LEGB规则：Local → Enclosing → Global → Built-in
   - global和nonlocal关键字的使用
   - 作用域陷阱及避免方法

4. **高级特性**
   - 可变默认参数陷阱及解决方案
   - 闭包的概念和应用
   - Lambda函数的适用场景
   - 高阶函数：函数作为参数和返回值

5. **实战应用**
   - 温度转换器
   - BMI计算器
   - 文本分析器

### 5.11.2 关键要点强调

**⚠️ 必须记住的陷阱：**

```python
# 1. 可变默认参数 - 永远使用None
def bad_function(items=[]):  # ❌
    pass

def good_function(items=None):  # ✅
    if items is None:
        items = []

# 2. 全局变量修改 - 需要global声明
count = 0
def increment():
    global count  # ✅ 必须声明
    count += 1

# 3. 闭包变量修改 - 需要nonlocal声明
def outer():
    x = 0
    def inner():
        nonlocal x  # ✅ 必须声明
        x += 1
```

**💡 最佳实践：**

1. **函数设计原则**
   - 单一职责：一个函数只做一件事
   - 函数名应该是动词：`calculate_total()` 而不是 `total()`
   - 保持函数简短：一般不超过20行
   - 使用文档字符串

2. **参数设计原则**
   - 参数不宜过多：超过3个考虑使用对象或字典
   - 常用参数放前面，可选参数放后面
   - 使用关键字参数提高可读性

3. **返回值设计**
   - 保持一致的返回类型
   - 多个返回值考虑使用字典或命名元组
   - 异常情况返回None或抛出异常

### 5.11.3 学习检验清单

在继续下一章之前，确保你能够：

- [ ] 熟练定义和调用函数
- [ ] 理解并正确使用6种参数类型
- [ ] 解释LEGB规则
- [ ] 避免可变默认参数陷阱
- [ ] 编写简单的闭包
- [ ] 使用Lambda函数
- [ ] 将函数作为参数传递
- [ ] 从函数返回另一个函数
- [ ] 独立完成至少20道练习题
- [ ] 能够设计和实现一个完整的实用函数

### 5.11.4 进阶学习路径

**🚀 下一步学习方向：**

1. **第6章：模块与包管理**
   - 如何组织大型项目
   - 导入自己编写的函数
   - Python标准库探索

2. **第11章：装饰器的魔法**（强烈推荐！）
   - 深入理解装饰器
   - 编写自己的装饰器
   - 装饰器的实战应用

3. **第12章：生成器与迭代器**
   - 理解yield关键字
   - 创建高效的数据流水线
   - 处理大型数据集

**📚 推荐练习项目：**

1. **文本处理工具集**
   - 实现各种文本分析函数
   - 练习参数设计和函数组合

2. **命令行计算器**
   - 支持基本运算和高级函数
   - 练习参数验证和错误处理

3. **数据转换工具**
   - 实现各种单位转换
   - 练习函数的模块化设计

### 5.11.5 常见问题解答

**Q1: 什么时候使用函数，什么时候直接写代码？**
A: 如果代码需要多次使用，或者逻辑可以独立成一个单元，就应该使用函数。

**Q2: 函数应该多长？**
A: 一般建议不超过20-30行。如果函数太长，考虑拆分成多个小函数。

**Q3: 全局变量真的不好吗？**
A: 全局变量会使代码难以理解和维护。应该通过参数传递和返回值来共享数据。

**Q4: Lambda和普通函数哪个更好？**
A: 简单的单行函数用Lambda，复杂逻辑用普通函数。Lambda不是为了炫技，而是为了简洁。

**Q5: 如何给函数取名？**
A: 使用动词开头，清晰描述函数的功能。例如：`calculate_total()`、`get_user_info()`、`validate_email()`。

### 5.11.6 进阶资源推荐

**📖 阅读材料：**
- [Python官方文档 - 定义函数](https://docs.python.org/zh-cn/3/tutorial/controlflow.html#defining-functions)
- [Real Python - Defining Your Own Python Function](https://realpython.com/defining-your-own-python-function/)
- [PEP 8 - 函数和变量命名](https://peps.python.org/pep-0008/#function-and-variable-names)

**🎬 视频教程：**
- Corey Schafer - Python Functions
- freeCodeCamp - Python Functions Tutorial

**💻 练习平台：**
- LeetCode函数设计题
- HackerRank - Python Functions
- Codewars函数挑战

---

## 🎉 恭喜你完成第5章！

你现在已经掌握了Python最重要的特性之一：**函数**。函数是构建大型程序的基石，是将简单代码组织成强大应用的关键。

**你的进步：**
- ✅ 从编写线性代码到模块化编程
- ✅ 从重复劳动到优雅重用
- ✅ 从混乱到有序
- ✅ 从初学者向中级开发者迈进

**记住：**
> "优秀的程序员知道如何编写代码，  
> 卓越的程序员知道如何设计函数。"

现在，是时候将你学到的知识应用到实践中了。完成练习题，编写自己的函数，为下一章的学习做好准备！

**💪 继续加油！编程之路上，你并不孤单！**

---

## 附录A：练习题参考答案

<details>
<summary>点击展开查看部分答案（建议先自己尝试）</summary>

### 基础练习答案示例

**1. 问候函数**
```python
def greet(name):
    print(f"Hello, {name}!")
```

**2. 求最大值**
```python
def find_max(a, b):
    if a > b:
        return a
    else:
        return b
    # 或使用三元表达式: return a if a > b else b
```

**3. 判断奇偶**
```python
def is_even(number):
    return number % 2 == 0
```

**4. 计算阶乘**
```python
def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

**5. 字符串反转**
```python
def reverse_string(text):
    return text[::-1]
```

*更多答案请参考配套代码仓库*

</details>

---

## 附录B：函数设计速查表

### 函数定义模板

```python
def function_name(param1, param2, *args, default_param=None, **kwargs):
    """
    简短描述函数功能
    
    详细说明（可选）
    
    参数:
        param1 (type): 参数1描述
        param2 (type): 参数2描述
        *args: 可变位置参数
        default_param (type, optional): 默认参数。默认为None
        **kwargs: 可变关键字参数
    
    返回:
        type: 返回值描述
    
    异常:
        ValueError: 何时抛出
        TypeError: 何时抛出
    
    示例:
        >>> function_name(1, 2)
        3
    """
    # 1. 参数验证
    if param1 < 0:
        raise ValueError("param1 must be positive")
    
    # 2. 核心逻辑
    result = param1 + param2
    
    # 3. 返回结果
    return result
```

### 常用函数模式

```python
# 1. 工厂函数
def create_something(config):
    def something(x):
        return x * config
    return something

# 2. 验证函数
def validate_input(value, validator_func):
    if not validator_func(value):
        raise ValueError("Validation failed")
    return value

# 3. 转换函数
def transform_data(data, *transformers):
    for transformer in transformers:
        data = transformer(data)
    return data

# 4. 过滤函数
def filter_items(items, predicate):
    return [item for item in items if predicate(item)]
```

---

**📌 本章完 | 下一章：第6章 - 模块与包管理**

*"函数是程序员的工具箱，掌握它，你就能构建任何东西！"*
