# 第4章：控制流程精通

> 控制流程是程序的骨架，决定了代码的执行顺序和逻辑。掌握控制流程，就掌握了程序设计的核心。

---

## 📖 本章导读

在前面的章节中，我们学习了Python的变量、数据类型和运算符——这些是程序的"零件"。现在，我们要学习如何用控制流程把这些零件组装成有生命力的程序。

**本章你将学到：**
- ✅ 条件判断的5种方式（从基础到高级）
- ✅ 循环的艺术：for、while及其最佳实践
- ✅ 强大的辅助工具：range、enumerate、zip
- ✅ 推导式：一行代码创建复杂数据结构
- ✅ 10+个实用循环模式（覆盖90%日常需求）
- ✅ 3个经典案例：九九乘法表、斐波那契数列、质数筛选
- ✅ 循环优化技巧：让你的代码快10倍

💡 **章节悬念**：你知道吗？Python的for循环有一个隐藏的`else`子句，99%的初学者都不知道它的妙用！

---

## 4.1 条件判断：程序的决策者

### 4.1.1 为什么需要条件判断？

想象一下：你开发了一个登录系统，需要验证用户输入的密码是否正确。没有条件判断，程序只能执行固定的流程；有了条件判断，程序才能根据不同情况做出不同反应。

```python
# 没有条件判断的世界（错误示例）
password = input("请输入密码: ")
print("登录成功")  # 无论密码对错都显示成功？

# 有条件判断的真实世界
password = input("请输入密码: ")
if password == "python123":
    print("✅ 登录成功")
else:
    print("❌ 密码错误")
```

### 4.1.2 基础if语句

**语法结构：**
```python
if 条件表达式:
    代码块  # 条件为True时执行
```

**关键规则：**
1. 条件表达式后必须有冒号 `:`
2. 代码块必须缩进（通常4个空格）
3. Python用缩进而非大括号 `{}` 表示代码块

**示例1：年龄检查**
```python
age = 18

if age >= 18:
    print("你是成年人")
    print("可以投票")
    print("享有完全民事行为能力")

print("程序继续执行")  # 无论条件真假都会执行
```

**示例2：会员折扣**
```python
is_vip = True
price = 100

if is_vip:
    price = price * 0.8  # VIP享受8折
    print(f"VIP优惠价: {price}元")
```

**示例3：登录验证**
```python
username = "admin"
password = "123456"

if username == "admin" and password == "123456":
    print("✅ 登录成功")
    print("欢迎回来，管理员！")
```

**示例4：温度预警系统**
```python
temperature = 42  # 摄氏度

if temperature > 40:
    print("⚠️ 高温预警！")
    print("请注意防暑降温")
    print("避免户外活动")
```

**示例5：库存检查**
```python
stock = 5
order_quantity = 3

if stock >= order_quantity:
    print(f"✅ 库存充足，可以发货")
    print(f"当前库存：{stock}件")
    print(f"订单数量：{order_quantity}件")
```

**示例6：分数等级判断**
```python
exam_score = 95

if exam_score >= 90:
    print("🏆 优秀！继续保持！")
```

**⚡ 常见错误警示**
```python
# ❌ 错误1：忘记冒号
if age >= 18  # SyntaxError: invalid syntax
    print("成年人")

# ❌ 错误2：缩进错误
if age >= 18:
print("成年人")  # IndentationError

# ❌ 错误3：使用赋值符号=而非比较符号==
if age = 18:  # SyntaxError
    print("成年人")

# ✅ 正确写法
if age == 18:
    print("刚满18岁")
```

### 4.1.3 if-else双分支结构

当需要"要么这样，要么那样"的逻辑时，使用`if-else`：

```python
temperature = 25

if temperature > 30:
    print("天气很热，开空调")
else:
    print("天气不热，省电费")
```

**示例3：正负数判断**
```python
number = -5

if number >= 0:
    print(f"{number} 是非负数")
else:
    print(f"{number} 是负数")
```

**示例4：考试及格判断**
```python
score = 58

if score >= 60:
    print("✅ 恭喜你，考试及格！")
    result = "通过"
else:
    print("❌ 很遗憾，考试不及格")
    result = "需要补考"

print(f"考试结果：{result}")
```

**示例5：判断奇偶数**
```python
number = int(input("请输入一个整数: "))

if number % 2 == 0:
    print(f"{number} 是偶数")
else:
    print(f"{number} 是奇数")
```

**示例6：折扣计算**
```python
total_amount = 350

if total_amount >= 300:
    discount = total_amount * 0.2  # 满300减20%
    final_price = total_amount - discount
    print(f"✨ 满减优惠：{discount}元")
    print(f"实付金额：{final_price}元")
else:
    print(f"实付金额：{total_amount}元")
    print(f"再购{300 - total_amount}元可享受8折优惠")
```

**示例7：用户权限检查**
```python
is_admin = False

if is_admin:
    print("🔑 管理员权限")
    print("可以执行：创建、修改、删除操作")
else:
    print("👤 普通用户权限")
    print("可以执行：查看操作")
```

### 4.1.4 if-elif-else多分支结构

处理多个互斥条件时，使用`if-elif-else`：

```python
score = 85

if score >= 90:
    grade = "优秀"
elif score >= 80:
    grade = "良好"
elif score >= 70:
    grade = "中等"
elif score >= 60:
    grade = "及格"
else:
    grade = "不及格"

print(f"你的成绩等级是: {grade}")
```

**⚠️ 重要特性：**
- 条件从上到下依次检查
- 只要有一个条件为True，就执行对应代码块并跳出
- `else`是可选的，可以省略

**示例2：季节判断**
```python
month = 3

if month in [12, 1, 2]:
    season = "冬季"
elif month in [3, 4, 5]:
    season = "春季"
elif month in [6, 7, 8]:
    season = "夏季"
elif month in [9, 10, 11]:
    season = "秋季"
else:
    season = "无效月份"

print(f"{month}月是{season}")
```

**示例3：BMI指数判断**
```python
weight = 70  # kg
height = 1.75  # m
bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "体重过轻"
    advice = "建议增加营养摄入"
elif bmi < 24:
    category = "正常范围"
    advice = "继续保持健康生活方式"
elif bmi < 28:
    category = "超重"
    advice = "建议控制饮食，适量运动"
else:
    category = "肥胖"
    advice = "建议咨询医生，制定减肥计划"

print(f"BMI指数：{bmi:.2f}")
print(f"体重类别：{category}")
print(f"健康建议：{advice}")
```

**示例4：税收计算**
```python
income = 8000  # 月收入

if income <= 5000:
    tax = 0
    rate = "0%"
elif income <= 8000:
    tax = (income - 5000) * 0.03
    rate = "3%"
elif income <= 17000:
    tax = 90 + (income - 8000) * 0.1
    rate = "10%"
elif income <= 30000:
    tax = 990 + (income - 17000) * 0.2
    rate = "20%"
else:
    tax = 3590 + (income - 30000) * 0.25
    rate = "25%"

print(f"月收入：{income}元")
print(f"税率：{rate}")
print(f"应缴税额：{tax:.2f}元")
print(f"税后收入：{income - tax:.2f}元")
```

**示例5：星期判断**
```python
day_num = 3

if day_num == 1:
    day = "星期一"
elif day_num == 2:
    day = "星期二"
elif day_num == 3:
    day = "星期三"
elif day_num == 4:
    day = "星期四"
elif day_num == 5:
    day = "星期五"
elif day_num == 6:
    day = "星期六"
elif day_num == 7:
    day = "星期日"
else:
    day = "无效输入"

print(f"今天是{day}")
```

**示例6：水费阶梯价格**
```python
water_usage = 25  # 立方米

if water_usage <= 10:
    price_per_unit = 2.5
    total = water_usage * price_per_unit
elif water_usage <= 20:
    total = 10 * 2.5 + (water_usage - 10) * 3.5
    price_per_unit = "2.5/3.5"
else:
    total = 10 * 2.5 + 10 * 3.5 + (water_usage - 20) * 5.0
    price_per_unit = "2.5/3.5/5.0"

print(f"用水量：{water_usage}立方米")
print(f"单价：{price_per_unit}元/立方米")
print(f"水费总计：{total}元")
```

### 4.1.5 嵌套条件语句

条件语句可以嵌套，但建议不超过3层：

```python
age = 25
has_license = True
has_car = False

if age >= 18:
    if has_license:
        if has_car:
            print("可以自己开车")
        else:
            print("有驾照但没车，可以租车")
    else:
        print("年龄够了，赶紧去考驾照")
else:
    print("未成年，不能驾驶")
```

**✅ 优化建议：使用逻辑运算符简化嵌套**
```python
# 更好的写法
if age >= 18 and has_license and has_car:
    print("可以自己开车")
elif age >= 18 and has_license:
    print("有驾照但没车，可以租车")
elif age >= 18:
    print("年龄够了，赶紧去考驾照")
else:
    print("未成年，不能驾驶")
```

### 4.1.6 条件表达式（三元运算符）

当条件逻辑简单时，可以用一行代码完成：

**语法：**
```python
值1 if 条件 else 值2
```

**示例：**
```python
# 传统写法
age = 20
if age >= 18:
    status = "成年人"
else:
    status = "未成年人"

# 三元运算符（更简洁）
status = "成年人" if age >= 18 else "未成年人"

# 实用案例
max_value = a if a > b else b  # 取较大值
min_value = a if a < b else b  # 取较小值

# 嵌套使用（不推荐，可读性差）
sign = "正数" if num > 0 else "负数" if num < 0 else "零"
```

**应用场景：**
```python
# 场景1：设置默认值
username = input("请输入用户名: ") or "匿名用户"

# 场景2：动态生成消息
items_count = 5
message = f"你有{items_count}个{'商品' if items_count == 1 else '商品'}"

# 场景3：字符串处理
status = "active"
status_text = "激活" if status == "active" else "停用"

# 场景4：数值选择
a, b = 10, 20
max_value = a if a > b else b  # 取较大值
min_value = a if a < b else b  # 取较小值

# 场景5：列表元素选择
scores = [85, 90, 78]
result = "优秀" if all(s >= 80 for s in scores) else "需要加油"

# 场景6：函数参数默认值
def greet(name=None):
    name = name if name else "访客"
    print(f"你好, {name}!")

# 场景7：处理空值
data = None
safe_data = data if data is not None else []

# 场景8：颜色选择
is_error = True
color = "red" if is_error else "green"
```

### 4.1.7 match-case结构模式匹配（Python 3.10+）

Python 3.10引入了类似其他语言`switch-case`的结构：

**基础用法：**
```python
def http_status_message(status_code):
    match status_code:
        case 200:
            return "OK - 请求成功"
        case 404:
            return "Not Found - 页面不存在"
        case 500:
            return "Internal Server Error - 服务器错误"
        case 403:
            return "Forbidden - 禁止访问"
        case _:  # 默认情况（类似default）
            return "Unknown Status"

print(http_status_message(200))  # OK - 请求成功
print(http_status_message(999))  # Unknown Status
```

**匹配多个值：**
```python
def is_weekend(day):
    match day:
        case "Saturday" | "Sunday":
            return True
        case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
            return False
        case _:
            return None

print(is_weekend("Saturday"))  # True
```

**结构化模式匹配：**
```python
def describe_point(point):
    match point:
        case (0, 0):
            return "原点"
        case (0, y):
            return f"Y轴上的点, y={y}"
        case (x, 0):
            return f"X轴上的点, x={x}"
        case (x, y):
            return f"普通点 ({x}, {y})"

print(describe_point((0, 0)))    # 原点
print(describe_point((0, 5)))    # Y轴上的点, y=5
print(describe_point((3, 4)))    # 普通点 (3, 4)
```

### 4.1.8 真值测试：Python中的True和False

Python中，以下值在布尔上下文中被视为`False`：
- `False`（布尔假）
- `None`（空值）
- `0`、`0.0`、`0j`（数值零）
- `""`（空字符串）
- `[]`、`()`、`{}`、`set()`（空容器）

其他所有值都被视为`True`。

**实用技巧：**
```python
# ✅ Pythonic方式检查列表是否为空
items = []
if not items:  # 推荐
    print("列表为空")

if len(items) == 0:  # 不推荐
    print("列表为空")

# ✅ 检查字符串是否有值
name = input("请输入姓名: ")
if name:  # 推荐
    print(f"你好, {name}")
else:
    print("你好, 访客")

# ✅ 检查None
value = None
if value is None:  # 推荐（使用is）
    print("值为None")

if value == None:  # 不推荐（使用==）
    print("值为None")
```

### 4.1.9 短路求值

逻辑运算符`and`和`or`具有短路特性：

```python
# and：第一个为False时，不会计算第二个
def expensive_check():
    print("执行了昂贵的检查")
    return True

is_valid = False
result = is_valid and expensive_check()  # expensive_check不会执行
print(result)  # False

# or：第一个为True时，不会计算第二个
is_admin = True
result = is_admin or expensive_check()  # expensive_check不会执行
print(result)  # True

# 实用场景：避免空指针错误
data = None
# if data and data.get("key"):  # 安全：data为None时不会调用get
#     print(data["key"])
```

### 4.1.10 条件判断最佳实践

**1. 避免多层嵌套（不超过3层）**
```python
# ❌ 不好：嵌套太深
if condition1:
    if condition2:
        if condition3:
            if condition4:
                do_something()

# ✅ 好：提前返回
if not condition1:
    return
if not condition2:
    return
if not condition3:
    return
if not condition4:
    return
do_something()
```

**2. 使用德摩根定律简化逻辑**
```python
# ❌ 不好：复杂的否定
if not (is_admin or is_moderator):
    print("无权限")

# ✅ 好：德摩根定律转换
if not is_admin and not is_moderator:
    print("无权限")
```

**3. 比较None用`is`而非`==`**
```python
# ✅ 正确
if value is None:
    pass

# ❌ 不推荐
if value == None:
    pass
```

---

## 4.2 循环结构：重复的艺术

### 4.2.1 为什么需要循环？

想象一下打印1到100的数字，如果没有循环：
```python
print(1)
print(2)
print(3)
# ... 重复100次？
```

有了循环：
```python
for i in range(1, 101):
    print(i)
```

### 4.2.2 for循环：遍历序列的利器

**基本语法：**
```python
for 变量 in 可迭代对象:
    循环体
```

**示例1：遍历列表**
```python
fruits = ["苹果", "香蕉", "橙子"]

for fruit in fruits:
    print(f"我喜欢{fruit}")

# 输出：
# 我喜欢苹果
# 我喜欢香蕉
# 我喜欢橙子
```

**示例2：遍历字符串**
```python
for char in "Python":
    print(char)

# 输出：P y t h o n（每个字符一行）
```

**示例3：遍历字典**
```python
person = {"name": "Alice", "age": 25, "job": "Engineer"}

# 方式1：遍历键
for key in person:
    print(f"{key}: {person[key]}")

# 方式2：遍历键值对（推荐）
for key, value in person.items():
    print(f"{key}: {value}")

# 方式3：只遍历值
for value in person.values():
    print(value)
```

### 4.2.3 range()函数详解

`range()`生成整数序列，是for循环的好伙伴。

**三种形式：**
```python
# range(stop) - 从0到stop-1
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# range(start, stop) - 从start到stop-1
for i in range(2, 6):
    print(i)  # 2, 3, 4, 5

# range(start, stop, step) - 指定步长
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# 倒序
for i in range(10, 0, -1):
    print(i)  # 10, 9, 8, ..., 1

# 负数范围
for i in range(-5, 5):
    print(i)  # -5, -4, ..., 4
```

**⚠️ 常见误区：**
```python
# range(5) 生成 0, 1, 2, 3, 4（不包含5）
# 这是计算机科学的零基索引传统

# range是惰性的，不会立即生成所有数字
r = range(1000000)  # 几乎不占用内存
print(type(r))  # <class 'range'>

# 如果需要列表，显式转换
numbers = list(range(5))  # [0, 1, 2, 3, 4]
```

**实用案例：**
```python
# 生成平方数列表
squares = []
for i in range(1, 11):
    squares.append(i ** 2)
print(squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 计算总和
total = 0
for i in range(1, 101):
    total += i
print(f"1到100的和: {total}")  # 5050
```

### 4.2.4 enumerate()：带索引的遍历

当需要同时获取索引和值时，`enumerate()`比`range(len())`更优雅。

**基础用法：**
```python
fruits = ["苹果", "香蕉", "橙子"]

# ❌ 不推荐：使用索引
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# ✅ 推荐：使用enumerate
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# 输出：
# 0: 苹果
# 1: 香蕉
# 2: 橙子
```

**指定起始索引：**
```python
fruits = ["苹果", "香蕉", "橙子"]

for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# 输出：
# 1. 苹果
# 2. 苹果
# 3. 橙子
```

**实用案例：生成编号列表**
```python
students = ["Alice", "Bob", "Charlie", "David"]

for rank, student in enumerate(students, start=1):
    print(f"第{rank}名: {student}")

# 输出：
# 第1名: Alice
# 第2名: Bob
# 第3名: Charlie
# 第4名: David
```

### 4.2.5 zip()：并行遍历多个序列

`zip()`可以同时遍历多个序列，将对应位置的元素打包成元组。

**基础用法：**
```python
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
jobs = ["Engineer", "Designer", "Manager"]

for name, age, job in zip(names, ages, jobs):
    print(f"{name}, {age}岁, {job}")

# 输出：
# Alice, 25岁, Engineer
# Bob, 30岁, Designer
# Charlie, 35岁, Manager
```

**⚠️ 长度不一致时：**
```python
list1 = [1, 2, 3, 4]
list2 = ['a', 'b', 'c']

for num, char in zip(list1, list2):
    print(num, char)

# 输出（以最短的为准）：
# 1 a
# 2 b
# 3 c
```

**实用案例：创建字典**
```python
keys = ["name", "age", "city"]
values = ["Alice", 25, "Beijing"]

person = dict(zip(keys, values))
print(person)  # {'name': 'Alice', 'age': 25, 'city': 'Beijing'}
```

**zip()的逆操作：解包**
```python
pairs = [(1, 'a'), (2, 'b'), (3, 'c')]

numbers, letters = zip(*pairs)
print(numbers)  # (1, 2, 3)
print(letters)  # ('a', 'b', 'c')
```

### 4.2.6 while循环：条件驱动的重复

当不知道循环次数，只知道循环条件时，使用`while`。

**基本语法：**
```python
while 条件表达式:
    循环体
```

**示例1：计数循环**
```python
count = 0
while count < 5:
    print(f"计数: {count}")
    count += 1

# 输出：
# 计数: 0
# 计数: 1
# 计数: 2
# 计数: 3
# 计数: 4
```

**示例2：用户输入验证**
```python
password = ""
while password != "python123":
    password = input("请输入密码: ")
    if password != "python123":
        print("密码错误，请重试")

print("✅ 密码正确，登录成功！")
```

**示例3：菜单循环**
```python
while True:
    print("\n===== 菜单 =====")
    print("1. 选项A")
    print("2. 选项B")
    print("3. 退出")
    
    choice = input("请选择 (1-3): ")
    
    if choice == "1":
        print("你选择了选项A")
    elif choice == "2":
        print("你选择了选项B")
    elif choice == "3":
        print("再见！")
        break
    else:
        print("无效选择，请重试")
```

**⚠️ 警惕无限循环：**
```python
# ❌ 错误：忘记修改循环变量
count = 0
while count < 5:
    print(count)
    # 忘记了 count += 1，会一直打印0

# ✅ 正确：确保循环条件最终会变为False
count = 0
while count < 5:
    print(count)
    count += 1
```

### 4.2.7 break：提前跳出循环

`break`立即终止整个循环。

**示例1：查找第一个偶数**
```python
numbers = [1, 3, 5, 2, 7, 9]

for num in numbers:
    if num % 2 == 0:
        print(f"找到第一个偶数: {num}")
        break
else:
    print("没有找到偶数")

# 输出：找到第一个偶数: 2
```

**示例2：退出多层循环**
```python
# 使用标志变量
found = False
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for row in matrix:
    for num in row:
        if num == 5:
            print(f"找到了: {num}")
            found = True
            break
    if found:
        break
```

### 4.2.8 continue：跳过当前迭代

`continue`跳过本次循环剩余代码，直接进入下一次迭代。

**示例1：跳过偶数**
```python
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)

# 输出：1, 3, 5, 7, 9（只打印奇数）
```

**示例2：跳过空字符串**
```python
names = ["Alice", "", "Bob", "", "Charlie"]

for name in names:
    if not name:
        continue
    print(f"Hello, {name}!")

# 输出：
# Hello, Alice!
# Hello, Bob!
# Hello, Charlie!
```

**break vs continue对比：**
```python
# break：立即终止循环
for i in range(10):
    if i == 5:
        break
    print(i)  # 0, 1, 2, 3, 4

# continue：跳过当前，继续下一次
for i in range(10):
    if i == 5:
        continue
    print(i)  # 0, 1, 2, 3, 4, 6, 7, 8, 9（跳过5）
```

### 4.2.9 循环的else子句：隐藏的宝藏

Python循环有一个很少人知道的特性：`else`子句。

**规则：**
- 循环正常结束（没有break）时，执行else子句
- 循环被break打断时，不执行else子句

**示例1：判断质数**
```python
num = 17
is_prime = True

for i in range(2, num):
    if num % i == 0:
        print(f"{num}不是质数，因为能被{i}整除")
        is_prime = False
        break
else:
    # 循环正常结束，说明没有找到因数
    print(f"{num}是质数")

# 输出：17是质数
```

**使用else简化：**
```python
num = 17

for i in range(2, num):
    if num % i == 0:
        print(f"{num}不是质数")
        break
else:
    print(f"{num}是质数")
```

**示例2：查找元素**
```python
items = ["apple", "banana", "cherry"]
target = "grape"

for item in items:
    if item == target:
        print(f"找到了: {target}")
        break
else:
    print(f"没有找到: {target}")

# 输出：没有找到: grape
```

### 4.2.10 嵌套循环

循环可以嵌套使用，常用于处理多维数据。

**示例1：九九乘法表**
```python
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}×{i}={i*j:2d}", end="  ")
    print()  # 换行

# 输出：
# 1×1= 1  
# 1×2= 2  2×2= 4  
# 1×3= 3  2×3= 6  3×3= 9  
# ...
```

**示例2：矩阵遍历**
```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    for num in row:
        print(num, end=" ")
    print()

# 输出：
# 1 2 3
# 4 5 6
# 7 8 9
```

**示例3：生成所有组合**
```python
colors = ["红", "蓝", "绿"]
sizes = ["S", "M", "L"]

for color in colors:
    for size in sizes:
        print(f"{color}-{size}")

# 输出：
# 红-S
# 红-M
# 红-L
# 蓝-S
# ...
```

---

## 4.3 推导式：一行代码的魔法

### 4.3.1 为什么需要推导式？

推导式是Python的一大特色，能用一行代码完成复杂的数据处理。

**对比：**
```python
# 传统方式：创建平方数列表
squares = []
for i in range(10):
    squares.append(i ** 2)

# 推导式：一行搞定
squares = [i ** 2 for i in range(10)]
```

### 4.3.2 列表推导式

**基本语法：**
```python
[表达式 for 变量 in 可迭代对象]
```

**示例1：数字平方**
```python
squares = [x ** 2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

**示例2：字符串转大写**
```python
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(upper_words)  # ['HELLO', 'WORLD', 'PYTHON']
```

**带条件的推导式：**
```python
# 语法：[表达式 for 变量 in 可迭代对象 if 条件]

# 筛选偶数
even_numbers = [x for x in range(20) if x % 2 == 0]
print(even_numbers)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# 筛选长单词
words = ["hi", "hello", "hey", "goodbye"]
long_words = [word for word in words if len(word) > 3]
print(long_words)  # ['hello', 'goodbye']
```

**条件表达式推导式：**
```python
# 语法：[表达式1 if 条件 else 表达式2 for 变量 in 可迭代对象]

# 奇数变负，偶数不变
numbers = [x if x % 2 == 0 else -x for x in range(10)]
print(numbers)  # [0, -1, 2, -3, 4, -5, 6, -7, 8, -9]
```

**嵌套推导式：**
```python
# 二维列表扁平化
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(flat)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 生成坐标对
coordinates = [(x, y) for x in range(3) for y in range(3)]
print(coordinates)
# [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)]

# 创建乘法表矩阵
multiplication_table = [[i * j for j in range(1, 10)] for i in range(1, 10)]
```

### 4.3.3 字典推导式

**基本语法：**
```python
{键表达式: 值表达式 for 变量 in 可迭代对象}
```

**示例1：创建字典**
```python
# 数字到平方的映射
squares_dict = {x: x ** 2 for x in range(6)}
print(squares_dict)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# 字符串到长度的映射
words = ["apple", "banana", "cherry"]
length_dict = {word: len(word) for word in words}
print(length_dict)  # {'apple': 5, 'banana': 6, 'cherry': 6}
```

**示例2：反转字典**
```python
original = {"a": 1, "b": 2, "c": 3}
reversed_dict = {v: k for k, v in original.items()}
print(reversed_dict)  # {1: 'a', 2: 'b', 3: 'c'}
```

**带条件的字典推导式：**
```python
# 筛选成绩优秀的学生
scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95}
excellent = {name: score for name, score in scores.items() if score >= 90}
print(excellent)  # {'Bob': 92, 'David': 95}
```

### 4.3.4 集合推导式

**基本语法：**
```python
{表达式 for 变量 in 可迭代对象}
```

**示例：**
```python
# 字符串长度集合（自动去重）
words = ["apple", "banana", "cherry", "date", "fig"]
lengths = {len(word) for word in words}
print(lengths)  # {3, 5, 6}（自动去重且无序）

# 提取首字母
first_letters = {word[0] for word in words}
print(first_letters)  # {'a', 'b', 'c', 'd', 'f'}
```

### 4.3.5 生成器表达式预告

**语法：**用圆括号`()`而非方括号`[]`

```python
# 列表推导式：立即计算，占用内存
squares_list = [x ** 2 for x in range(1000000)]  # 占用大量内存

# 生成器表达式：惰性计算，节省内存
squares_gen = (x ** 2 for x in range(1000000))  # 几乎不占用内存

# 使用时才计算
for square in squares_gen:
    if square > 1000:
        print(square)
        break
```

💡 **悬念**：生成器表达式可以节省700倍内存！我们将在第12章详细学习生成器的强大功能。

---

## 4.4 实用循环模式：15+常见场景

### 模式1：累加器模式

**基础示例：**
```python
# 计算总和
total = 0
for num in [10, 20, 30, 40, 50]:
    total += num
print(f"总和: {total}")  # 150

# Python内置sum()更简洁
total = sum([10, 20, 30, 40, 50])
```

**实际应用场景：**
```python
# 场景1：计算购物车总价
shopping_cart = [
    {"name": "商品A", "price": 99.9, "quantity": 2},
    {"name": "商品B", "price": 49.5, "quantity": 3},
    {"name": "商品C", "price": 199.0, "quantity": 1}
]

total_price = 0
for item in shopping_cart:
    total_price += item["price"] * item["quantity"]
print(f"购物车总价: {total_price}元")

# 场景2：计算加权平均分
scores = [("数学", 90, 0.3), ("语文", 85, 0.3), ("英语", 88, 0.4)]
weighted_sum = 0
weight_total = 0

for subject, score, weight in scores:
    weighted_sum += score * weight
    weight_total += weight

avg_score = weighted_sum / weight_total
print(f"加权平均分: {avg_score:.2f}")

# 场景3：累积利息计算
principal = 10000  # 本金
rate = 0.05  # 年利率
years = 5

for year in range(1, years + 1):
    interest = principal * rate
    principal += interest
    print(f"第{year}年末本息和: {principal:.2f}元")
```

### 模式2：计数器模式

**基础示例：**
```python
# 统计偶数个数
count = 0
for num in range(1, 21):
    if num % 2 == 0:
        count += 1
print(f"偶数个数: {count}")  # 10
```

**实际应用场景：**
```python
# 场景1：统计文件中的单词数
text = """Python is a high-level programming language.
It is widely used for web development, data analysis, and AI."""

word_count = 0
for line in text.split('\n'):
    word_count += len(line.split())
print(f"总单词数: {word_count}")

# 场景2：统计各类字符数量
password = "P@ssw0rd123!"
digit_count = 0
upper_count = 0
lower_count = 0
special_count = 0

for char in password:
    if char.isdigit():
        digit_count += 1
    elif char.isupper():
        upper_count += 1
    elif char.islower():
        lower_count += 1
    else:
        special_count += 1

print(f"数字: {digit_count}, 大写: {upper_count}, 小写: {lower_count}, 特殊字符: {special_count}")

# 场景3：统计成绩分布
scores = [85, 92, 78, 95, 88, 76, 90, 82, 91, 87]
grade_distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

for score in scores:
    if score >= 90:
        grade_distribution["A"] += 1
    elif score >= 80:
        grade_distribution["B"] += 1
    elif score >= 70:
        grade_distribution["C"] += 1
    elif score >= 60:
        grade_distribution["D"] += 1
    else:
        grade_distribution["F"] += 1

for grade, count in grade_distribution.items():
    print(f"{grade}: {count}人")
```

### 模式3：最大值/最小值查找

**基础示例：**
```python
numbers = [3, 7, 2, 9, 1, 5]

# 方式1：循环查找
max_value = numbers[0]
for num in numbers:
    if num > max_value:
        max_value = num

# 方式2：内置函数（推荐）
max_value = max(numbers)
min_value = min(numbers)
```

**实际应用场景：**
```python
# 场景1：找出最热销的产品
products = [
    {"name": "产品A", "sales": 1500},
    {"name": "产品B", "sales": 2300},
    {"name": "产品C", "sales": 1800},
    {"name": "产品D", "sales": 2100}
]

best_product = products[0]
for product in products:
    if product["sales"] > best_product["sales"]:
        best_product = product

print(f"最热销产品: {best_product['name']}, 销量: {best_product['sales']}")

# 场景2：找出温度最高和最低的城市
cities = {
    "北京": 28,
    "上海": 32,
    "广州": 35,
    "深圳": 34,
    "成都": 30
}

hottest_city = max(cities, key=cities.get)
coldest_city = min(cities, key=cities.get)

print(f"最热城市: {hottest_city} ({cities[hottest_city]}°C)")
print(f"最冷城市: {coldest_city} ({cities[coldest_city]}°C)")

# 场景3：找出最长和最短的字符串
words = ["apple", "banana", "cherry", "date", "elderberry"]

longest = max(words, key=len)
shortest = min(words, key=len)

print(f"最长单词: {longest} ({len(longest)}个字母)")
print(f"最短单词: {shortest} ({len(shortest)}个字母)")
```

### 模式4：过滤器模式

**基础示例：**
```python
# 筛选大于5的数字
numbers = [3, 7, 2, 9, 1, 5, 8]
filtered = []
for num in numbers:
    if num > 5:
        filtered.append(num)

# 推荐：列表推导式
filtered = [num for num in numbers if num > 5]

# 或使用filter()
filtered = list(filter(lambda x: x > 5, numbers))
```

**实际应用场景：**
```python
# 场景1：筛选合格产品
products = [
    {"name": "产品A", "quality_score": 95},
    {"name": "产品B", "quality_score": 78},
    {"name": "产品C", "quality_score": 88},
    {"name": "产品D", "quality_score": 65}
]

qualified = [p for p in products if p["quality_score"] >= 80]
print("合格产品：", [p["name"] for p in qualified])

# 场景2：过滤有效邮箱
emails = ["user@example.com", "invalid-email", "admin@site.org", "test@"]
valid_emails = [email for email in emails if "@" in email and "." in email.split("@")[-1]]
print("有效邮箱：", valid_emails)

# 场景3：筛选活跃用户
users = [
    {"name": "Alice", "last_login_days": 2},
    {"name": "Bob", "last_login_days": 45},
    {"name": "Charlie", "last_login_days": 5},
    {"name": "David", "last_login_days": 60}
]

active_users = [u for u in users if u["last_login_days"] <= 30]
print(f"活跃用户数：{len(active_users)}")
```

### 模式5：映射器模式

**基础示例：**
```python
# 将所有数字翻倍
numbers = [1, 2, 3, 4, 5]
doubled = []
for num in numbers:
    doubled.append(num * 2)

# 推荐：列表推导式
doubled = [num * 2 for num in numbers]

# 或使用map()
doubled = list(map(lambda x: x * 2, numbers))
```

**实际应用场景：**
```python
# 场景1：价格批量调整
prices = [99.9, 199.0, 49.5, 299.0]
discounted_prices = [price * 0.8 for price in prices]  # 8折
print("打折后价格：", discounted_prices)

# 场景2：温度单位转换（摄氏度转华氏度）
celsius_temps = [0, 10, 20, 30, 37]
fahrenheit_temps = [c * 9/5 + 32 for c in celsius_temps]
for c, f in zip(celsius_temps, fahrenheit_temps):
    print(f"{c}°C = {f}°F")

# 场景3：用户名标准化
usernames = ["Alice", "bob", "CHARLIE", "david"]
normalized = [name.lower() for name in usernames]
print("标准化用户名：", normalized)

# 场景4：数据脱敏
phone_numbers = ["13812345678", "13998765432", "13711112222"]
masked = [phone[:3] + "****" + phone[-4:] for phone in phone_numbers]
print("脱敏后：", masked)
```

### 模式6：分组模式

**基础示例：**
```python
# 将数字按奇偶分组
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
odd = []
even = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print(f"奇数: {odd}")    # [1, 3, 5, 7, 9]
print(f"偶数: {even}")   # [2, 4, 6, 8]
```

**实际应用场景：**
```python
# 场景1：按年龄段分组
people = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 17},
    {"name": "Charlie", "age": 35},
    {"name": "David", "age": 15},
    {"name": "Eve", "age": 28}
]

minors = []
adults = []
seniors = []

for person in people:
    if person["age"] < 18:
        minors.append(person["name"])
    elif person["age"] < 60:
        adults.append(person["name"])
    else:
        seniors.append(person["name"])

print(f"未成年人：{minors}")
print(f"成年人：{adults}")
print(f"老年人：{seniors}")

# 场景2：按首字母分组
words = ["apple", "banana", "avocado", "cherry", "apricot", "blueberry"]
groups = {}

for word in words:
    first_letter = word[0]
    if first_letter not in groups:
        groups[first_letter] = []
    groups[first_letter].append(word)

for letter, word_list in sorted(groups.items()):
    print(f"{letter.upper()}: {', '.join(word_list)}")

# 场景3：订单按状态分组
orders = [
    {"id": 1, "status": "paid"},
    {"id": 2, "status": "pending"},
    {"id": 3, "status": "paid"},
    {"id": 4, "status": "shipped"},
    {"id": 5, "status": "pending"}
]

status_groups = {}
for order in orders:
    status = order["status"]
    if status not in status_groups:
        status_groups[status] = []
    status_groups[status].append(order["id"])

for status, ids in status_groups.items():
    print(f"{status}: {ids}")
```

### 模式7：查找模式

**基础示例：**
```python
# 查找第一个满足条件的元素
numbers = [1, 3, 5, 2, 7, 9]
target = None

for num in numbers:
    if num % 2 == 0:
        target = num
        break

if target:
    print(f"找到第一个偶数: {target}")
else:
    print("没有找到偶数")
```

**实际应用场景：**
```python
# 场景1：查找库存充足的仓库
warehouses = [
    {"name": "仓库A", "stock": 50},
    {"name": "仓库B", "stock": 150},
    {"name": "仓库C", "stock": 80},
]

required_stock = 100
suitable_warehouse = None

for warehouse in warehouses:
    if warehouse["stock"] >= required_stock:
        suitable_warehouse = warehouse
        break

if suitable_warehouse:
    print(f"找到合适仓库：{suitable_warehouse['name']}")
else:
    print("没有找到合适的仓库")

# 场景2：线性搜索
def linear_search(arr, target):
    """线性搜索"""
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1

numbers = [10, 23, 45, 70, 11, 15]
index = linear_search(numbers, 70)
print(f"元素70的索引：{index}")

# 场景3：查找满足多个条件的记录
employees = [
    {"name": "Alice", "dept": "IT", "salary": 8000},
    {"name": "Bob", "dept": "Sales", "salary": 7000},
    {"name": "Charlie", "dept": "IT", "salary": 9000},
]

# 查找IT部门且薪资超过8500的员工
for emp in employees:
    if emp["dept"] == "IT" and emp["salary"] > 8500:
        print(f"找到符合条件的员工：{emp['name']}")
        break
else:
    print("没有找到符合条件的员工")
```

### 模式8：成对处理模式

**基础示例：**
```python
# 处理相邻元素
numbers = [1, 2, 3, 4, 5]

for i in range(len(numbers) - 1):
    print(f"{numbers[i]} + {numbers[i+1]} = {numbers[i] + numbers[i+1]}")

# 输出：
# 1 + 2 = 3
# 2 + 3 = 5
# 3 + 4 = 7
# 4 + 5 = 9
```

**实际应用场景：**
```python
# 场景1：计算价格变化
prices = [100, 105, 102, 108, 110]

print("价格变化：")
for i in range(len(prices) - 1):
    change = prices[i+1] - prices[i]
    percent = (change / prices[i]) * 100
    symbol = "📈" if change > 0 else "📉" if change < 0 else "➡️"
    print(f"第{i+1}天 -> 第{i+2}天: {symbol} {change:+.2f} ({percent:+.2f}%)")

# 场景2：检测递增序列
numbers = [1, 3, 5, 7, 9]
is_increasing = True

for i in range(len(numbers) - 1):
    if numbers[i] >= numbers[i+1]:
        is_increasing = False
        break

print("是否严格递增：", is_increasing)

# 场景3：字符串差异对比
text1 = "Hello World"
text2 = "Hello World!"

diff_positions = []
min_len = min(len(text1), len(text2))

for i in range(min_len):
    if text1[i] != text2[i]:
        diff_positions.append(i)

print(f"差异位置：{diff_positions}")
```

### 模式9：滑动窗口模式

**基础示例：**
```python
# 计算移动平均（窗口大小为3）
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
window_size = 3

for i in range(len(numbers) - window_size + 1):
    window = numbers[i:i+window_size]
    average = sum(window) / window_size
    print(f"窗口{window}的平均值: {average:.2f}")
```

**实际应用场景：**
```python
# 场景1：股票移动平均线（MA）
stock_prices = [100, 102, 105, 103, 107, 110, 108, 112, 115]
window_size = 5

print("5日移动平均线：")
for i in range(len(stock_prices) - window_size + 1):
    window = stock_prices[i:i+window_size]
    ma = sum(window) / window_size
    print(f"第{i+window_size}天 MA5: {ma:.2f}")

# 场景2：滑动窗口最大值
def sliding_window_maximum(nums, k):
    """找出每个窗口的最大值"""
    result = []
    for i in range(len(nums) - k + 1):
        window_max = max(nums[i:i+k])
        result.append(window_max)
    return result

numbers = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
print("滑动窗口最大值：", sliding_window_maximum(numbers, k))

# 场景3：字符串中最长不重复子串
def longest_substring_without_repeat(s):
    """滑动窗口找最长不重复子串"""
    max_len = 0
    start = 0
    char_index = {}
    
    for end in range(len(s)):
        if s[end] in char_index and char_index[s[end]] >= start:
            start = char_index[s[end]] + 1
        
        char_index[s[end]] = end
        max_len = max(max_len, end - start + 1)
    
    return max_len

print("最长不重复子串长度：", longest_substring_without_repeat("abcabcbb"))  # 3
```

### 模式10：去重模式

**基础示例：**
```python
# 保持顺序去重
items = [1, 2, 2, 3, 1, 4, 3, 5]
unique = []

for item in items:
    if item not in unique:
        unique.append(item)

print(unique)  # [1, 2, 3, 4, 5]

# 或使用dict.fromkeys（更高效）
unique = list(dict.fromkeys(items))
```

**实际应用场景：**
```python
# 场景1：去重保持顺序的用户列表
visitors = ["Alice", "Bob", "Alice", "Charlie", "Bob", "David"]
unique_visitors = list(dict.fromkeys(visitors))
print("独立访客：", unique_visitors)

# 场景2：去重并统计频率
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
word_freq = {}

for word in words:
    word_freq[word] = word_freq.get(word, 0) + 1

print("词频统计：")
for word, freq in word_freq.items():
    print(f"{word}: {freq}次")

# 场景3：集合操作
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

# 交集
intersection = list(set(list1) & set(list2))
print("交集：", intersection)

# 并集
union = list(set(list1) | set(list2))
print("并集：", union)

# 差集
difference = list(set(list1) - set(list2))
print("差集：", difference)
```

### 模式11：累积模式

**基础示例：**
```python
# 累积和（每个位置的和）
numbers = [1, 2, 3, 4, 5]
cumulative = []
total = 0

for num in numbers:
    total += num
    cumulative.append(total)

print(cumulative)  # [1, 3, 6, 10, 15]

# 使用itertools.accumulate（Python 3.2+）
from itertools import accumulate
cumulative = list(accumulate(numbers))
```

**实际应用场景：**
```python
# 场景1：每月累计销售额
monthly_sales = [10000, 12000, 15000, 11000, 13000]
cumulative_sales = []
total = 0

print("累计销售额：")
for month, sales in enumerate(monthly_sales, 1):
    total += sales
    cumulative_sales.append(total)
    print(f"第{month}月累计：{total}元")

# 场景2：跑步里程累积
daily_distance = [5.2, 6.0, 5.5, 7.0, 6.5, 8.0, 5.0]  # 公里

cumulative_distance = []
total_distance = 0

for day, distance in enumerate(daily_distance, 1):
    total_distance += distance
    cumulative_distance.append(total_distance)
    print(f"第{day}天累计：{total_distance:.1f}公里")

# 场景3：累积乘积
numbers = [2, 3, 4, 5]
cumulative_product = []
product = 1

for num in numbers:
    product *= num
    cumulative_product.append(product)

print("累积乘积：", cumulative_product)  # [2, 6, 24, 120]
```

### 模式12：批处理模式

**基础示例：**
```python
# 分批处理数据
data = list(range(1, 21))
batch_size = 5

for i in range(0, len(data), batch_size):
    batch = data[i:i+batch_size]
    print(f"批次{i//batch_size + 1}: {batch}")

# 输出：
# 批次1: [1, 2, 3, 4, 5]
# 批次2: [6, 7, 8, 9, 10]
# 批次3: [11, 12, 13, 14, 15]
# 批次4: [16, 17, 18, 19, 20]
```

**实际应用场景：**
```python
# 场景1：大数据批量处理
def process_large_dataset(data, batch_size=100):
    """批量处理大数据集"""
    total_batches = (len(data) + batch_size - 1) // batch_size
    
    for i in range(0, len(data), batch_size):
        batch = data[i:i+batch_size]
        batch_num = i // batch_size + 1
        
        # 模拟处理
        print(f"处理批次 {batch_num}/{total_batches} ({len(batch)}条记录)")
        
        # 实际处理逻辑
        processed = [item * 2 for item in batch]
    
    print("处理完成！")

# 测试
data = list(range(1, 251))
process_large_dataset(data, batch_size=50)

# 场景2：API批量请求
user_ids = list(range(1, 101))
batch_size = 10

print("批量获取用户信息：")
for i in range(0, len(user_ids), batch_size):
    batch_ids = user_ids[i:i+batch_size]
    print(f"请求用户 {batch_ids[0]}-{batch_ids[-1]}")
    # API请求模拟
    # response = api.get_users(batch_ids)

# 场景3：文件分块读取
def read_file_in_chunks(filename, chunk_size=1024):
    """分块读取大文件"""
    with open(filename, 'r') as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            # 处理块
            yield chunk

# 使用（示例）
# for chunk in read_file_in_chunks('large_file.txt'):
#     process(chunk)
```

### 模式13：转换模式

**基础示例：**
```python
# 数据类型转换
str_numbers = ["1", "2", "3", "4", "5"]
int_numbers = [int(s) for s in str_numbers]
print(int_numbers)  # [1, 2, 3, 4, 5]
```

**实际应用场景：**
```python
# 场景1：CSV数据解析
csv_data = "Alice,25,Engineer\nBob,30,Designer\nCharlie,28,Manager"

employees = []
for line in csv_data.split('\n'):
    name, age, position = line.split(',')
    employees.append({
        "name": name,
        "age": int(age),
        "position": position
    })

for emp in employees:
    print(emp)

# 场景2：坐标点转换
coordinates_str = ["(1,2)", "(3,4)", "(5,6)"]
coordinates = []

for coord_str in coordinates_str:
    x, y = coord_str.strip("()").split(",")
    coordinates.append((int(x), int(y)))

print("坐标点：", coordinates)

# 场景3：单位转换
distances_km = [10, 25, 50, 100]
distances_miles = [km * 0.621371 for km in distances_km]

for km, miles in zip(distances_km, distances_miles):
    print(f"{km}公里 = {miles:.2f}英里")
```

### 模式14：拉链模式（Zip Pattern）

**基础示例：**
```python
# 并行遍历多个列表
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["Beijing", "Shanghai", "Guangzhou"]

for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age}岁, 来自{city}")
```

**实际应用场景：**
```python
# 场景1：对比两个版本的差异
version1 = [1.0, 1.1, 1.2, 1.3]
version2 = [1.0, 1.2, 1.2, 1.4]

print("版本差异对比：")
for v1, v2 in zip(version1, version2):
    if v1 != v2:
        print(f"  {v1} -> {v2} (变更)")
    else:
        print(f"  {v1} (无变化)")

# 场景2：矩阵转置
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

transposed = list(zip(*matrix))
for row in transposed:
    print(row)

# 场景3：创建键值对
keys = ["name", "age", "email"]
values = ["Alice", 28, "alice@example.com"]

user_dict = dict(zip(keys, values))
print("用户信息：", user_dict)
```

### 模式15：验证模式

**基础示例：**
```python
# 验证所有元素是否满足条件
numbers = [2, 4, 6, 8, 10]

all_even = True
for num in numbers:
    if num % 2 != 0:
        all_even = False
        break

print("全是偶数：", all_even)

# 使用内置函数
all_even = all(num % 2 == 0 for num in numbers)
```

**实际应用场景：**
```python
# 场景1：表单验证
form_data = {
    "username": "alice123",
    "email": "alice@example.com",
    "password": "Passw0rd!",
    "age": 25
}

validation_errors = []

# 用户名验证
if len(form_data["username"]) < 6:
    validation_errors.append("用户名至少6个字符")

# 邮箱验证
if "@" not in form_data["email"]:
    validation_errors.append("邮箱格式不正确")

# 密码验证
password = form_data["password"]
if not any(c.isupper() for c in password):
    validation_errors.append("密码必须包含大写字母")
if not any(c.isdigit() for c in password):
    validation_errors.append("密码必须包含数字")

# 年龄验证
if form_data["age"] < 18:
    validation_errors.append("年龄必须大于18岁")

if validation_errors:
    print("验证失败：")
    for error in validation_errors:
        print(f"  - {error}")
else:
    print("✅ 验证通过")

# 场景2：数据完整性检查
records = [
    {"id": 1, "name": "Alice", "score": 85},
    {"id": 2, "name": "", "score": 90},  # 名字缺失
    {"id": 3, "name": "Charlie", "score": -5},  # 分数异常
]

print("数据完整性检查：")
for record in records:
    issues = []
    
    if not record.get("name"):
        issues.append("名字缺失")
    if record.get("score", 0) < 0 or record.get("score", 0) > 100:
        issues.append("分数异常")
    
    if issues:
        print(f"记录 {record['id']}: ❌ {', '.join(issues)}")
    else:
        print(f"记录 {record['id']}: ✅ 正常")

# 场景3：权限验证
user = {"role": "admin", "permissions": ["read", "write", "delete"]}
required_permissions = ["read", "write"]

has_all_permissions = all(perm in user["permissions"] for perm in required_permissions)

if has_all_permissions:
    print("✅ 权限验证通过")
else:
    print("❌ 权限不足")
```

---
    batch = data[i:i+batch_size]
    print(f"批次{i//batch_size + 1}: {batch}")

# 输出：
# 批次1: [1, 2, 3, 4, 5]
# 批次2: [6, 7, 8, 9, 10]
# 批次3: [11, 12, 13, 14, 15]
# 批次4: [16, 17, 18, 19, 20]
```

---

## 4.5 经典案例：从基础到进阶

### 案例1：九九乘法表

**需求**：打印整齐的九九乘法表。

**实现1：基础版**
```python
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}×{i}={i*j}", end="\t")
    print()

# 输出：
# 1×1=1	
# 1×2=2	2×2=4	
# 1×3=3	2×3=6	3×3=9	
# ...
```

**实现2：对齐优化版**
```python
for i in range(1, 10):
    for j in range(1, i + 1):
        product = i * j
        print(f"{j}×{i}={product:2d}", end="  ")
    print()

# 输出（数字右对齐）：
# 1×1= 1  
# 1×2= 2  2×2= 4  
# 1×3= 3  2×3= 6  3×3= 9  
# ...
```

**实现3：完整美化版**
```python
print("=" * 50)
print("九九乘法表".center(50))
print("=" * 50)

for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}×{i}={i*j:2d}", end="  ")
    print()

print("=" * 50)
```

**实现4：使用推导式**
```python
table = [
    "  ".join(f"{j}×{i}={i*j:2d}" for j in range(1, i + 1))
    for i in range(1, 10)
]

for row in table:
    print(row)
```

**实现5：完整正方形版（9×9）**
```python
print("完整正方形九九乘法表：")
print("=" * 72)

for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i}×{j}={i*j:2d}", end="  ")
    print()

print("=" * 72)
```

**实现6：右上角三角形版**
```python
print("右上角三角形九九乘法表：")

for i in range(1, 10):
    # 打印前导空格
    print("      " * (i - 1), end="")
    # 打印乘法表达式
    for j in range(i, 10):
        print(f"{i}×{j}={i*j:2d}", end="  ")
    print()
```

**实现7：带颜色标记的版本（标记平方数）**
```python
print("九九乘法表（平方数用★标记）：")

for i in range(1, 10):
    for j in range(1, i + 1):
        product = i * j
        # 检查是否为完全平方数
        is_square = int(product ** 0.5) ** 2 == product
        marker = "★" if is_square else " "
        print(f"{marker}{j}×{i}={product:2d}", end="  ")
    print()
```

**实现8：函数封装版**
```python
def print_multiplication_table(max_num=9, style="triangle"):
    """
    打印乘法表
    
    参数:
        max_num: 最大数字（默认9）
        style: 风格，'triangle'（三角）或'square'（正方形）
    """
    print(f"{max_num}×{max_num} 乘法表 ({style})")
    print("=" * (max_num * 8))
    
    if style == "triangle":
        for i in range(1, max_num + 1):
            for j in range(1, i + 1):
                print(f"{j}×{i}={i*j:2d}", end="  ")
            print()
    elif style == "square":
        for i in range(1, max_num + 1):
            for j in range(1, max_num + 1):
                print(f"{i}×{j}={i*j:2d}", end="  ")
            print()
    
    print("=" * (max_num * 8))

# 使用
print_multiplication_table(9, "triangle")
print_multiplication_table(12, "square")  # 可以扩展到12×12
```

**算法分析：**
- **时间复杂度**：O(n²)，需要遍历两层循环
- **空间复杂度**：O(1)，只需常量空间（如果生成列表则为O(n²)）
- **优化点**：使用推导式可以使代码更简洁，但性能相近

### 案例2：斐波那契数列

**需求**：生成前n个斐波那契数（1, 1, 2, 3, 5, 8, ...）

**规律**：F(n) = F(n-1) + F(n-2)，F(1) = F(2) = 1

**实现1：循环生成**
```python
def fibonacci(n):
    """生成前n个斐波那契数"""
    if n <= 0:
        return []
    elif n == 1:
        return [1]
    
    fib = [1, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    
    return fib

print(fibonacci(10))  # [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
```

**实现2：只用两个变量（节省空间）**
```python
def fibonacci_print(n):
    """打印前n个斐波那契数"""
    a, b = 1, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()

fibonacci_print(10)  # 1 1 2 3 5 8 13 21 34 55
```

**实现3：生成器版本（最优雅）**
```python
def fibonacci_generator(n):
    """生成斐波那契数列"""
    a, b = 1, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# 使用
for num in fibonacci_generator(10):
    print(num, end=" ")
# 输出：1 1 2 3 5 8 13 21 34 55
```

**实现4：递归版本（教学用，效率低）**
```python
def fib_recursive(n):
    """递归计算第n个斐波那契数"""
    if n <= 2:
        return 1
    return fib_recursive(n-1) + fib_recursive(n-2)

# 生成前10个
fib_list = [fib_recursive(i) for i in range(1, 11)]
print(fib_list)  # [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
```

**⚠️ 性能对比：**
```python
import time

# 测试递归版本（慢）
start = time.time()
result = fib_recursive(35)
print(f"递归版本耗时: {time.time() - start:.4f}秒")

# 测试循环版本（快）
start = time.time()
result = fibonacci(35)
print(f"循环版本耗时: {time.time() - start:.6f}秒")

# 输出：
# 递归版本耗时: 3.2145秒
# 循环版本耗时: 0.000012秒（快27万倍！）
```

**实现5：带记忆化的递归版本（优化递归）**
```python
def fibonacci_memo(n, memo={}):
    """带记忆化的递归斐波那契"""
    if n in memo:
        return memo[n]
    if n <= 2:
        return 1
    
    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)
    return memo[n]

# 生成前10个
fib_list = [fibonacci_memo(i) for i in range(1, 11)]
print(fib_list)  # [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]

# 性能测试：记忆化后效率大幅提升
start = time.time()
result = fibonacci_memo(100)
print(f"记忆化递归耗时: {time.time() - start:.6f}秒")
```

**实现6：使用矩阵快速幂（最快）**
```python
def fibonacci_matrix(n):
    """使用矩阵快速幂计算斐波那契数列"""
    def matrix_multiply(a, b):
        """2x2矩阵相乘"""
        return [
            [a[0][0]*b[0][0] + a[0][1]*b[1][0], a[0][0]*b[0][1] + a[0][1]*b[1][1]],
            [a[1][0]*b[0][0] + a[1][1]*b[1][0], a[1][0]*b[0][1] + a[1][1]*b[1][1]]
        ]
    
    def matrix_power(matrix, n):
        """矩阵快速幂"""
        if n == 1:
            return matrix
        if n % 2 == 0:
            half = matrix_power(matrix, n // 2)
            return matrix_multiply(half, half)
        else:
            return matrix_multiply(matrix, matrix_power(matrix, n - 1))
    
    if n <= 0:
        return 0
    if n <= 2:
        return 1
    
    base_matrix = [[1, 1], [1, 0]]
    result_matrix = matrix_power(base_matrix, n - 1)
    return result_matrix[0][0]

# 测试：计算第1000个斐波那契数（普通递归无法完成）
print(f"第1000个斐波那契数的位数：{len(str(fibonacci_matrix(1000)))}")
```

**实现7：找出小于N的所有斐波那契数**
```python
def fibonacci_less_than(max_value):
    """生成所有小于max_value的斐波那契数"""
    fib_list = []
    a, b = 1, 1
    
    while a < max_value:
        fib_list.append(a)
        a, b = b, a + b
    
    return fib_list

print(fibonacci_less_than(1000))
# [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987]
```

**实现8：斐波那契螺旋可视化（进阶）**
```python
def fibonacci_spiral(n):
    """生成斐波那契数列并计算螺旋的坐标"""
    fib = fibonacci(n)
    
    print("斐波那契螺旋参数：")
    for i, num in enumerate(fib, 1):
        radius = num
        angle = i * 137.5  # 黄金角度
        print(f"第{i}个: 值={num}, 半径={radius}, 角度={angle:.1f}°")

fibonacci_spiral(10)
```

**算法分析总结：**

| 实现方式 | 时间复杂度 | 空间复杂度 | 适用场景 |
|---------|-----------|-----------|---------|
| 朴素递归 | O(2^n) | O(n) | 教学演示 |
| 循环迭代 | O(n) | O(n) | 一般应用 |
| 空间优化循环 | O(n) | O(1) | 内存受限 |
| 记忆化递归 | O(n) | O(n) | 中等规模 |
| 矩阵快速幂 | O(log n) | O(log n) | 大规模计算 |
| 生成器 | O(n) | O(1) | 流式处理 |

**实际应用场景：**
1. **自然界模拟**：植物叶片排列、花瓣数量
2. **算法设计**：斐波那契堆、斐波那契搜索
3. **金融分析**：斐波那契回调线
4. **艺术设计**：黄金螺旋、构图比例

### 案例3：质数筛选（埃拉托斯特尼筛法）

**需求**：找出1到100之间的所有质数。

**实现1：暴力法**
```python
def is_prime(n):
    """判断n是否为质数"""
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

primes = [num for num in range(2, 101) if is_prime(num)]
print(f"找到{len(primes)}个质数:")
print(primes)
```

**实现2：优化判断（只需检查到√n）**
```python
import math

def is_prime_optimized(n):
    """优化的质数判断"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # 只需检查到√n
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

primes = [num for num in range(2, 101) if is_prime_optimized(num)]
print(primes)
```

**实现3：埃拉托斯特尼筛法（最高效）**
```python
def sieve_of_eratosthenes(limit):
    """埃拉托斯特尼筛法找质数"""
    # 创建布尔数组，初始都标记为质数
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False  # 0和1不是质数
    
    for i in range(2, int(math.sqrt(limit)) + 1):
        if is_prime[i]:
            # 标记i的所有倍数为合数
            for j in range(i*i, limit + 1, i):
                is_prime[j] = False
    
    # 返回所有质数
    return [num for num in range(limit + 1) if is_prime[num]]

primes = sieve_of_eratosthenes(100)
print(f"1-100的质数({len(primes)}个):")
print(primes)

# 输出：
# 1-100的质数(25个):
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
```

**性能对比：**
```python
import time

# 测试不同方法找10000以内的质数
limit = 10000

# 方法1：暴力法
start = time.time()
primes1 = [num for num in range(2, limit) if is_prime(num)]
time1 = time.time() - start

# 方法2：优化判断
start = time.time()
primes2 = [num for num in range(2, limit) if is_prime_optimized(num)]
time2 = time.time() - start

# 方法3：筛法
start = time.time()
primes3 = sieve_of_eratosthenes(limit)
time3 = time.time() - start

print(f"暴力法: {time1:.4f}秒")
print(f"优化判断: {time2:.4f}秒")
print(f"筛法: {time3:.4f}秒")

# 输出：
# 暴力法: 5.2341秒
# 优化判断: 0.0542秒（快97倍）
# 筛法: 0.0089秒（快588倍）
```

**实现4：区间筛法（分段筛选）**
```python
def segmented_sieve(low, high):
    """分段筛法：找出[low, high]区间内的质数"""
    import math
    
    # 先用普通筛法找出sqrt(high)以内的质数
    limit = int(math.sqrt(high)) + 1
    base_primes = sieve_of_eratosthenes(limit)
    
    # 创建区间布尔数组
    size = high - low + 1
    is_prime = [True] * size
    
    # 用基础质数筛选区间
    for p in base_primes:
        # 找到p在区间内的第一个倍数
        start = max(p * p, ((low + p - 1) // p) * p)
        
        for j in range(start, high + 1, p):
            is_prime[j - low] = False
    
    # 返回区间内的质数
    return [i + low for i in range(size) if is_prime[i] and i + low >= 2]

# 找出10000到10100之间的质数
primes = segmented_sieve(10000, 10100)
print(f"10000-10100之间的质数：{primes}")
```

**实现5：使用生成器（节省内存）**
```python
def prime_generator(limit):
    """生成器版本：逐个生成质数"""
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, limit + 1):
        if is_prime[i]:
            yield i
            # 标记i的倍数为合数
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False

# 使用生成器
print("前20个质数：")
for i, prime in enumerate(prime_generator(100), 1):
    print(prime, end=" ")
    if i >= 20:
        break
```

**实现6：孪生质数（相差2的质数对）**
```python
def find_twin_primes(limit):
    """找出所有孪生质数对"""
    primes = sieve_of_eratosthenes(limit)
    twin_primes = []
    
    for i in range(len(primes) - 1):
        if primes[i + 1] - primes[i] == 2:
            twin_primes.append((primes[i], primes[i + 1]))
    
    return twin_primes

twins = find_twin_primes(100)
print(f"100以内的孪生质数对({len(twins)}对)：")
print(twins)
# [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31), (41, 43), (59, 61), (71, 73)]
```

**实现7：梅森质数检测**
```python
def is_mersenne_prime(p):
    """
    检测梅森质数：形如2^p - 1的质数
    使用Lucas-Lehmer测试
    """
    if not is_prime_optimized(p):
        return False
    
    mersenne = 2 ** p - 1
    
    # Lucas-Lehmer测试
    s = 4
    for _ in range(p - 2):
        s = (s * s - 2) % mersenne
    
    return s == 0

# 找出前几个梅森质数
print("前8个梅森质数的指数p：")
mersenne_ps = []
for p in range(2, 20):
    if is_mersenne_prime(p):
        mersenne_ps.append(p)
        print(f"p={p}, 梅森数=2^{p}-1 = {2**p - 1}")
```

**实现8：质因数分解**
```python
def prime_factorization(n):
    """质因数分解"""
    factors = []
    d = 2
    
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    
    if n > 1:
        factors.append(n)
    
    return factors

# 测试
for num in [12, 60, 100, 2023]:
    factors = prime_factorization(num)
    print(f"{num} = {' × '.join(map(str, factors))}")

# 输出：
# 12 = 2 × 2 × 3
# 60 = 2 × 2 × 3 × 5
# 100 = 2 × 2 × 5 × 5
# 2023 = 7 × 17 × 17
```

**实现9：统计质数分布**
```python
def prime_distribution(limit, interval=10):
    """统计质数在各个区间的分布"""
    primes = sieve_of_eratosthenes(limit)
    
    print(f"质数分布统计（区间大小：{interval}）")
    print("=" * 50)
    
    for start in range(0, limit, interval):
        end = min(start + interval, limit)
        count = sum(1 for p in primes if start <= p < end)
        bar = "█" * count
        print(f"{start:4d}-{end:4d}: {bar} ({count}个)")

prime_distribution(100, 10)
```

**算法分析总结：**

| 实现方式 | 时间复杂度 | 空间复杂度 | 适用场景 |
|---------|-----------|-----------|---------|
| 暴力法 | O(n²) | O(1) | n < 1000 |
| √n优化 | O(n√n) | O(1) | n < 10000 |
| 埃氏筛法 | O(n log log n) | O(n) | n < 10^7 |
| 区间筛法 | O((b-a)log log b) | O(√b + (b-a)) | 大区间查询 |
| 生成器 | O(n log log n) | O(n) | 流式处理 |

**质数的实际应用：**
1. **密码学**：RSA加密算法的基础
2. **哈希表**：选择质数大小减少冲突
3. **随机数生成**：线性同余法的模数选择
4. **音乐理论**：音阶划分与和声理论

---

## 4.6 循环优化技巧

### 技巧1：避免在循环中修改列表

**❌ 错误示例：**
```python
numbers = [1, 2, 3, 4, 5, 6]

# 错误：遍历时删除元素会导致索引混乱
for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        del numbers[i]  # IndexError

# 错误：直接遍历时删除
for num in numbers:
    if num % 2 == 0:
        numbers.remove(num)  # 会跳过元素
```

**✅ 正确方法：**
```python
# 方法1：列表推导式（推荐）
numbers = [1, 2, 3, 4, 5, 6]
numbers = [n for n in numbers if n % 2 != 0]

# 方法2：遍历副本
numbers = [1, 2, 3, 4, 5, 6]
for num in numbers[:]:  # numbers[:]创建副本
    if num % 2 == 0:
        numbers.remove(num)

# 方法3：倒序删除
numbers = [1, 2, 3, 4, 5, 6]
for i in range(len(numbers) - 1, -1, -1):
    if numbers[i] % 2 == 0:
        del numbers[i]
```

### 技巧2：减少循环内部的计算

**❌ 低效代码：**
```python
result = []
for i in range(1000):
    # len()在每次循环都被调用
    if i < len(some_long_list):
        result.append(i)
```

**✅ 优化后：**
```python
result = []
list_length = len(some_long_list)  # 提前计算
for i in range(1000):
    if i < list_length:
        result.append(i)
```

### 技巧3：使用局部变量加速

**❌ 慢：**
```python
import math

for i in range(100000):
    x = math.sqrt(i)  # 每次都查找math.sqrt
```

**✅ 快：**
```python
import math

sqrt = math.sqrt  # 局部变量
for i in range(100000):
    x = sqrt(i)
```

### 技巧4：用内置函数替代循环

**❌ 慢：**
```python
# 循环求和
total = 0
for num in numbers:
    total += num
```

**✅ 快：**
```python
# 内置sum()更快
total = sum(numbers)
```

**常用内置函数：**
- `sum()` - 求和
- `max()` / `min()` - 最大/最小值
- `any()` / `all()` - 任一/全部为真
- `sorted()` - 排序
- `reversed()` - 反转

### 技巧5：生成器节省内存

**❌ 占用大量内存：**
```python
# 创建100万个数的列表
squares = [x ** 2 for x in range(1000000)]
```

**✅ 节省内存：**
```python
# 生成器表达式
squares = (x ** 2 for x in range(1000000))

# 使用时才计算
for square in squares:
    if square > 1000:
        break
```

### 技巧6：提前break跳出

```python
# ✅ 找到就停止
for item in large_list:
    if item == target:
        found = True
        break  # 立即停止

# ❌ 继续无意义的遍历
found = False
for item in large_list:
    if item == target:
        found = True  # 找到了但继续遍历
```

### 技巧7：合并多个循环

**❌ 多次遍历：**
```python
# 第一次遍历
total = 0
for num in numbers:
    total += num

# 第二次遍历
max_val = numbers[0]
for num in numbers:
    if num > max_val:
        max_val = num
```

**✅ 一次遍历：**
```python
total = 0
max_val = numbers[0]

for num in numbers:
    total += num
    if num > max_val:
        max_val = num
```

### 技巧8：用集合加速查找

**❌ 列表查找慢（O(n)）：**
```python
valid_items = [1, 2, 3, 4, 5]  # 列表

for item in large_list:
    if item in valid_items:  # 每次O(n)
        process(item)
```

**✅ 集合查找快（O(1)）：**
```python
valid_items = {1, 2, 3, 4, 5}  # 集合

for item in large_list:
    if item in valid_items:  # 每次O(1)
        process(item)
```

---

## 4.7 综合实战练习

### 练习1：FizzBuzz游戏

**题目**：打印1到100的数字，但遇到3的倍数打印"Fizz"，5的倍数打印"Buzz"，15的倍数打印"FizzBuzz"。

**参考答案：**
```python
for i in range(1, 101):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
```

### 练习2：回文数判断

**题目**：判断一个数字是否为回文数（正读反读都一样）。

**参考答案：**
```python
def is_palindrome(n):
    """判断是否为回文数"""
    s = str(n)
    return s == s[::-1]

# 测试
for num in [121, 123, 1221, 12321]:
    print(f"{num}: {is_palindrome(num)}")

# 输出：
# 121: True
# 123: False
# 1221: True
# 12321: True
```

### 练习3：数字金字塔

**题目**：打印数字金字塔。

**参考答案：**
```python
def print_pyramid(n):
    """打印n层数字金字塔"""
    for i in range(1, n + 1):
        # 打印空格
        print(" " * (n - i), end="")
        # 打印数字（升序）
        for j in range(1, i + 1):
            print(j, end="")
        # 打印数字（降序）
        for j in range(i - 1, 0, -1):
            print(j, end="")
        print()

print_pyramid(5)

# 输出：
#     1
#    121
#   12321
#  1234321
# 123454321
```

### 练习4：完数判断

**题目**：完数是指等于其所有因子（不含自身）之和的数，如6=1+2+3。找出1000以内的所有完数。

**参考答案：**
```python
def is_perfect(n):
    """判断是否为完数"""
    if n < 2:
        return False
    
    # 找所有因子
    factors = [1]
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            factors.append(i)
            if i != n // i:
                factors.append(n // i)
    
    return sum(factors) == n

# 找1000以内的完数
perfect_numbers = [n for n in range(1, 1001) if is_perfect(n)]
print(f"1000以内的完数: {perfect_numbers}")

# 输出：1000以内的完数: [6, 28, 496]
```

### 练习5：猜数字游戏（综合应用）

```python
import random

def guess_number_game():
    """猜数字游戏"""
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print("=" * 50)
    print("🎮 猜数字游戏")
    print("我想了一个1到100的数字，你有7次机会猜中！")
    print("=" * 50)
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"\n第{attempts + 1}次猜测，请输入: "))
            
            if guess < 1 or guess > 100:
                print("⚠️ 请输入1到100之间的数字！")
                continue
            
            attempts += 1
            
            if guess < secret:
                print("📉 太小了！")
            elif guess > secret:
                print("📈 太大了！")
            else:
                print(f"\n🎉 恭喜你猜对了！答案是{secret}")
                print(f"你用了{attempts}次机会")
                
                # 评价
                if attempts <= 3:
                    print("⭐⭐⭐ 太厉害了！")
                elif attempts <= 5:
                    print("⭐⭐ 不错哦！")
                else:
                    print("⭐ 继续加油！")
                return
            
            remaining = max_attempts - attempts
            print(f"还剩{remaining}次机会")
            
        except ValueError:
            print("❌ 请输入有效的数字！")
    
    print(f"\n😔 游戏结束！答案是{secret}")

# 运行游戏
guess_number_game()
```

### 练习6：阶乘计算

**题目**（难度：⭐）：计算n的阶乘（n! = 1×2×3×...×n）

**参考答案：**
```python
def factorial(n):
    """计算阶乘"""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# 测试
for i in range(1, 8):
    print(f"{i}! = {factorial(i)}")
```

### 练习7：找出最长单词

**题目**（难度：⭐）：从一个句子中找出最长的单词。

**参考答案：**
```python
def find_longest_word(sentence):
    """找出最长的单词"""
    words = sentence.split()
    longest = ""
    
    for word in words:
        if len(word) > len(longest):
            longest = word
    
    return longest

sentence = "Python programming is fun and interesting"
print(f"最长的单词是: {find_longest_word(sentence)}")
# 输出：最长的单词是: interesting
```

### 练习8：数字反转

**题目**（难度：⭐）：将一个整数的数字反转，如123变成321。

**参考答案：**
```python
def reverse_number(n):
    """反转数字"""
    result = 0
    while n > 0:
        digit = n % 10  # 取最后一位
        result = result * 10 + digit
        n //= 10  # 去掉最后一位
    return result

print(reverse_number(123))   # 321
print(reverse_number(1000))  # 1
print(reverse_number(12345)) # 54321
```

### 练习9：统计字符频率

**题目**（难度：⭐⭐）：统计字符串中每个字符出现的次数。

**参考答案：**
```python
def count_characters(text):
    """统计字符频率"""
    freq = {}
    
    for char in text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    
    return freq

# 测试
text = "hello world"
freq = count_characters(text)
for char, count in sorted(freq.items()):
    print(f"'{char}': {count}次")
```

### 练习10：杨辉三角

**题目**（难度：⭐⭐）：打印n行杨辉三角。

**参考答案：**
```python
def pascal_triangle(n):
    """打印n行杨辉三角"""
    triangle = []
    
    for i in range(n):
        row = [1] * (i + 1)
        
        for j in range(1, i):
            row[j] = triangle[i-1][j-1] + triangle[i-1][j]
        
        triangle.append(row)
        
        # 打印当前行（居中对齐）
        print(" " * (n - i), end="")
        for num in row:
            print(f"{num:4d}", end="")
        print()

pascal_triangle(6)

# 输出：
#      1
#     1   1
#    1   2   1
#   1   3   3   1
#  1   4   6   4   1
# 1   5  10  10   5   1
```

### 练习11：最大公约数（GCD）

**题目**（难度：⭐⭐）：使用辗转相除法求两个数的最大公约数。

**参考答案：**
```python
def gcd(a, b):
    """辗转相除法求最大公约数"""
    while b != 0:
        a, b = b, a % b
    return a

# 测试
print(f"gcd(48, 18) = {gcd(48, 18)}")  # 6
print(f"gcd(100, 75) = {gcd(100, 75)}")  # 25
print(f"gcd(17, 19) = {gcd(17, 19)}")  # 1
```

### 练习12：字符串压缩

**题目**（难度：⭐⭐）：实现字符串压缩，如"aaabbc"压缩为"a3b2c1"。

**参考答案：**
```python
def compress_string(s):
    """字符串压缩"""
    if not s:
        return ""
    
    result = ""
    current_char = s[0]
    count = 1
    
    for i in range(1, len(s)):
        if s[i] == current_char:
            count += 1
        else:
            result += current_char + str(count)
            current_char = s[i]
            count = 1
    
    # 处理最后一组
    result += current_char + str(count)
    
    return result

# 测试
print(compress_string("aaabbc"))      # a3b2c1
print(compress_string("abcdef"))      # a1b1c1d1e1f1
print(compress_string("aaaaaa"))      # a6
```

### 练习13：找出数组中的第二大数

**题目**（难度：⭐⭐）：找出列表中的第二大的数字。

**参考答案：**
```python
def second_largest(numbers):
    """找出第二大的数"""
    if len(numbers) < 2:
        return None
    
    first = second = float('-inf')
    
    for num in numbers:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    return second if second != float('-inf') else None

# 测试
print(second_largest([10, 5, 20, 8, 15]))  # 15
print(second_largest([1, 1, 1]))           # None
print(second_largest([3, 7, 7, 5]))        # 5
```

### 练习14：合并两个有序列表

**题目**（难度：⭐⭐）：合并两个已排序的列表，保持有序。

**参考答案：**
```python
def merge_sorted_lists(list1, list2):
    """合并两个有序列表"""
    result = []
    i = j = 0
    
    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    
    # 添加剩余元素
    result.extend(list1[i:])
    result.extend(list2[j:])
    
    return result

# 测试
list1 = [1, 3, 5, 7]
list2 = [2, 4, 6, 8]
print(merge_sorted_lists(list1, list2))
# [1, 2, 3, 4, 5, 6, 7, 8]
```

### 练习15：罗马数字转整数

**题目**（难度：⭐⭐⭐）：将罗马数字转换为整数。

**参考答案：**
```python
def roman_to_int(s):
    """罗马数字转整数"""
    roman_map = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    result = 0
    prev_value = 0
    
    for char in reversed(s):
        value = roman_map[char]
        if value < prev_value:
            result -= value
        else:
            result += value
        prev_value = value
    
    return result

# 测试
print(roman_to_int("III"))      # 3
print(roman_to_int("IV"))       # 4
print(roman_to_int("IX"))       # 9
print(roman_to_int("LVIII"))    # 58
print(roman_to_int("MCMXCIV"))  # 1994
```

### 练习16：螺旋矩阵

**题目**（难度：⭐⭐⭐）：生成n×n的螺旋矩阵。

**参考答案：**
```python
def generate_spiral_matrix(n):
    """生成螺旋矩阵"""
    matrix = [[0] * n for _ in range(n)]
    
    left, right = 0, n - 1
    top, bottom = 0, n - 1
    num = 1
    
    while left <= right and top <= bottom:
        # 从左到右
        for col in range(left, right + 1):
            matrix[top][col] = num
            num += 1
        top += 1
        
        # 从上到下
        for row in range(top, bottom + 1):
            matrix[row][right] = num
            num += 1
        right -= 1
        
        # 从右到左
        if top <= bottom:
            for col in range(right, left - 1, -1):
                matrix[bottom][col] = num
                num += 1
            bottom -= 1
        
        # 从下到上
        if left <= right:
            for row in range(bottom, top - 1, -1):
                matrix[row][left] = num
                num += 1
            left += 1
    
    return matrix

# 测试
matrix = generate_spiral_matrix(4)
for row in matrix:
    print(" ".join(f"{num:3d}" for num in row))

# 输出：
#   1  2  3  4
#  12 13 14  5
#  11 16 15  6
#  10  9  8  7
```

### 练习17：验证括号匹配

**题目**（难度：⭐⭐⭐）：检查字符串中的括号是否匹配。

**参考答案：**
```python
def is_valid_parentheses(s):
    """验证括号匹配"""
    stack = []
    pairs = {'(': ')', '[': ']', '{': '}'}
    
    for char in s:
        if char in pairs:  # 左括号
            stack.append(char)
        elif char in pairs.values():  # 右括号
            if not stack:
                return False
            if pairs[stack[-1]] != char:
                return False
            stack.pop()
    
    return len(stack) == 0

# 测试
print(is_valid_parentheses("()"))        # True
print(is_valid_parentheses("()[]{}"))    # True
print(is_valid_parentheses("(]"))        # False
print(is_valid_parentheses("([)]"))      # False
print(is_valid_parentheses("{[]}"))      # True
```

### 练习18：最长递增子序列长度

**题目**（难度：⭐⭐⭐）：找出最长递增子序列的长度。

**参考答案：**
```python
def longest_increasing_subsequence(nums):
    """动态规划求最长递增子序列长度"""
    if not nums:
        return 0
    
    n = len(nums)
    dp = [1] * n  # dp[i]表示以nums[i]结尾的最长递增子序列长度
    
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)

# 测试
print(longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))  # 4
print(longest_increasing_subsequence([0, 1, 0, 3, 2, 3]))           # 4
print(longest_increasing_subsequence([7, 7, 7, 7]))                 # 1
```

### 练习19：N皇后问题

**题目**（难度：⭐⭐⭐⭐）：在N×N的棋盘上放置N个皇后，使其不能相互攻击。

**参考答案：**
```python
def solve_n_queens(n):
    """N皇后问题"""
    def is_safe(board, row, col):
        """检查位置是否安全"""
        # 检查列
        for i in range(row):
            if board[i] == col:
                return False
        
        # 检查左上对角线
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i] == j:
                return False
            i -= 1
            j -= 1
        
        # 检查右上对角线
        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i] == j:
                return False
            i -= 1
            j += 1
        
        return True
    
    def backtrack(row, board, solutions):
        """回溯求解"""
        if row == n:
            solutions.append(board[:])
            return
        
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(row + 1, board, solutions)
                board[row] = -1
    
    solutions = []
    backtrack(0, [-1] * n, solutions)
    return solutions

# 测试：4皇后问题
solutions = solve_n_queens(4)
print(f"4皇后问题有{len(solutions)}个解：")

for i, solution in enumerate(solutions, 1):
    print(f"\n解{i}：")
    for row in range(4):
        line = ""
        for col in range(4):
            if solution[row] == col:
                line += "Q "
            else:
                line += ". "
        print(line)
```

### 练习20：约瑟夫环问题

**题目**（难度：⭐⭐⭐⭐）：n个人围成一圈，从第1个人开始报数，数到m的人出局，求最后剩下的人的编号。

**参考答案：**
```python
def josephus_problem(n, m):
    """约瑟夫环问题
    
    Args:
        n: 总人数
        m: 报数到m的人出局
    
    Returns:
        最后剩下的人的编号（从0开始）
    """
    # 方法1：模拟法
    def simulate(n, m):
        people = list(range(n))
        index = 0
        
        while len(people) > 1:
            # 找到要出局的人
            index = (index + m - 1) % len(people)
            print(f"第{people[index]}号出局")
            people.pop(index)
        
        return people[0]
    
    # 方法2：数学公式（递推）
    def formula(n, m):
        result = 0
        for i in range(2, n + 1):
            result = (result + m) % i
        return result
    
    print("=" * 50)
    print(f"约瑟夫环问题：{n}个人，数到{m}出局")
    print("=" * 50)
    
    # 使用模拟法
    survivor = simulate(n, m)
    print(f"\n最后剩下：第{survivor}号")
    
    # 验证：使用公式
    survivor2 = formula(n, m)
    print(f"公式验证：第{survivor2}号")
    
    return survivor

# 测试
josephus_problem(10, 3)
```

---

## 4.8 本章总结

### 核心知识点回顾

**1. 条件判断**
- ✅ `if-elif-else`：多分支决策
- ✅ 三元运算符：简洁的条件表达式
- ✅ `match-case`：结构化模式匹配（Python 3.10+）
- ✅ 真值测试：利用Python的布尔特性
- ✅ 短路求值：提高代码效率

**2. 循环结构**
- ✅ `for`循环：遍历序列（已知次数）
- ✅ `while`循环：条件驱动（未知次数）
- ✅ `break`：跳出循环
- ✅ `continue`：跳过当前迭代
- ✅ `else`子句：循环正常结束时执行

**3. 强大工具**
- ✅ `range()`：生成数字序列
- ✅ `enumerate()`：带索引遍历
- ✅ `zip()`：并行遍历多个序列

**4. 推导式**
- ✅ 列表推导式：`[expr for item in iterable if condition]`
- ✅ 字典推导式：`{k: v for item in iterable}`
- ✅ 集合推导式：`{expr for item in iterable}`
- ✅ 生成器表达式：`(expr for item in iterable)`

**5. 实用模式**
- ✅ 累加器、计数器、过滤器、映射器
- ✅ 查找、分组、去重、批处理
- ✅ 滑动窗口、累积

**6. 经典案例**
- ✅ 九九乘法表
- ✅ 斐波那契数列
- ✅ 质数筛选

**7. 优化技巧**
- ✅ 避免循环中修改列表
- ✅ 减少循环内部计算
- ✅ 使用内置函数
- ✅ 生成器节省内存
- ✅ 集合加速查找

### 学习建议

**1. 多练习**
- 每个知识点至少写3个不同的例子
- 独立完成本章所有练习题
- 尝试用多种方法解决同一问题

**2. 理解原理**
- 理解为什么要这样做
- 知道何时用哪种控制结构
- 掌握不同方法的性能差异

**3. 形成习惯**
- 优先使用推导式而非循环
- 优先使用内置函数
- 编写可读性高的代码

**4. 进阶方向**
- 💡 第12章：生成器与迭代器（深入理解惰性计算）
- 💡 第14章：并发编程（多线程/多进程/异步IO）
- 💡 第21章：性能优化（让代码快100倍）

### 下一章预告

在第5章《函数基础与应用》中，我们将学习：
- 函数的定义与调用
- 6种参数类型（位置、关键字、默认、*args、**kwargs）
- 变量作用域（LEGB规则）
- Lambda函数
- 高阶函数
- 💡 悬念：装饰器预告

**思考题**：
1. 为什么说"函数是一等公民"？
2. 什么是闭包？它有什么用？
3. 如何避免可变默认参数陷阱？

答案将在第5章揭晓！

---

## 附录：练习题答案

### 基础练习题

**1. 判断闰年**
```python
year = 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"{year}是闰年" if is_leap else f"{year}不是闰年")
```

**2. 打印偶数**
```python
for i in range(2, 21, 2):
    print(i, end=" ")
# 或
print([i for i in range(1, 21) if i % 2 == 0])
```

**3. 倒序打印列表**
```python
fruits = ["apple", "banana", "cherry"]
for fruit in reversed(fruits):
    print(fruit)
```

### 进阶练习题

**4. 水仙花数（153 = 1³ + 5³ + 3³）**
```python
narcissistic = []
for num in range(100, 1000):
    digits = [int(d) for d in str(num)]
    if sum(d ** 3 for d in digits) == num:
        narcissistic.append(num)

print(narcissistic)  # [153, 370, 371, 407]
```

**5. 最长连续递增子序列长度**
```python
def longest_increasing(nums):
    if not nums:
        return 0
    
    max_len = 1
    current_len = 1
    
    for i in range(1, len(nums)):
        if nums[i] > nums[i-1]:
            current_len += 1
            max_len = max(max_len, current_len)
        else:
            current_len = 1
    
    return max_len

print(longest_increasing([1, 3, 5, 4, 7, 8, 9]))  # 4
```

---

**🎉 恭喜你完成第4章学习！**

你现在已经掌握了Python控制流程的精髓，可以编写复杂的逻辑控制代码了。记住：**程序 = 数据结构 + 算法 + 控制流程**。现在你已经掌握了控制流程这一核心技能！

继续加油，下一章见！🚀
