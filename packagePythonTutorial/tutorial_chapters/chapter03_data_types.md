# 第3章：数据类型深入理解

> 数据类型是编程的基石,选择合适的数据类型不仅能让代码更清晰,还能显著提升程序性能。本章将深入探索Python的核心数据类型,从基础操作到高级技巧,配备大量实战案例,助你真正掌握数据类型的精髓。

---

## 📖 本章导航

- [3.1 列表（List）- Python的瑞士军刀](#31-列表list--python的瑞士军刀)
- [3.2 元组（Tuple）- 不可变的力量](#32-元组tuple--不可变的力量)
- [3.3 字典（Dict）- 键值对的魔法](#33-字典dict--键值对的魔法)
- [3.4 集合（Set）- 去重与集合运算](#34-集合set--去重与集合运算)
- [3.5 性能对比实验](#35-性能对比实验)
- [3.6 实用案例](#36-实用案例)
- [3.7 练习题](#37-练习题)

---

## 3.1 列表（List）- Python的瑞士军刀

列表是Python中最常用的数据类型之一,它是一个**可变的**、**有序的**元素集合。列表就像一个可以随意调整的容器,可以存放任意类型的数据。

### 3.1.1 列表的创建与基本操作

#### 创建列表的多种方式

```python
# 方式1：使用方括号直接创建
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, [1, 2]]  # 可以包含不同类型

# 方式2：使用list()构造函数
empty_list = list()
from_string = list("Python")  # ['P', 'y', 't', 'h', 'o', 'n']
from_range = list(range(5))   # [0, 1, 2, 3, 4]
from_tuple = list((1, 2, 3))  # [1, 2, 3]

# 方式3：使用列表推导式
squares = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# 方式4：使用*运算符创建重复元素
zeros = [0] * 5  # [0, 0, 0, 0, 0]
pattern = [1, 2] * 3  # [1, 2, 1, 2, 1, 2]

print(f"水果列表: {fruits}")
print(f"从字符串创建: {from_string}")
print(f"平方数列表: {squares}")
```

**输出结果:**
```
水果列表: ['apple', 'banana', 'cherry']
从字符串创建: ['P', 'y', 't', 'h', 'o', 'n']
平方数列表: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

#### 访问列表元素

```python
fruits = ["apple", "banana", "cherry", "date", "elderberry"]

# 正向索引（从0开始）
print(fruits[0])   # apple（第一个元素）
print(fruits[2])   # cherry（第三个元素）

# 负向索引（从-1开始）
print(fruits[-1])  # elderberry（最后一个元素）
print(fruits[-2])  # date（倒数第二个元素）

# 索引越界会报错
try:
    print(fruits[10])
except IndexError as e:
    print(f"错误: {e}")  # 错误: list index out of range
```

#### 列表切片（Slicing）

切片是Python的一大特色,语法为 `list[start:stop:step]`。

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# 基本切片
print(numbers[2:5])    # [2, 3, 4]（索引2到4）
print(numbers[:3])     # [0, 1, 2]（开头到索引2）
print(numbers[7:])     # [7, 8, 9]（索引7到结尾）
print(numbers[:])      # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]（复制整个列表）

# 带步长的切片
print(numbers[::2])    # [0, 2, 4, 6, 8]（每隔一个元素）
print(numbers[1::2])   # [1, 3, 5, 7, 9]（从索引1开始每隔一个）
print(numbers[::3])    # [0, 3, 6, 9]（每隔两个元素）

# 反向切片
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]（反转列表）
print(numbers[::-2])   # [9, 7, 5, 3, 1]（反向每隔一个）
print(numbers[8:2:-1]) # [8, 7, 6, 5, 4, 3]（从索引8到索引3反向）

# 负索引切片
print(numbers[-3:])    # [7, 8, 9]（最后三个元素）
print(numbers[:-3])    # [0, 1, 2, 3, 4, 5, 6]（除了最后三个）
print(numbers[-5:-2])  # [5, 6, 7]（倒数第5到倒数第3）
```

#### 修改列表元素

```python
fruits = ["apple", "banana", "cherry", "date"]

# 修改单个元素
fruits[1] = "blueberry"
print(fruits)  # ['apple', 'blueberry', 'cherry', 'date']

# 通过切片修改多个元素
fruits[1:3] = ["blackberry", "coconut"]
print(fruits)  # ['apple', 'blackberry', 'coconut', 'date']

# 通过切片插入元素
fruits[2:2] = ["kiwi", "lemon"]
print(fruits)  # ['apple', 'blackberry', 'kiwi', 'lemon', 'coconut', 'date']

# 通过切片删除元素
fruits[1:3] = []
print(fruits)  # ['apple', 'lemon', 'coconut', 'date']
```

### 3.1.2 列表方法详解（15+个核心方法）

#### 1. append() - 在列表末尾添加元素

```python
fruits = ["apple", "banana"]
fruits.append("cherry")
print(fruits)  # ['apple', 'banana', 'cherry']

# append添加的是整个对象
fruits.append(["date", "elderberry"])
print(fruits)  # ['apple', 'banana', 'cherry', ['date', 'elderberry']]

# 常用场景：构建列表
squares = []
for i in range(5):
    squares.append(i ** 2)
print(squares)  # [0, 1, 4, 9, 16]
```

**时间复杂度:** O(1) - 平均情况下是常数时间,非常高效。

#### 2. extend() - 扩展列表（添加多个元素）

```python
fruits = ["apple", "banana"]
more_fruits = ["cherry", "date"]

# extend添加可迭代对象的每个元素
fruits.extend(more_fruits)
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

# 可以扩展任何可迭代对象
fruits.extend("ef")  # 添加字符
print(fruits)  # ['apple', 'banana', 'cherry', 'date', 'e', 'f']

# extend vs append的区别
list1 = [1, 2]
list2 = [1, 2]
list1.append([3, 4])   # [1, 2, [3, 4]]
list2.extend([3, 4])   # [1, 2, 3, 4]
print(f"append结果: {list1}")
print(f"extend结果: {list2}")
```

**时间复杂度:** O(k),其中k是被添加元素的个数。

#### 3. insert() - 在指定位置插入元素

```python
fruits = ["apple", "cherry", "date"]

# 在索引1的位置插入
fruits.insert(1, "banana")
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

# 在开头插入
fruits.insert(0, "apricot")
print(fruits)  # ['apricot', 'apple', 'banana', 'cherry', 'date']

# 索引超出范围会插入到末尾
fruits.insert(100, "elderberry")
print(fruits)  # ['apricot', 'apple', 'banana', 'cherry', 'date', 'elderberry']

# 负索引也支持
fruits.insert(-1, "fig")
print(fruits)  # ['apricot', 'apple', 'banana', 'cherry', 'date', 'fig', 'elderberry']
```

**时间复杂度:** O(n) - 需要移动插入位置之后的所有元素。

#### 4. remove() - 删除第一个匹配的元素

```python
fruits = ["apple", "banana", "cherry", "banana", "date"]

# 删除第一个"banana"
fruits.remove("banana")
print(fruits)  # ['apple', 'cherry', 'banana', 'date']

# 尝试删除不存在的元素会报错
try:
    fruits.remove("grape")
except ValueError as e:
    print(f"错误: {e}")  # 错误: list.remove(x): x not in list

# 安全删除方法
fruit_to_remove = "grape"
if fruit_to_remove in fruits:
    fruits.remove(fruit_to_remove)
else:
    print(f"{fruit_to_remove}不在列表中")
```

**时间复杂度:** O(n) - 需要搜索整个列表。

#### 5. pop() - 删除并返回指定索引的元素

```python
fruits = ["apple", "banana", "cherry", "date"]

# 删除并返回最后一个元素（默认）
last_fruit = fruits.pop()
print(f"删除的水果: {last_fruit}")  # 删除的水果: date
print(f"剩余水果: {fruits}")  # 剩余水果: ['apple', 'banana', 'cherry']

# 删除并返回指定索引的元素
first_fruit = fruits.pop(0)
print(f"删除的水果: {first_fruit}")  # 删除的水果: apple
print(f"剩余水果: {fruits}")  # 剩余水果: ['banana', 'cherry']

# 使用负索引
second_last = fruits.pop(-1)
print(f"删除的水果: {second_last}")  # 删除的水果: cherry

# pop可以用于实现栈（LIFO）
stack = []
stack.append(1)  # 压栈
stack.append(2)
stack.append(3)
print(stack.pop())  # 3（弹栈）
print(stack.pop())  # 2
```

**时间复杂度:** O(1)用于pop(),O(n)用于pop(i)。

#### 6. clear() - 清空列表

```python
fruits = ["apple", "banana", "cherry"]
print(f"清空前: {fruits}")

fruits.clear()
print(f"清空后: {fruits}")  # 清空后: []

# clear() 相当于 del fruits[:]
numbers = [1, 2, 3, 4, 5]
del numbers[:]
print(numbers)  # []
```

#### 7. index() - 查找元素第一次出现的索引

```python
fruits = ["apple", "banana", "cherry", "banana", "date"]

# 查找元素的索引
index = fruits.index("banana")
print(f"banana的索引: {index}")  # banana的索引: 1

# 从指定位置开始查找
index = fruits.index("banana", 2)
print(f"从索引2开始查找banana: {index}")  # 从索引2开始查找banana: 3

# 在指定范围内查找
index = fruits.index("cherry", 0, 4)
print(f"在索引0-4范围内查找cherry: {index}")  # 在索引0-4范围内查找cherry: 2

# 元素不存在会报错
try:
    fruits.index("grape")
except ValueError as e:
    print(f"错误: {e}")  # 错误: 'grape' is not in list

# 安全查找方法
def safe_index(lst, item):
    try:
        return lst.index(item)
    except ValueError:
        return -1

print(safe_index(fruits, "grape"))  # -1
```

#### 8. count() - 统计元素出现次数

```python
numbers = [1, 2, 3, 2, 4, 2, 5, 2]

# 统计2出现的次数
count = numbers.count(2)
print(f"2出现了{count}次")  # 2出现了4次

# 统计不存在的元素
print(numbers.count(10))  # 0

# 实用案例：统计字符串中每个字符的出现次数
text = "hello world"
char_count = {char: text.count(char) for char in set(text)}
print(char_count)  # {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1}
```

#### 9. sort() - 原地排序列表

```python
# 升序排序（默认）
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

# 降序排序
numbers.sort(reverse=True)
print(numbers)  # [9, 6, 5, 4, 3, 2, 1, 1]

# 字符串排序（按字典序）
fruits = ["banana", "apple", "cherry", "date"]
fruits.sort()
print(fruits)  # ['apple', 'banana', 'cherry', 'date']

# 使用key参数自定义排序
fruits.sort(key=len)  # 按字符串长度排序
print(fruits)  # ['date', 'apple', 'banana', 'cherry']

# 复杂对象排序
students = [
    {"name": "Alice", "age": 25, "score": 85},
    {"name": "Bob", "age": 20, "score": 92},
    {"name": "Charlie", "age": 23, "score": 78}
]

# 按年龄排序
students.sort(key=lambda x: x["age"])
print([s["name"] for s in students])  # ['Bob', 'Charlie', 'Alice']

# 按成绩降序排序
students.sort(key=lambda x: x["score"], reverse=True)
print([f"{s['name']}: {s['score']}" for s in students])
# ['Bob: 92', 'Alice: 85', 'Charlie: 78']

# 多条件排序：先按成绩降序,再按年龄升序
students.sort(key=lambda x: (-x["score"], x["age"]))
```

**重要提示:** `sort()`是原地排序,会修改原列表,返回值是`None`。

#### 10. reverse() - 反转列表

```python
numbers = [1, 2, 3, 4, 5]
numbers.reverse()
print(numbers)  # [5, 4, 3, 2, 1]

# 注意：reverse()是原地操作,返回None
result = numbers.reverse()
print(f"返回值: {result}")  # 返回值: None

# 如果需要返回新列表,使用切片
original = [1, 2, 3, 4, 5]
reversed_list = original[::-1]
print(f"原列表: {original}")  # [1, 2, 3, 4, 5]
print(f"反转后: {reversed_list}")  # [5, 4, 3, 2, 1]

# 或使用reversed()函数
original = [1, 2, 3, 4, 5]
reversed_list = list(reversed(original))
print(reversed_list)  # [5, 4, 3, 2, 1]
```

#### 11. copy() - 浅拷贝列表

```python
# 浅拷贝
original = [1, 2, 3, 4, 5]
copied = original.copy()
copied.append(6)
print(f"原列表: {original}")  # [1, 2, 3, 4, 5]
print(f"拷贝列表: {copied}")  # [1, 2, 3, 4, 5, 6]

# copy()的多种等价方式
list1 = [1, 2, 3]
list2 = list1.copy()
list3 = list1[:]
list4 = list(list1)
print(list1 == list2 == list3 == list4)  # True
print(list1 is list2)  # False（不同对象）

# ⚠️ 浅拷贝的陷阱：嵌套列表
nested = [[1, 2], [3, 4]]
shallow_copy = nested.copy()
shallow_copy[0].append(3)
print(f"原列表: {nested}")  # [[1, 2, 3], [3, 4]]（被修改了！）
print(f"浅拷贝: {shallow_copy}")  # [[1, 2, 3], [3, 4]]

# 深拷贝解决方案
import copy
nested = [[1, 2], [3, 4]]
deep_copy = copy.deepcopy(nested)
deep_copy[0].append(3)
print(f"原列表: {nested}")  # [[1, 2], [3, 4]]（未被修改）
print(f"深拷贝: {deep_copy}")  # [[1, 2, 3], [3, 4]]
```

#### 12-15. 其他实用方法

```python
# 12. len() - 获取列表长度（内置函数）
fruits = ["apple", "banana", "cherry"]
print(len(fruits))  # 3

# 13. min() 和 max() - 获取最小值和最大值
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"最小值: {min(numbers)}")  # 最小值: 1
print(f"最大值: {max(numbers)}")  # 最大值: 9

# 字符串列表比较
fruits = ["banana", "apple", "cherry"]
print(f"字典序最小: {min(fruits)}")  # 字典序最小: apple
print(f"最短字符串: {min(fruits, key=len)}")  # 最短字符串: apple

# 14. sum() - 求和（仅适用于数值列表）
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
print(f"总和: {total}")  # 总和: 15

# 带初始值的求和
total_with_init = sum(numbers, 10)
print(f"带初始值10的总和: {total_with_init}")  # 带初始值10的总和: 25

# 15. all() 和 any() - 逻辑判断
bool_list = [True, True, True]
print(all(bool_list))  # True（所有元素都为True）

bool_list = [True, False, True]
print(all(bool_list))  # False（不是所有元素都为True）
print(any(bool_list))  # True（至少有一个元素为True）

# 实用案例：检查所有数字是否为偶数
numbers = [2, 4, 6, 8]
all_even = all(num % 2 == 0 for num in numbers)
print(f"所有数字都是偶数: {all_even}")  # True

# 检查是否存在负数
numbers = [1, 2, -3, 4]
has_negative = any(num < 0 for num in numbers)
print(f"存在负数: {has_negative}")  # True
```

### 3.1.3 列表推导式（List Comprehension）

列表推导式是Python的一大特色,它提供了一种简洁优雅的方式来创建列表。

#### 基本语法

```python
# 基本结构：[表达式 for 变量 in 可迭代对象]
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# 等价的传统写法
squares = []
for x in range(10):
    squares.append(x**2)
```

#### 带条件的列表推导式

```python
# 结构：[表达式 for 变量 in 可迭代对象 if 条件]

# 筛选偶数
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [x for x in numbers if x % 2 == 0]
print(even_numbers)  # [2, 4, 6, 8, 10]

# 偶数的平方
even_squares = [x**2 for x in numbers if x % 2 == 0]
print(even_squares)  # [4, 16, 36, 64, 100]

# 筛选正数并转为字符串
numbers = [-2, -1, 0, 1, 2]
positive_strings = [str(x) for x in numbers if x > 0]
print(positive_strings)  # ['1', '2']
```

#### 带if-else的列表推导式

```python
# 结构：[表达式1 if 条件 else 表达式2 for 变量 in 可迭代对象]

# 将奇数变为负数,偶数保持不变
numbers = [1, 2, 3, 4, 5, 6]
result = [x if x % 2 == 0 else -x for x in numbers]
print(result)  # [-1, 2, -3, 4, -5, 6]

# 替换特定值
numbers = [1, 2, 3, 2, 4, 2, 5]
replaced = [0 if x == 2 else x for x in numbers]
print(replaced)  # [1, 0, 3, 0, 4, 0, 5]

# 分类标记
scores = [85, 92, 78, 95, 88]
grades = ["优秀" if s >= 90 else "良好" if s >= 80 else "及格" for s in scores]
print(grades)  # ['良好', '优秀', '及格', '优秀', '良好']
```

#### 嵌套列表推导式

```python
# 二维列表展平
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(flattened)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 创建乘法表
multiplication_table = [[i * j for j in range(1, 6)] for i in range(1, 6)]
for row in multiplication_table:
    print(row)
# [1, 2, 3, 4, 5]
# [2, 4, 6, 8, 10]
# [3, 6, 9, 12, 15]
# [4, 8, 12, 16, 20]
# [5, 10, 15, 20, 25]

# 笛卡尔积
colors = ["红", "绿", "蓝"]
sizes = ["S", "M", "L"]
products = [f"{color}-{size}" for color in colors for size in sizes]
print(products)
# ['红-S', '红-M', '红-L', '绿-S', '绿-M', '绿-L', '蓝-S', '蓝-M', '蓝-L']

# 带条件的嵌套推导式
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
even_nums = [num for row in matrix for num in row if num % 2 == 0]
print(even_nums)  # [2, 4, 6, 8]
```

#### 字符串处理中的列表推导式

```python
# 提取大写字母
text = "Hello World Python 2024"
uppercase = [char for char in text if char.isupper()]
print(uppercase)  # ['H', 'W', 'P']

# 单词首字母大写
words = ["hello", "world", "python"]
capitalized = [word.capitalize() for word in words]
print(capitalized)  # ['Hello', 'World', 'Python']

# 分割并处理
sentence = "The quick brown fox jumps"
lengths = [len(word) for word in sentence.split()]
print(lengths)  # [3, 5, 5, 3, 5]

# 提取数字
text = "Order 123 costs $45.99 and item 789 costs $12.34"
numbers = [int(word) for word in text.split() if word.isdigit()]
print(numbers)  # [123, 789]
```

### 3.1.4 列表的高级操作

#### 列表运算符

```python
# + 运算符：连接列表
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)  # [1, 2, 3, 4, 5, 6]

# * 运算符：重复列表
repeated = [0] * 5
print(repeated)  # [0, 0, 0, 0, 0]

pattern = [1, 2] * 3
print(pattern)  # [1, 2, 1, 2, 1, 2]

# in 运算符：成员检查
fruits = ["apple", "banana", "cherry"]
print("apple" in fruits)  # True
print("grape" in fruits)  # False

# not in 运算符
print("grape" not in fruits)  # True
```

#### 列表解包

```python
# 基本解包
numbers = [1, 2, 3]
a, b, c = numbers
print(f"a={a}, b={b}, c={c}")  # a=1, b=2, c=3

# 使用*收集剩余元素
numbers = [1, 2, 3, 4, 5]
first, *middle, last = numbers
print(f"first={first}, middle={middle}, last={last}")
# first=1, middle=[2, 3, 4], last=5

# 忽略不需要的值
numbers = [1, 2, 3, 4, 5]
first, *_, last = numbers
print(f"first={first}, last={last}")  # first=1, last=5

# 交换变量
a, b = 5, 10
a, b = b, a
print(f"a={a}, b={b}")  # a=10, b=5

# 函数返回多值
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers)/len(numbers)

data = [1, 2, 3, 4, 5]
min_val, max_val, avg = get_stats(data)
print(f"最小值:{min_val}, 最大值:{max_val}, 平均值:{avg}")
```


#### 列表的其他技巧

```python
# enumerate()：获取索引和值
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
# 0: apple
# 1: banana
# 2: cherry

# 指定起始索引
for index, fruit in enumerate(fruits, start=1):
    print(f"#{index}: {fruit}")
# #1: apple
# #2: banana
# #3: cherry

# zip()：并行遍历多个列表
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["北京", "上海", "深圳"]

for name, age, city in zip(names, ages, cities):
    print(f"{name}, {age}岁, 来自{city}")
# Alice, 25岁, 来自北京
# Bob, 30岁, 来自上海
# Charlie, 35岁, 来自深圳

# zip()创建字典
keys = ["name", "age", "city"]
values = ["Alice", 25, "北京"]
person = dict(zip(keys, values))
print(person)  # {'name': 'Alice', 'age': 25, 'city': '北京'}

# filter()：过滤列表
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)  # [2, 4, 6, 8, 10]

# map()：映射转换
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# 字符串转整数
str_numbers = ["1", "2", "3", "4", "5"]
int_numbers = list(map(int, str_numbers))
print(int_numbers)  # [1, 2, 3, 4, 5]
```

### 3.1.5 列表的实战示例

#### 示例1：数据清洗

```python
def clean_data(data):
    """清洗数据：去除空值、去重、排序"""
    # 去除空值和None
    cleaned = [item for item in data if item]
    # 去重（保持顺序）
    unique = []
    seen = set()
    for item in cleaned:
        if item not in seen:
            unique.append(item)
            seen.add(item)
    # 排序
    unique.sort()
    return unique

raw_data = ["apple", "", "banana", None, "apple", "cherry", "", "banana"]
result = clean_data(raw_data)
print(result)  # ['apple', 'banana', 'cherry']
```

#### 示例2：数据分组

```python
def group_by_length(words):
    """按字符串长度分组"""
    groups = {}
    for word in words:
        length = len(word)
        if length not in groups:
            groups[length] = []
        groups[length].append(word)
    return groups

words = ["cat", "dog", "elephant", "rat", "lion", "tiger"]
grouped = group_by_length(words)
for length, words in sorted(grouped.items()):
    print(f"长度{length}: {words}")
# 长度3: ['cat', 'dog', 'rat']
# 长度4: ['lion']
# 长度5: ['tiger']
# 长度8: ['elephant']
```

#### 示例3：移动平均

```python
def moving_average(data, window_size):
    """计算移动平均"""
    averages = []
    for i in range(len(data) - window_size + 1):
        window = data[i:i+window_size]
        avg = sum(window) / window_size
        averages.append(round(avg, 2))
    return averages

prices = [10, 12, 13, 11, 14, 15, 16, 14, 13]
ma3 = moving_average(prices, 3)
print(f"3日移动平均: {ma3}")
# 3日移动平均: [11.67, 12.0, 12.67, 13.33, 15.0, 15.0, 14.33]
```

---

## 3.2 元组（Tuple）- 不可变的力量

元组是Python中的另一种序列类型,与列表最大的区别在于元组是**不可变的**（immutable）。这种不可变性带来了性能优势和某些独特的用途。

### 3.2.1 元组的创建与基本操作

#### 创建元组的多种方式

```python
# 方式1：使用圆括号
coordinates = (10, 20)
person = ("Alice", 25, "Engineer")
colors = ("red", "green", "blue")

# 方式2：不使用括号（元组打包）
point = 10, 20
info = "Bob", 30, "Designer"
print(type(point))  # <class 'tuple'>

# 方式3：单元素元组（注意逗号）
single = (42,)  # 正确
not_tuple = (42)  # 这是整数,不是元组
print(type(single))  # <class 'tuple'>
print(type(not_tuple))  # <class 'int'>

# 方式4：使用tuple()构造函数
empty = tuple()
from_list = tuple([1, 2, 3])
from_string = tuple("hello")
from_range = tuple(range(5))

print(f"从列表创建: {from_list}")  # (1, 2, 3)
print(f"从字符串创建: {from_string}")  # ('h', 'e', 'l', 'l', 'o')
```

#### 访问元组元素

```python
person = ("Alice", 25, "Engineer", "Beijing")

# 索引访问
print(person[0])   # Alice
print(person[-1])  # Beijing

# 切片操作
print(person[1:3])  # (25, 'Engineer')
print(person[:2])   # ('Alice', 25)
print(person[::2])  # ('Alice', 'Engineer')

# 元组是不可变的
try:
    person[0] = "Bob"  # 会报错
except TypeError as e:
    print(f"错误: {e}")  # 错误: 'tuple' object does not support item assignment
```

#### 元组的基本操作

```python
# 连接元组
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined = tuple1 + tuple2
print(combined)  # (1, 2, 3, 4, 5, 6)

# 重复元组
repeated = (0, 1) * 3
print(repeated)  # (0, 1, 0, 1, 0, 1)

# 成员检查
colors = ("red", "green", "blue")
print("red" in colors)  # True
print("yellow" in colors)  # False

# 长度
print(len(colors))  # 3

# 计数和索引
numbers = (1, 2, 3, 2, 4, 2, 5)
print(numbers.count(2))  # 3
print(numbers.index(2))  # 1（第一次出现的索引）

# 最大值、最小值、求和
numbers = (1, 2, 3, 4, 5)
print(f"最大值: {max(numbers)}")  # 最大值: 5
print(f"最小值: {min(numbers)}")  # 最小值: 1
print(f"总和: {sum(numbers)}")  # 总和: 15
```

### 3.2.2 元组解包（Tuple Unpacking）

元组解包是Python的一大特色,它使得多值赋值和函数返回变得优雅简洁。

#### 基本解包

```python
# 基本解包
person = ("Alice", 25, "Engineer")
name, age, job = person
print(f"{name}, {age}岁, {job}")  # Alice, 25岁, Engineer

# 交换变量（最优雅的方式）
a, b = 10, 20
a, b = b, a
print(f"a={a}, b={b}")  # a=20, b=10

# 链式赋值
x = y = z = (1, 2, 3)
a, b, c = x
print(f"a={a}, b={b}, c={c}")  # a=1, b=2, c=3
```

#### 扩展解包（使用*）

```python
# 收集中间的值
numbers = (1, 2, 3, 4, 5)
first, *middle, last = numbers
print(f"first={first}, middle={middle}, last={last}")
# first=1, middle=[2, 3, 4], last=5

# 只取首尾
first, *_, last = numbers
print(f"first={first}, last={last}")  # first=1, last=5

# 收集开头
first, *rest = numbers
print(f"first={first}, rest={rest}")  # first=1, rest=[2, 3, 4, 5]

# 收集结尾
*rest, last = numbers
print(f"rest={rest}, last={last}")  # rest=[1, 2, 3, 4], last=5
```

#### 嵌套解包

```python
# 嵌套元组解包
person = ("Alice", (25, "Female"), "Engineer")
name, (age, gender), job = person
print(f"{name}, {age}岁, {gender}, {job}")
# Alice, 25岁, Female, Engineer

# 多层嵌套
data = (1, (2, (3, (4, 5))))
a, (b, (c, (d, e))) = data
print(f"a={a}, b={b}, c={c}, d={d}, e={e}")  # a=1, b=2, c=3, d=4, e=5

# 解包列表中的元组
students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
for name, score in students:
    print(f"{name}: {score}")
# Alice: 85
# Bob: 92
# Charlie: 78
```

#### 函数中的元组解包

```python
# 函数返回多个值
def get_stats(numbers):
    """返回统计信息：最小值、最大值、平均值"""
    return min(numbers), max(numbers), sum(numbers)/len(numbers)

data = [1, 2, 3, 4, 5]
min_val, max_val, avg = get_stats(data)
print(f"最小值:{min_val}, 最大值:{max_val}, 平均值:{avg}")

# 忽略不需要的返回值
_, max_val, _ = get_stats(data)
print(f"只需要最大值: {max_val}")

# 函数参数解包
def print_person(name, age, city):
    print(f"{name}, {age}岁, 来自{city}")

person = ("Alice", 25, "北京")
print_person(*person)  # 使用*解包元组作为参数
```

### 3.2.3 命名元组（namedtuple）

命名元组是元组的子类,它允许通过名称访问元组元素,代码更具可读性。

#### 创建和使用命名元组

```python
from collections import namedtuple

# 定义命名元组类型
Point = namedtuple('Point', ['x', 'y'])

# 创建实例
p1 = Point(10, 20)
p2 = Point(x=30, y=40)

# 通过名称访问
print(f"x坐标: {p1.x}, y坐标: {p1.y}")  # x坐标: 10, y坐标: 20

# 也可以通过索引访问（保留元组特性）
print(f"p1[0]={p1[0]}, p1[1]={p1[1]}")  # p1[0]=10, p1[1]=20

# 不可变性
try:
    p1.x = 15
except AttributeError as e:
    print(f"错误: 不能修改元组")  # 错误: 不能修改元组

# 解包
x, y = p1
print(f"x={x}, y={y}")  # x=10, y=20
```

#### 命名元组的高级用法

```python
from collections import namedtuple

# 定义学生类型
Student = namedtuple('Student', ['name', 'age', 'score', 'grade'])

# 创建学生
s1 = Student('Alice', 20, 85, 'B')
s2 = Student('Bob', 22, 92, 'A')
s3 = Student('Charlie', 21, 78, 'C')

# 通过名称访问更清晰
print(f"{s1.name}的成绩是{s1.score}分,等级{s1.grade}")

# 转换为字典
print(s1._asdict())
# {'name': 'Alice', 'age': 20, 'score': 85, 'grade': 'B'}

# 替换字段（返回新对象）
s1_updated = s1._replace(score=90, grade='A')
print(f"更新后: {s1_updated}")
# 更新后: Student(name='Alice', age=20, score=90, grade='A')
print(f"原对象: {s1}")  # 原对象未改变

# 从字典创建
data = {'name': 'David', 'age': 23, 'score': 88, 'grade': 'B'}
s4 = Student(**data)
print(s4)  # Student(name='David', age=23, score=88, grade='B')

# 获取字段名
print(Student._fields)  # ('name', 'age', 'score', 'grade')

# 设置默认值（Python 3.7+）
StudentWithDefaults = namedtuple('Student', ['name', 'age', 'score'], 
                                  defaults=[18, 0])
s5 = StudentWithDefaults('Eve')
print(s5)  # Student(name='Eve', age=18, score=0)
```

#### 命名元组的实战应用

```python
from collections import namedtuple

# 应用1：表示坐标点
Point = namedtuple('Point', ['x', 'y'])

def distance(p1, p2):
    """计算两点间距离"""
    return ((p1.x - p2.x)**2 + (p1.y - p2.y)**2)**0.5

p1 = Point(0, 0)
p2 = Point(3, 4)
print(f"距离: {distance(p1, p2)}")  # 距离: 5.0

# 应用2：表示RGB颜色
Color = namedtuple('Color', ['red', 'green', 'blue'])

def to_hex(color):
    """RGB转十六进制"""
    return f"#{color.red:02x}{color.green:02x}{color.blue:02x}"

red = Color(255, 0, 0)
green = Color(0, 255, 0)
print(f"红色: {to_hex(red)}")  # 红色: #ff0000
print(f"绿色: {to_hex(green)}")  # 绿色: #00ff00

# 应用3：数据库查询结果
Employee = namedtuple('Employee', ['id', 'name', 'department', 'salary'])

# 模拟数据库查询结果
employees = [
    Employee(1, 'Alice', 'IT', 8000),
    Employee(2, 'Bob', 'HR', 6000),
    Employee(3, 'Charlie', 'IT', 9000)
]

# 按薪资排序
sorted_employees = sorted(employees, key=lambda e: e.salary, reverse=True)
for emp in sorted_employees:
    print(f"{emp.name}: {emp.salary}元/月")
# Charlie: 9000元/月
# Alice: 8000元/月
# Bob: 6000元/月

# 按部门分组
from itertools import groupby
employees_sorted = sorted(employees, key=lambda e: e.department)
for dept, group in groupby(employees_sorted, key=lambda e: e.department):
    print(f"{dept}部门:")
    for emp in group:
        print(f"  - {emp.name}")
# HR部门:
#   - Bob
# IT部门:
#   - Alice
#   - Charlie
```

### 3.2.4 元组 vs 列表：何时使用哪个？

```python
# 使用元组的场景
# 1. 数据不应该被修改
point = (10, 20)  # 坐标点
rgb_color = (255, 0, 0)  # RGB颜色值
date = (2024, 11, 2)  # 日期

# 2. 作为字典的键（元组可哈希,列表不可以）
locations = {
    (0, 0): "原点",
    (1, 0): "右边",
    (0, 1): "上边"
}

# 3. 函数返回多个值
def get_dimensions():
    return 1920, 1080  # 返回元组

width, height = get_dimensions()

# 4. 性能要求高的场景
# 元组比列表占用更少内存,访问速度稍快
import sys
list_data = [1, 2, 3, 4, 5]
tuple_data = (1, 2, 3, 4, 5)
print(f"列表大小: {sys.getsizeof(list_data)} bytes")
print(f"元组大小: {sys.getsizeof(tuple_data)} bytes")

# 使用列表的场景
# 1. 需要修改数据
shopping_cart = ["apple", "banana"]
shopping_cart.append("cherry")  # 需要动态添加

# 2. 需要排序、过滤等操作
scores = [85, 92, 78, 95, 88]
scores.sort()  # 需要排序

# 3. 动态数据集合
history = []
history.append("action1")
history.append("action2")

# 总结
print("\n=== 选择指南 ===")
print("元组:")
print("  - 固定不变的数据")
print("  - 用作字典键")
print("  - 性能敏感场景")
print("  - 保护数据不被修改")
print("\n列表:")
print("  - 需要修改的数据")
print("  - 需要排序、过滤等操作")
print("  - 动态增长的集合")
print("  - 频繁增删元素")
```

---

## 3.3 字典（Dict）- 键值对的魔法

字典是Python中最强大的数据类型之一,它存储键值对（key-value pairs）,可以快速根据键查找对应的值。字典在Python 3.7+中保持插入顺序。

### 3.3.1 字典的创建与基本操作

#### 创建字典的多种方式

```python
# 方式1：使用花括号
person = {
    "name": "Alice",
    "age": 25,
    "city": "北京"
}

# 方式2：使用dict()构造函数
person2 = dict(name="Bob", age=30, city="上海")

# 方式3：从键值对列表创建
pairs = [("name", "Charlie"), ("age", 35), ("city", "深圳")]
person3 = dict(pairs)

# 方式4：使用字典推导式
squares = {x: x**2 for x in range(6)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# 方式5：使用dict.fromkeys()
keys = ["name", "age", "city"]
person4 = dict.fromkeys(keys, "未知")
print(person4)  # {'name': '未知', 'age': '未知', 'city': '未知'}

# 方式6：使用zip创建
keys = ["name", "age", "city"]
values = ["David", 28, "广州"]
person5 = dict(zip(keys, values))
print(person5)  # {'name': 'David', 'age': 28, 'city': '广州'}

# 空字典
empty_dict = {}
empty_dict2 = dict()
```

#### 访问字典元素

```python
person = {"name": "Alice", "age": 25, "city": "北京"}

# 使用[]访问（键不存在会报错）
print(person["name"])  # Alice

try:
    print(person["email"])
except KeyError as e:
    print(f"键不存在: {e}")  # 键不存在: 'email'

# 使用get()访问（键不存在返回None或默认值）
print(person.get("name"))  # Alice
print(person.get("email"))  # None
print(person.get("email", "未提供"))  # 未提供

# in运算符检查键是否存在
if "name" in person:
    print(f"姓名: {person['name']}")

# 检查值是否存在（效率较低）
if "Alice" in person.values():
    print("找到了Alice")
```

#### 修改和添加元素

```python
person = {"name": "Alice", "age": 25}

# 修改现有键的值
person["age"] = 26
print(person)  # {'name': 'Alice', 'age': 26}

# 添加新键值对
person["city"] = "北京"
print(person)  # {'name': 'Alice', 'age': 26, 'city': '北京'}

# 批量更新
person.update({"age": 27, "job": "Engineer"})
print(person)
# {'name': 'Alice', 'age': 27, 'city': '北京', 'job': 'Engineer'}

# update可以接受多种参数形式
person.update(salary=8000, department="IT")
print(person)
```

#### 删除元素

```python
person = {"name": "Alice", "age": 25, "city": "北京", "job": "Engineer"}

# del：删除指定键
del person["city"]
print(person)  # {'name': 'Alice', 'age': 25, 'job': 'Engineer'}

# pop()：删除并返回值
age = person.pop("age")
print(f"删除的年龄: {age}")  # 删除的年龄: 25
print(person)  # {'name': 'Alice', 'job': 'Engineer'}

# pop()指定默认值（键不存在时返回）
email = person.pop("email", "未提供")
print(f"邮箱: {email}")  # 邮箱: 未提供

# popitem()：删除并返回最后一个键值对（Python 3.7+）
last_item = person.popitem()
print(f"删除的项: {last_item}")  # 删除的项: ('job', 'Engineer')

# clear()：清空字典
person.clear()
print(person)  # {}
```

### 3.3.2 字典方法详解（15+个核心方法）

#### 1. keys() - 获取所有键

```python
person = {"name": "Alice", "age": 25, "city": "北京"}

# 获取所有键
keys = person.keys()
print(keys)  # dict_keys(['name', 'age', 'city'])
print(type(keys))  # <class 'dict_keys'>

# 转换为列表
keys_list = list(person.keys())
print(keys_list)  # ['name', 'age', 'city']

# 遍历键
for key in person.keys():
    print(f"{key}: {person[key]}")

# 简写方式（直接遍历字典）
for key in person:
    print(f"{key}: {person[key]}")
```

#### 2. values() - 获取所有值

```python
person = {"name": "Alice", "age": 25, "city": "北京"}

# 获取所有值
values = person.values()
print(values)  # dict_values(['Alice', 25, '北京'])

# 转换为列表
values_list = list(person.values())
print(values_list)  # ['Alice', 25, '北京']

# 遍历值
for value in person.values():
    print(value)

# 检查值是否存在
if "Alice" in person.values():
    print("找到了Alice")

# 统计值的出现次数
scores = {"math": 90, "english": 85, "chinese": 90, "physics": 85}
from collections import Counter
value_counts = Counter(scores.values())
print(value_counts)  # Counter({90: 2, 85: 2})
```

#### 3. items() - 获取所有键值对

```python
person = {"name": "Alice", "age": 25, "city": "北京"}

# 获取所有键值对
items = person.items()
print(items)  # dict_items([('name', 'Alice'), ('age', 25), ('city', '北京')])

# 转换为列表
items_list = list(person.items())
print(items_list)  # [('name', 'Alice'), ('age', 25), ('city', '北京')]

# 遍历键值对（最常用方式）
for key, value in person.items():
    print(f"{key}: {value}")

# 转换为其他类型
person_tuple = tuple(person.items())
print(person_tuple)  # (('name', 'Alice'), ('age', 25), ('city', '北京'))
```

#### 4. get() - 安全获取值

```python
person = {"name": "Alice", "age": 25}

# 基本用法
print(person.get("name"))  # Alice
print(person.get("email"))  # None

# 指定默认值
print(person.get("email", "未提供"))  # 未提供
print(person.get("age", 0))  # 25（键存在,返回实际值）

# 实用场景：避免KeyError
config = {"debug": True, "port": 8000}
timeout = config.get("timeout", 30)  # 键不存在使用默认值
print(f"超时时间: {timeout}秒")  # 超时时间: 30秒

# 嵌套字典的安全访问
user = {
    "name": "Alice",
    "profile": {
        "age": 25,
        "city": "北京"
    }
}
# 安全获取嵌套值
city = user.get("profile", {}).get("city", "未知")
print(city)  # 北京
```

#### 5. setdefault() - 获取值或设置默认值

```python
person = {"name": "Alice"}

# 键存在,返回值
name = person.setdefault("name", "Unknown")
print(name)  # Alice
print(person)  # {'name': 'Alice'}

# 键不存在,设置默认值并返回
age = person.setdefault("age", 25)
print(age)  # 25
print(person)  # {'name': 'Alice', 'age': 25}

# 实用场景：构建分组字典
words = ["apple", "banana", "apricot", "blueberry", "cherry"]
groups = {}
for word in words:
    first_letter = word[0]
    # setdefault确保键存在
    groups.setdefault(first_letter, []).append(word)

print(groups)
# {'a': ['apple', 'apricot'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

#### 6. update() - 更新字典

```python
person = {"name": "Alice", "age": 25}

# 使用另一个字典更新
updates = {"age": 26, "city": "北京"}
person.update(updates)
print(person)  # {'name': 'Alice', 'age': 26, 'city': '北京'}

# 使用关键字参数
person.update(job="Engineer", salary=8000)
print(person)

# 使用键值对列表
person.update([("department", "IT"), ("level", "Senior")])
print(person)

# 合并多个字典
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
dict3 = {"c": 5, "d": 6}

merged = {}
merged.update(dict1)
merged.update(dict2)
merged.update(dict3)
print(merged)  # {'a': 1, 'b': 3, 'c': 5, 'd': 6}

# Python 3.9+：使用|运算符合并
merged = dict1 | dict2 | dict3
print(merged)  # {'a': 1, 'b': 3, 'c': 5, 'd': 6}
```

#### 7. pop() - 删除并返回值

```python
person = {"name": "Alice", "age": 25, "city": "北京"}

# 删除指定键并返回值
age = person.pop("age")
print(f"删除的年龄: {age}")  # 25
print(person)  # {'name': 'Alice', 'city': '北京'}

# 键不存在时指定默认值
email = person.pop("email", "未提供")
print(email)  # 未提供

# 键不存在且无默认值会报错
try:
    person.pop("phone")
except KeyError as e:
    print(f"错误: {e}")
```

#### 8. popitem() - 删除最后一个键值对

```python
person = {"name": "Alice", "age": 25, "city": "北京"}

# 删除并返回最后一个键值对（Python 3.7+保证LIFO顺序）
last_item = person.popitem()
print(f"删除的项: {last_item}")  # 删除的项: ('city', '北京')
print(person)  # {'name': 'Alice', 'age': 25}

# 用于实现字典栈
stack = {"first": 1, "second": 2, "third": 3}
while stack:
    key, value = stack.popitem()
    print(f"弹出: {key} = {value}")
# 弹出: third = 3
# 弹出: second = 2
# 弹出: first = 1

# 空字典会报错
empty = {}
try:
    empty.popitem()
except KeyError:
    print("字典为空")
```

#### 9. clear() - 清空字典

```python
person = {"name": "Alice", "age": 25, "city": "北京"}
print(f"清空前: {person}")

person.clear()
print(f"清空后: {person}")  # {}

# clear() vs 重新赋值的区别
dict1 = {"a": 1}
dict2 = dict1  # dict2引用dict1

dict1.clear()  # 清空,dict2也受影响
print(dict2)  # {}

dict1 = {"a": 1}
dict2 = dict1
dict1 = {}  # 重新赋值,dict2不受影响
print(dict2)  # {'a': 1}
```

#### 10. copy() - 浅拷贝字典

```python
original = {"name": "Alice", "age": 25}
copied = original.copy()

# 修改拷贝不影响原字典
copied["age"] = 26
print(f"原字典: {original}")  # {'name': 'Alice', 'age': 25}
print(f"拷贝: {copied}")  # {'name': 'Alice', 'age': 26}

# ⚠️ 浅拷贝的陷阱：嵌套字典
person = {
    "name": "Alice",
    "scores": {"math": 90, "english": 85}
}
shallow_copy = person.copy()
shallow_copy["scores"]["math"] = 95

print(f"原字典: {person}")
# {'name': 'Alice', 'scores': {'math': 95, 'english': 85}}（被修改了！）

# 深拷贝解决方案
import copy
deep_copy = copy.deepcopy(person)
deep_copy["scores"]["english"] = 90
print(f"原字典: {person}")  # 不受影响
print(f"深拷贝: {deep_copy}")
```

#### 11. fromkeys() - 创建新字典

```python
# 基本用法
keys = ["name", "age", "city"]
new_dict = dict.fromkeys(keys)
print(new_dict)  # {'name': None, 'age': None, 'city': None}

# 指定默认值
new_dict = dict.fromkeys(keys, 0)
print(new_dict)  # {'name': 0, 'age': 0, 'city': 0}

# 从字符串创建
new_dict = dict.fromkeys("abc", 1)
print(new_dict)  # {'a': 1, 'b': 1, 'c': 1}

# ⚠️ 陷阱：所有键共享同一个可变对象
keys = ["a", "b", "c"]
new_dict = dict.fromkeys(keys, [])
new_dict["a"].append(1)
print(new_dict)  # {'a': [1], 'b': [1], 'c': [1]}（所有值都变了！）

# 正确做法：使用字典推导式
new_dict = {key: [] for key in keys}
new_dict["a"].append(1)
print(new_dict)  # {'a': [1], 'b': [], 'c': []}
```

#### 12-15. 其他字典操作

```python
# 12. len() - 获取键值对数量
person = {"name": "Alice", "age": 25, "city": "北京"}
print(len(person))  # 3

# 13. in/not in - 检查键是否存在
print("name" in person)  # True
print("email" not in person)  # True

# 14. sorted() - 排序字典
scores = {"math": 90, "english": 85, "chinese": 95, "physics": 88}

# 按键排序
sorted_keys = sorted(scores.keys())
print(sorted_keys)  # ['chinese', 'english', 'math', 'physics']

# 按值排序
sorted_by_value = sorted(scores.items(), key=lambda x: x[1], reverse=True)
print(sorted_by_value)
# [('chinese', 95), ('math', 90), ('physics', 88), ('english', 85)]

# 创建排序后的字典
sorted_dict = dict(sorted_by_value)
print(sorted_dict)

# 15. reversed() - 反转字典（Python 3.8+）
person = {"name": "Alice", "age": 25, "city": "北京"}
for key in reversed(person):
    print(f"{key}: {person[key]}")
# city: 北京
# age: 25
# name: Alice
```


### 3.3.3 字典推导式（Dictionary Comprehension）

字典推导式提供了一种简洁优雅的方式来创建字典。

#### 基本语法

```python
# 基本结构：{key_expression: value_expression for item in iterable}

# 创建平方字典
squares = {x: x**2 for x in range(6)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# 字符串长度字典
words = ["apple", "banana", "cherry"]
lengths = {word: len(word) for word in words}
print(lengths)  # {'apple': 5, 'banana': 6, 'cherry': 6}

# 反转字典
original = {"a": 1, "b": 2, "c": 3}
reversed_dict = {value: key for key, value in original.items()}
print(reversed_dict)  # {1: 'a', 2: 'b', 3: 'c'}
```

#### 带条件的字典推导式

```python
# 筛选偶数及其平方
even_squares = {x: x**2 for x in range(10) if x % 2 == 0}
print(even_squares)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

# 过滤字典
scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95}
high_scores = {name: score for name, score in scores.items() if score >= 90}
print(high_scores)  # {'Bob': 92, 'David': 95}

# 字符串长度大于5的单词
words = ["cat", "elephant", "dog", "tiger", "ant"]
long_words = {word: len(word) for word in words if len(word) > 3}
print(long_words)  # {'elephant': 8, 'tiger': 5}
```

#### 带if-else的字典推导式

```python
# 根据分数评级
scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95}
grades = {name: "优秀" if score >= 90 else "良好" if score >= 80 else "及格" 
          for name, score in scores.items()}
print(grades)
# {'Alice': '良好', 'Bob': '优秀', 'Charlie': '及格', 'David': '优秀'}

# 数字符号转换
numbers = {"a": 5, "b": -3, "c": 0, "d": -7, "e": 2}
sign_dict = {key: "正" if val > 0 else "负" if val < 0 else "零" 
             for key, val in numbers.items()}
print(sign_dict)  # {'a': '正', 'b': '负', 'c': '零', 'd': '负', 'e': '正'}
```

#### 嵌套字典推导式

```python
# 创建二维字典（乘法表）
multiplication = {i: {j: i*j for j in range(1, 6)} for i in range(1, 6)}
for i, row in multiplication.items():
    print(f"{i}: {row}")
# 1: {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}
# 2: {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}
# ...

# 从嵌套列表创建字典
students = [
    ["Alice", 85],
    ["Bob", 92],
    ["Charlie", 78]
]
student_dict = {name: score for name, score in students}
print(student_dict)  # {'Alice': 85, 'Bob': 92, 'Charlie': 78}

# 多层嵌套数据转换
data = {
    "student1": {"name": "Alice", "scores": [85, 90, 88]},
    "student2": {"name": "Bob", "scores": [92, 88, 95]}
}
averages = {key: sum(val["scores"])/len(val["scores"]) 
            for key, val in data.items()}
print(averages)  # {'student1': 87.666..., 'student2': 91.666...}
```

### 3.3.4 defaultdict - 自动初始化的字典

`defaultdict`是`collections`模块提供的字典子类,它可以为不存在的键自动提供默认值。

#### 基本用法

```python
from collections import defaultdict

# 使用list作为默认工厂函数
groups = defaultdict(list)
groups["fruits"].append("apple")
groups["fruits"].append("banana")
groups["vegetables"].append("carrot")

print(dict(groups))
# {'fruits': ['apple', 'banana'], 'vegetables': ['carrot']}

# 使用int作为默认工厂函数（用于计数）
counter = defaultdict(int)
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
for word in words:
    counter[word] += 1

print(dict(counter))
# {'apple': 3, 'banana': 2, 'cherry': 1}

# 使用set作为默认工厂函数
tags = defaultdict(set)
tags["python"].add("programming")
tags["python"].add("scripting")
tags["java"].add("programming")

print(dict(tags))
# {'python': {'programming', 'scripting'}, 'java': {'programming'}}
```

#### defaultdict vs 普通字典

```python
# 普通字典需要检查键是否存在
normal_dict = {}
words = ["apple", "banana", "apple"]

for word in words:
    if word not in normal_dict:
        normal_dict[word] = 0
    normal_dict[word] += 1

# defaultdict自动处理
from collections import defaultdict
default_dict = defaultdict(int)
words = ["apple", "banana", "apple"]

for word in words:
    default_dict[word] += 1

print(dict(default_dict))  # {'apple': 2, 'banana': 1}
```

#### 实战应用

```python
from collections import defaultdict

# 应用1：按首字母分组
words = ["apple", "apricot", "banana", "blueberry", "cherry"]
groups = defaultdict(list)
for word in words:
    first_letter = word[0]
    groups[first_letter].append(word)

print(dict(groups))
# {'a': ['apple', 'apricot'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}

# 应用2：构建倒排索引
documents = {
    "doc1": ["python", "programming", "language"],
    "doc2": ["python", "data", "science"],
    "doc3": ["java", "programming", "language"]
}

inverted_index = defaultdict(list)
for doc_id, words in documents.items():
    for word in words:
        inverted_index[word].append(doc_id)

print(dict(inverted_index))
# {'python': ['doc1', 'doc2'], 'programming': ['doc1', 'doc3'], ...}

# 应用3：嵌套defaultdict
nested = defaultdict(lambda: defaultdict(int))
data = [
    ("Alice", "math", 85),
    ("Alice", "english", 90),
    ("Bob", "math", 92)
]

for name, subject, score in data:
    nested[name][subject] = score

print(dict(nested))
# {'Alice': {'math': 85, 'english': 90}, 'Bob': {'math': 92}}
```

---

## 3.4 集合（Set）- 去重与集合运算

集合是**无序的**、**唯一元素**的集合。集合最大的特点是自动去重和快速的成员检查。

### 3.4.1 集合的创建与基本操作

#### 创建集合

```python
# 方式1：使用花括号
fruits = {"apple", "banana", "cherry"}

# 方式2：使用set()构造函数
numbers = set([1, 2, 3, 4, 5])
from_string = set("hello")  # {'h', 'e', 'l', 'o'}（自动去重）

# 方式3：集合推导式
squares = {x**2 for x in range(6)}
print(squares)  # {0, 1, 4, 9, 16, 25}

# 注意：空集合必须用set()
empty_set = set()  # 正确
empty_dict = {}    # 这是空字典,不是空集合

# 自动去重
numbers = {1, 2, 2, 3, 3, 3, 4}
print(numbers)  # {1, 2, 3, 4}

# 从列表创建（去重）
list_with_duplicates = [1, 2, 2, 3, 3, 3, 4]
unique_set = set(list_with_duplicates)
print(unique_set)  # {1, 2, 3, 4}
```

#### 添加和删除元素

```python
fruits = {"apple", "banana"}

# add()：添加单个元素
fruits.add("cherry")
print(fruits)  # {'apple', 'banana', 'cherry'}

# add已存在的元素不会报错,也不会重复
fruits.add("apple")
print(fruits)  # {'apple', 'banana', 'cherry'}（apple只有一个）

# update()：添加多个元素
fruits.update(["date", "elderberry"])
print(fruits)  # {'apple', 'banana', 'cherry', 'date', 'elderberry'}

# 可以更新任何可迭代对象
fruits.update("fg")  # 添加'f'和'g'
print(fruits)

# remove()：删除元素（元素不存在会报错）
fruits.remove("f")
print(fruits)

try:
    fruits.remove("grape")
except KeyError:
    print("元素不存在")

# discard()：删除元素（元素不存在不报错）
fruits.discard("grape")  # 不会报错
fruits.discard("g")  # 删除'g'

# pop()：随机删除并返回一个元素
random_fruit = fruits.pop()
print(f"删除的元素: {random_fruit}")

# clear()：清空集合
fruits.clear()
print(fruits)  # set()
```

### 3.4.2 集合运算

集合支持数学上的集合运算,这是集合类型最强大的特性之一。

#### 并集（Union）

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# 方式1：使用|运算符
union1 = set1 | set2
print(union1)  # {1, 2, 3, 4, 5, 6}

# 方式2：使用union()方法
union2 = set1.union(set2)
print(union2)  # {1, 2, 3, 4, 5, 6}

# 多个集合的并集
set3 = {5, 6, 7, 8}
union3 = set1 | set2 | set3
print(union3)  # {1, 2, 3, 4, 5, 6, 7, 8}

# 实际应用：合并多个列表并去重
list1 = [1, 2, 3]
list2 = [3, 4, 5]
list3 = [5, 6, 7]
all_unique = set(list1) | set(list2) | set(list3)
print(all_unique)  # {1, 2, 3, 4, 5, 6, 7}
```

#### 交集（Intersection）

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# 方式1：使用&运算符
intersection1 = set1 & set2
print(intersection1)  # {3, 4}

# 方式2：使用intersection()方法
intersection2 = set1.intersection(set2)
print(intersection2)  # {3, 4}

# 多个集合的交集
set3 = {3, 4, 7, 8}
intersection3 = set1 & set2 & set3
print(intersection3)  # {3, 4}

# 实际应用：找出共同好友
alice_friends = {"Bob", "Charlie", "David"}
bob_friends = {"Alice", "Charlie", "Eve"}
common_friends = alice_friends & bob_friends
print(f"共同好友: {common_friends}")  # {'Charlie'}
```

#### 差集（Difference）

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# 方式1：使用-运算符
diff1 = set1 - set2
print(diff1)  # {1, 2}（在set1但不在set2）

# 方式2：使用difference()方法
diff2 = set1.difference(set2)
print(diff2)  # {1, 2}

# 反向差集
diff3 = set2 - set1
print(diff3)  # {5, 6}（在set2但不在set1）

# 实际应用：找出独有的元素
old_tags = {"python", "django", "flask"}
new_tags = {"python", "fastapi", "flask"}
removed_tags = old_tags - new_tags
added_tags = new_tags - old_tags
print(f"删除的标签: {removed_tags}")  # {'django'}
print(f"添加的标签: {added_tags}")  # {'fastapi'}
```

#### 对称差集（Symmetric Difference）

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

# 方式1：使用^运算符
sym_diff1 = set1 ^ set2
print(sym_diff1)  # {1, 2, 5, 6}（在set1或set2但不同时在两者）

# 方式2：使用symmetric_difference()方法
sym_diff2 = set1.symmetric_difference(set2)
print(sym_diff2)  # {1, 2, 5, 6}

# 等价于
sym_diff3 = (set1 - set2) | (set2 - set1)
print(sym_diff3)  # {1, 2, 5, 6}

# 实际应用：找出变化的元素
old_config = {"debug", "verbose", "log_to_file"}
new_config = {"debug", "quiet", "log_to_console"}
changes = old_config ^ new_config
print(f"配置变化: {changes}")
# {'verbose', 'log_to_file', 'quiet', 'log_to_console'}
```

#### 子集和超集判断

```python
set1 = {1, 2, 3}
set2 = {1, 2, 3, 4, 5}

# 判断子集
print(set1 <= set2)  # True（set1是set2的子集）
print(set1.issubset(set2))  # True

# 判断真子集
print(set1 < set2)  # True（set1是set2的真子集）

# 判断超集
print(set2 >= set1)  # True（set2是set1的超集）
print(set2.issuperset(set1))  # True

# 判断真超集
print(set2 > set1)  # True

# 判断不相交
set3 = {6, 7, 8}
print(set1.isdisjoint(set3))  # True（没有共同元素）
print(set1.isdisjoint(set2))  # False（有共同元素）

# 实际应用：权限检查
required_permissions = {"read", "write"}
user_permissions = {"read", "write", "delete"}

if required_permissions <= user_permissions:
    print("用户有足够的权限")
else:
    missing = required_permissions - user_permissions
    print(f"缺少权限: {missing}")
```

### 3.4.3 集合推导式

```python
# 基本集合推导式
squares = {x**2 for x in range(10)}
print(squares)  # {0, 1, 64, 4, 36, 9, 16, 49, 81, 25}（无序）

# 带条件的集合推导式
even_squares = {x**2 for x in range(10) if x % 2 == 0}
print(even_squares)  # {0, 64, 4, 16, 36}

# 提取唯一字符
text = "hello world"
unique_chars = {char for char in text if char.isalpha()}
print(unique_chars)  # {'h', 'e', 'l', 'o', 'w', 'r', 'd'}

# 多层嵌套
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
all_nums = {num for row in matrix for num in row}
print(all_nums)  # {1, 2, 3, 4, 5, 6, 7, 8, 9}

# 实际应用：提取所有标签
posts = [
    {"title": "Post 1", "tags": ["python", "django"]},
    {"title": "Post 2", "tags": ["python", "flask"]},
    {"title": "Post 3", "tags": ["java", "spring"]}
]
all_tags = {tag for post in posts for tag in post["tags"]}
print(all_tags)  # {'python', 'django', 'flask', 'java', 'spring'}
```

### 3.4.4 frozenset - 不可变集合

`frozenset`是集合的不可变版本,可以作为字典的键或集合的元素。

```python
# 创建frozenset
fs1 = frozenset([1, 2, 3, 4])
fs2 = frozenset({3, 4, 5, 6})

print(fs1)  # frozenset({1, 2, 3, 4})

# frozenset支持集合运算
print(fs1 | fs2)  # frozenset({1, 2, 3, 4, 5, 6})
print(fs1 & fs2)  # frozenset({3, 4})

# frozenset不能修改
try:
    fs1.add(5)
except AttributeError as e:
    print("frozenset不能修改")

# frozenset可以作为字典的键
graph = {
    frozenset({1, 2}): "edge1",
    frozenset({2, 3}): "edge2",
    frozenset({3, 4}): "edge3"
}
print(graph[frozenset({1, 2})])  # edge1

# frozenset可以作为集合的元素
set_of_sets = {frozenset({1, 2}), frozenset({3, 4})}
print(set_of_sets)  # {frozenset({1, 2}), frozenset({3, 4})}
```

---

## 3.5 性能对比实验

了解不同数据类型的性能特征对于编写高效代码至关重要。

### 3.5.1 时间复杂度对比

```python
import time

# 测试数据规模
SIZE = 10000

# 准备测试数据
test_list = list(range(SIZE))
test_tuple = tuple(range(SIZE))
test_set = set(range(SIZE))
test_dict = {i: i for i in range(SIZE)}

print("=== 时间复杂度对比 ===\n")

# 1. 成员检查（in运算符）
print("1. 成员检查性能:")

# 列表：O(n)
start = time.time()
for _ in range(1000):
    9999 in test_list
list_time = time.time() - start
print(f"  列表: {list_time:.4f}秒")

# 元组：O(n)
start = time.time()
for _ in range(1000):
    9999 in test_tuple
tuple_time = time.time() - start
print(f"  元组: {tuple_time:.4f}秒")

# 集合：O(1)
start = time.time()
for _ in range(1000):
    9999 in test_set
set_time = time.time() - start
print(f"  集合: {set_time:.4f}秒（最快！）")

# 字典：O(1)
start = time.time()
for _ in range(1000):
    9999 in test_dict
dict_time = time.time() - start
print(f"  字典: {dict_time:.4f}秒")

print(f"  集合比列表快: {list_time/set_time:.1f}倍\n")

# 2. 添加元素
print("2. 添加元素性能:")

# 列表append：O(1)平均
test_list_copy = []
start = time.time()
for i in range(SIZE):
    test_list_copy.append(i)
list_append_time = time.time() - start
print(f"  列表append: {list_append_time:.4f}秒")

# 集合add：O(1)平均
test_set_copy = set()
start = time.time()
for i in range(SIZE):
    test_set_copy.add(i)
set_add_time = time.time() - start
print(f"  集合add: {set_add_time:.4f}秒\n")

# 3. 删除元素
print("3. 删除元素性能:")

# 列表remove：O(n)
test_list_copy = list(range(SIZE))
start = time.time()
for i in range(100):
    test_list_copy.remove(i)
list_remove_time = time.time() - start
print(f"  列表remove: {list_remove_time:.4f}秒")

# 列表pop(0)：O(n)
test_list_copy = list(range(SIZE))
start = time.time()
for _ in range(100):
    test_list_copy.pop(0)
list_pop_time = time.time() - start
print(f"  列表pop(0): {list_pop_time:.4f}秒")

# 列表pop()：O(1)
test_list_copy = list(range(SIZE))
start = time.time()
for _ in range(100):
    test_list_copy.pop()
list_pop_end_time = time.time() - start
print(f"  列表pop(): {list_pop_end_time:.4f}秒（末尾删除）")

# 集合remove：O(1)平均
test_set_copy = set(range(SIZE))
start = time.time()
for i in range(100):
    test_set_copy.remove(i)
set_remove_time = time.time() - start
print(f"  集合remove: {set_remove_time:.4f}秒（最快！）\n")
```

### 3.5.2 内存占用对比

```python
import sys

# 测试不同大小的数据结构
sizes = [10, 100, 1000, 10000]

print("=== 内存占用对比 ===\n")

for size in sizes:
    data = list(range(size))
    
    list_size = sys.getsizeof(data)
    tuple_size = sys.getsizeof(tuple(data))
    set_size = sys.getsizeof(set(data))
    dict_size = sys.getsizeof({i: i for i in data})
    
    print(f"数据量: {size}")
    print(f"  列表: {list_size:,} bytes")
    print(f"  元组: {tuple_size:,} bytes (节省 {list_size-tuple_size} bytes)")
    print(f"  集合: {set_size:,} bytes")
    print(f"  字典: {dict_size:,} bytes")
    print()
```

### 3.5.3 操作性能总结

```python
print("=== 常见操作的时间复杂度 ===\n")

operations = [
    ("操作", "列表", "元组", "集合", "字典"),
    ("-" * 60, "", "", "", ""),
    ("访问元素 [index]", "O(1)", "O(1)", "N/A", "O(1)"),
    ("查找元素 (in)", "O(n)", "O(n)", "O(1)", "O(1)"),
    ("添加元素", "O(1)*", "N/A", "O(1)", "O(1)"),
    ("删除元素（按值）", "O(n)", "N/A", "O(1)", "N/A"),
    ("删除元素（按键）", "O(n)", "N/A", "N/A", "O(1)"),
    ("末尾添加/删除", "O(1)", "N/A", "N/A", "N/A"),
    ("开头添加/删除", "O(n)", "N/A", "N/A", "N/A"),
    ("排序", "O(n log n)", "N/A", "N/A", "N/A"),
    ("切片", "O(k)", "O(k)", "N/A", "N/A"),
    ("复制", "O(n)", "O(n)", "O(n)", "O(n)"),
]

# 打印表格
for row in operations:
    if row[0].startswith("-"):
        print("-" * 60)
    else:
        print(f"{row[0]:<20} {row[1]:<10} {row[2]:<10} {row[3]:<10} {row[4]:<10}")

print("\n注: O(1)*表示平摊时间复杂度,最坏情况可能是O(n)")
print("    k表示切片的长度,n表示数据结构的大小")
```

### 3.5.4 最佳实践建议

```python
print("\n=== 性能优化建议 ===\n")

tips = [
    "1. 频繁查找？使用集合或字典（O(1)查找）",
    "2. 需要索引访问？使用列表或元组",
    "3. 数据不变？使用元组（内存效率高）",
    "4. 需要去重？使用集合",
    "5. 需要键值映射？使用字典",
    "6. 频繁添加/删除？列表用append/pop,集合用add/remove",
    "7. 避免在循环中使用list.remove()和list.insert(0)",
    "8. 大量字符串拼接？使用''.join()而非+=",
    "9. 需要保持顺序的去重？使用dict.fromkeys()",
    "10. 成员检查前先转换为集合（数据量大时）"
]

for tip in tips:
    print(f"  {tip}")

# 示例：优化前后对比
print("\n=== 优化示例 ===\n")

# 示例1：去重并保持顺序
print("示例1：去重并保持顺序")
items = [1, 2, 2, 3, 1, 4, 3, 5]

# 低效方法
result = []
for item in items:
    if item not in result:  # O(n)查找
        result.append(item)
print(f"  低效方法: {result}")

# 高效方法
result = list(dict.fromkeys(items))
print(f"  高效方法: {result}\n")

# 示例2：查找共同元素
print("示例2：查找两个列表的共同元素")
list1 = list(range(1000))
list2 = list(range(500, 1500))

# 低效方法：O(n*m)
# common = [item for item in list1 if item in list2]

# 高效方法：O(n+m)
common = list(set(list1) & set(list2))
print(f"  共同元素数量: {len(common)}")
```

---

## 3.6 实用案例

### 3.6.1 案例1：学生成绩管理系统

这是一个综合运用列表、字典、集合的完整案例。

```python
class StudentGradeSystem:
    """学生成绩管理系统"""
    
    def __init__(self):
        self.students = {}  # {学号: 学生信息}
        self.subjects = {"语文", "数学", "英语", "物理", "化学"}
    
    def add_student(self, student_id, name):
        """添加学生"""
        if student_id in self.students:
            print(f"学号{student_id}已存在")
            return False
        
        self.students[student_id] = {
            "name": name,
            "scores": {}
        }
        print(f"成功添加学生: {name} (学号: {student_id})")
        return True
    
    def add_score(self, student_id, subject, score):
        """添加成绩"""
        if student_id not in self.students:
            print(f"学号{student_id}不存在")
            return False
        
        if subject not in self.subjects:
            print(f"科目{subject}不在系统中")
            return False
        
        if not 0 <= score <= 100:
            print("成绩必须在0-100之间")
            return False
        
        self.students[student_id]["scores"][subject] = score
        print(f"成功录入{self.students[student_id]['name']}的{subject}成绩: {score}")
        return True
    
    def get_student_average(self, student_id):
        """计算学生平均分"""
        if student_id not in self.students:
            return None
        
        scores = self.students[student_id]["scores"]
        if not scores:
            return 0
        
        return sum(scores.values()) / len(scores)
    
    def get_subject_stats(self, subject):
        """计算科目统计信息"""
        if subject not in self.subjects:
            return None
        
        scores = []
        for student_id, info in self.students.items():
            if subject in info["scores"]:
                scores.append(info["scores"][subject])
        
        if not scores:
            return {"count": 0}
        
        return {
            "count": len(scores),
            "average": sum(scores) / len(scores),
            "highest": max(scores),
            "lowest": min(scores)
        }
    
    def get_top_students(self, n=3):
        """获取前N名学生"""
        # 计算每个学生的平均分
        averages = []
        for student_id, info in self.students.items():
            avg = self.get_student_average(student_id)
            if avg is not None and avg > 0:
                averages.append((student_id, info["name"], avg))
        
        # 按平均分降序排序
        averages.sort(key=lambda x: x[2], reverse=True)
        
        return averages[:n]
    
    def get_failing_students(self, passing_score=60):
        """获取不及格的学生"""
        failing = []
        for student_id, info in self.students.items():
            name = info["name"]
            for subject, score in info["scores"].items():
                if score < passing_score:
                    failing.append((name, subject, score))
        
        return failing
    
    def print_report(self):
        """打印完整报告"""
        print("\n" + "=" * 80)
        print("学生成绩管理系统 - 完整报告".center(80))
        print("=" * 80)
        
        # 学生成绩详情
        print("\n【学生成绩详情】")
        for student_id, info in sorted(self.students.items()):
            name = info["name"]
            scores = info["scores"]
            avg = self.get_student_average(student_id)
            
            print(f"\n学号: {student_id}, 姓名: {name}")
            if scores:
                for subject, score in sorted(scores.items()):
                    print(f"  {subject}: {score}分")
                print(f"  平均分: {avg:.2f}")
            else:
                print("  暂无成绩")
        
        # 科目统计
        print("\n【科目统计】")
        for subject in sorted(self.subjects):
            stats = self.get_subject_stats(subject)
            if stats and stats["count"] > 0:
                print(f"\n{subject}:")
                print(f"  参考人数: {stats['count']}")
                print(f"  平均分: {stats['average']:.2f}")
                print(f"  最高分: {stats['highest']}")
                print(f"  最低分: {stats['lowest']}")
        
        # 前三名
        print("\n【成绩前三名】")
        top_students = self.get_top_students(3)
        for rank, (student_id, name, avg) in enumerate(top_students, 1):
            print(f"  第{rank}名: {name} (学号{student_id}) - 平均分: {avg:.2f}")
        
        # 不及格情况
        print("\n【不及格情况】")
        failing = self.get_failing_students()
        if failing:
            for name, subject, score in failing:
                print(f"  {name} - {subject}: {score}分")
        else:
            print("  无不及格情况")
        
        print("\n" + "=" * 80)

# 使用示例
system = StudentGradeSystem()

# 添加学生
system.add_student("2024001", "张三")
system.add_student("2024002", "李四")
system.add_student("2024003", "王五")
system.add_student("2024004", "赵六")

# 录入成绩
system.add_score("2024001", "语文", 85)
system.add_score("2024001", "数学", 92)
system.add_score("2024001", "英语", 88)

system.add_score("2024002", "语文", 78)
system.add_score("2024002", "数学", 95)
system.add_score("2024002", "英语", 82)

system.add_score("2024003", "语文", 92)
system.add_score("2024003", "数学", 88)
system.add_score("2024003", "英语", 90)

system.add_score("2024004", "语文", 65)
system.add_score("2024004", "数学", 58)
system.add_score("2024004", "英语", 70)

# 打印报告
system.print_report()
```

### 3.6.2 案例2：词频统计分析

```python
import re
from collections import Counter, defaultdict

class TextAnalyzer:
    """文本分析工具"""
    
    def __init__(self, text):
        self.text = text
        self.words = self._extract_words()
    
    def _extract_words(self):
        """提取单词（只保留字母）"""
        # 转小写并提取单词
        words = re.findall(r'\b[a-zA-Z]+\b', self.text.lower())
        return words
    
    def word_frequency(self, top_n=10):
        """统计词频"""
        counter = Counter(self.words)
        return counter.most_common(top_n)
    
    def word_length_distribution(self):
        """单词长度分布"""
        length_dist = defaultdict(int)
        for word in self.words:
            length_dist[len(word)] += 1
        return dict(sorted(length_dist.items()))
    
    def unique_words(self):
        """获取唯一单词"""
        return set(self.words)
    
    def words_starting_with(self, prefix):
        """查找以指定前缀开头的单词"""
        prefix = prefix.lower()
        return {word for word in self.words if word.startswith(prefix)}
    
    def longest_words(self, n=5):
        """查找最长的n个单词"""
        unique = list(set(self.words))
        unique.sort(key=len, reverse=True)
        return unique[:n]
    
    def print_report(self):
        """打印分析报告"""
        print("\n" + "=" * 70)
        print("文本分析报告".center(70))
        print("=" * 70)
        
        print(f"\n总单词数: {len(self.words)}")
        print(f"唯一单词数: {len(self.unique_words())}")
        
        print("\n【词频Top 10】")
        for rank, (word, count) in enumerate(self.word_frequency(10), 1):
            percentage = (count / len(self.words)) * 100
            print(f"  {rank}. {word}: {count}次 ({percentage:.2f}%)")
        
        print("\n【单词长度分布】")
        length_dist = self.word_length_distribution()
        for length, count in length_dist.items():
            bar = "█" * (count // 2)
            print(f"  {length}字母: {bar} ({count}个)")
        
        print("\n【最长的5个单词】")
        for i, word in enumerate(self.longest_words(5), 1):
            print(f"  {i}. {word} ({len(word)}字母)")
        
        print("\n【以'p'开头的单词】")
        p_words = self.words_starting_with('p')
        print(f"  {', '.join(sorted(p_words)[:10])}")
        if len(p_words) > 10:
            print(f"  ... 共{len(p_words)}个")
        
        print("\n" + "=" * 70)

# 测试文本
text = """
Python is a high-level, interpreted programming language with dynamic semantics.
Its high-level built-in data structures, combined with dynamic typing and dynamic
binding, make it very attractive for Rapid Application Development, as well as for
use as a scripting or glue language to connect existing components together.
Python's simple, easy to learn syntax emphasizes readability and therefore reduces
the cost of program maintenance. Python supports modules and packages, which
encourages program modularity and code reuse. The Python interpreter and the
extensive standard library are available in source or binary form without charge
for all major platforms, and can be freely distributed.
"""

analyzer = TextAnalyzer(text)
analyzer.print_report()
```


### 3.6.3 案例3：数据去重与清洗

```python
class DataCleaner:
    """数据清洗工具"""
    
    @staticmethod
    def remove_duplicates_simple(data):
        """简单去重（不保持顺序）"""
        return list(set(data))
    
    @staticmethod
    def remove_duplicates_ordered(data):
        """去重并保持原始顺序"""
        return list(dict.fromkeys(data))
    
    @staticmethod
    def remove_duplicates_by_key(data, key_func):
        """根据键函数去重"""
        seen = set()
        result = []
        for item in data:
            key = key_func(item)
            if key not in seen:
                seen.add(key)
                result.append(item)
        return result
    
    @staticmethod
    def clean_and_deduplicate(data):
        """清洗并去重：去除空值、None、空白字符串"""
        # 去除空值
        cleaned = [item for item in data if item and str(item).strip()]
        # 去除空白字符并转换为字符串
        cleaned = [str(item).strip() for item in cleaned]
        # 去重并保持顺序
        return list(dict.fromkeys(cleaned))
    
    @staticmethod
    def merge_and_deduplicate(*datasets):
        """合并多个数据集并去重"""
        merged = []
        for dataset in datasets:
            merged.extend(dataset)
        return list(dict.fromkeys(merged))
    
    @staticmethod
    def find_duplicates(data):
        """查找重复项"""
        counter = {}
        duplicates = {}
        
        for item in data:
            counter[item] = counter.get(item, 0) + 1
        
        for item, count in counter.items():
            if count > 1:
                duplicates[item] = count
        
        return duplicates

# 示例1：简单去重
print("=== 示例1：简单去重 ===")
data = [1, 2, 3, 2, 4, 1, 5, 3, 6]
print(f"原数据: {data}")
print(f"去重（无序）: {DataCleaner.remove_duplicates_simple(data)}")
print(f"去重（有序）: {DataCleaner.remove_duplicates_ordered(data)}")

# 示例2：清洗数据
print("\n=== 示例2：清洗并去重 ===")
dirty_data = ["apple", "", "banana", None, "  apple  ", "cherry", "", "banana", "   "]
print(f"脏数据: {dirty_data}")
print(f"清洗后: {DataCleaner.clean_and_deduplicate(dirty_data)}")

# 示例3：根据键函数去重
print("\n=== 示例3：根据属性去重 ===")
students = [
    {"id": 1, "name": "Alice", "age": 20},
    {"id": 2, "name": "Bob", "age": 22},
    {"id": 1, "name": "Alice", "age": 20},  # 重复
    {"id": 3, "name": "Charlie", "age": 21},
    {"id": 2, "name": "Bob", "age": 22},  # 重复
]
print("原数据:")
for s in students:
    print(f"  {s}")

# 根据ID去重
unique_students = DataCleaner.remove_duplicates_by_key(students, lambda x: x["id"])
print("\n根据ID去重:")
for s in unique_students:
    print(f"  {s}")

# 示例4：合并多个数据集
print("\n=== 示例4：合并数据集 ===")
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
list3 = [5, 6, 7, 8]
merged = DataCleaner.merge_and_deduplicate(list1, list2, list3)
print(f"列表1: {list1}")
print(f"列表2: {list2}")
print(f"列表3: {list3}")
print(f"合并结果: {merged}")

# 示例5：查找重复项
print("\n=== 示例5：查找重复项 ===")
data = ["apple", "banana", "apple", "cherry", "banana", "apple", "date"]
duplicates = DataCleaner.find_duplicates(data)
print(f"数据: {data}")
print(f"重复项: {duplicates}")

# 综合应用：处理真实数据
print("\n=== 综合应用：处理电子邮件列表 ===")
emails = [
    "alice@example.com",
    "bob@example.com",
    "  alice@example.com  ",  # 有空格
    "ALICE@EXAMPLE.COM",  # 大写
    "",
    None,
    "charlie@example.com",
    "bob@example.com",  # 重复
    "   ",
]

# 自定义清洗函数
def clean_email(email):
    if not email or not str(email).strip():
        return None
    return str(email).strip().lower()

# 清洗并去重
cleaned_emails = []
seen = set()
for email in emails:
    cleaned = clean_email(email)
    if cleaned and cleaned not in seen:
        seen.add(cleaned)
        cleaned_emails.append(cleaned)

print(f"原始邮件列表: {len(emails)}条")
print(f"清洗后: {len(cleaned_emails)}条")
print("结果:")
for email in cleaned_emails:
    print(f"  - {email}")
```

---

## 3.7 练习题

### 基础题（1-10题）

#### 练习1：列表基本操作
创建一个包含1到10的列表,然后：
1. 在列表末尾添加11
2. 在索引0处插入0
3. 删除值为5的元素
4. 输出列表的长度和最后一个元素

```python
# 你的代码
numbers = list(range(1, 11))
# TODO: 完成上述操作
```

<details>
<summary>参考答案</summary>

```python
numbers = list(range(1, 11))
print(f"原列表: {numbers}")

# 1. 在末尾添加11
numbers.append(11)
print(f"添加11后: {numbers}")

# 2. 在索引0处插入0
numbers.insert(0, 0)
print(f"插入0后: {numbers}")

# 3. 删除值为5的元素
numbers.remove(5)
print(f"删除5后: {numbers}")

# 4. 输出长度和最后一个元素
print(f"列表长度: {len(numbers)}")
print(f"最后一个元素: {numbers[-1]}")
```
</details>

#### 练习2：列表切片
给定列表`numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`,使用切片完成：
1. 获取前5个元素
2. 获取后5个元素
3. 获取所有偶数索引的元素
4. 反转列表

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# TODO: 使用切片完成上述操作
```

<details>
<summary>参考答案</summary>

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(f"前5个元素: {numbers[:5]}")  # [0, 1, 2, 3, 4]
print(f"后5个元素: {numbers[-5:]}")  # [5, 6, 7, 8, 9]
print(f"偶数索引元素: {numbers[::2]}")  # [0, 2, 4, 6, 8]
print(f"反转列表: {numbers[::-1]}")  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```
</details>

#### 练习3：列表推导式
使用列表推导式完成：
1. 生成1-20中所有偶数的平方
2. 提取字符串列表中长度大于5的单词
3. 将温度从华氏度转换为摄氏度（公式：C = (F-32) * 5/9）

```python
# 1. 偶数的平方
# TODO

# 2. 长度大于5的单词
words = ["cat", "elephant", "dog", "tiger", "ant", "python"]
# TODO

# 3. 温度转换
fahrenheit = [32, 50, 68, 86, 104]
# TODO
```

<details>
<summary>参考答案</summary>

```python
# 1. 偶数的平方
even_squares = [x**2 for x in range(1, 21) if x % 2 == 0]
print(f"偶数的平方: {even_squares}")

# 2. 长度大于5的单词
words = ["cat", "elephant", "dog", "tiger", "ant", "python"]
long_words = [word for word in words if len(word) > 5]
print(f"长单词: {long_words}")

# 3. 温度转换
fahrenheit = [32, 50, 68, 86, 104]
celsius = [(f - 32) * 5 / 9 for f in fahrenheit]
print(f"摄氏度: {[round(c, 1) for c in celsius]}")
```
</details>

#### 练习4：元组操作
创建一个表示RGB颜色的元组`color = (255, 128, 0)`,然后：
1. 解包元组到三个变量
2. 创建一个包含3个颜色元组的列表
3. 交换两个变量的值

<details>
<summary>参考答案</summary>

```python
# 1. 解包元组
color = (255, 128, 0)
red, green, blue = color
print(f"R={red}, G={green}, B={blue}")

# 2. 创建颜色列表
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]
print(f"颜色列表: {colors}")

# 3. 交换变量
a, b = 10, 20
print(f"交换前: a={a}, b={b}")
a, b = b, a
print(f"交换后: a={a}, b={b}")
```
</details>

#### 练习5：字典基本操作
创建一个学生信息字典,包含姓名、年龄、成绩,然后：
1. 添加"city"键
2. 修改"age"的值
3. 删除"成绩"键
4. 遍历所有键值对

<details>
<summary>参考答案</summary>

```python
student = {"name": "Alice", "age": 20, "score": 85}
print(f"原字典: {student}")

# 1. 添加city键
student["city"] = "北京"
print(f"添加city后: {student}")

# 2. 修改age
student["age"] = 21
print(f"修改age后: {student}")

# 3. 删除score
del student["score"]
print(f"删除score后: {student}")

# 4. 遍历键值对
print("遍历键值对:")
for key, value in student.items():
    print(f"  {key}: {value}")
```
</details>

#### 练习6：字典推导式
使用字典推导式完成：
1. 创建1-10的平方字典
2. 反转字典的键值
3. 根据分数过滤及格的学生

```python
# 1. 平方字典
# TODO

# 2. 反转字典
original = {"a": 1, "b": 2, "c": 3}
# TODO

# 3. 过滤及格学生
scores = {"Alice": 85, "Bob": 58, "Charlie": 92, "David": 45}
# TODO (>=60为及格)
```

<details>
<summary>参考答案</summary>

```python
# 1. 平方字典
squares = {x: x**2 for x in range(1, 11)}
print(f"平方字典: {squares}")

# 2. 反转字典
original = {"a": 1, "b": 2, "c": 3}
reversed_dict = {v: k for k, v in original.items()}
print(f"反转字典: {reversed_dict}")

# 3. 过滤及格学生
scores = {"Alice": 85, "Bob": 58, "Charlie": 92, "David": 45}
passed = {name: score for name, score in scores.items() if score >= 60}
print(f"及格学生: {passed}")
```
</details>

#### 练习7：集合操作
给定两个集合：
- set1 = {1, 2, 3, 4, 5}
- set2 = {4, 5, 6, 7, 8}

计算：
1. 并集
2. 交集
3. 差集（set1 - set2）
4. 对称差集

<details>
<summary>参考答案</summary>

```python
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print(f"并集: {set1 | set2}")  # {1, 2, 3, 4, 5, 6, 7, 8}
print(f"交集: {set1 & set2}")  # {4, 5}
print(f"差集: {set1 - set2}")  # {1, 2, 3}
print(f"对称差集: {set1 ^ set2}")  # {1, 2, 3, 6, 7, 8}
```
</details>

#### 练习8：数据去重
给定列表`data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]`,使用三种不同方法去重：
1. 使用set()
2. 使用dict.fromkeys()
3. 使用列表推导式

<details>
<summary>参考答案</summary>

```python
data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

# 方法1: 使用set（不保持顺序）
unique1 = list(set(data))
print(f"方法1: {unique1}")

# 方法2: 使用dict.fromkeys（保持顺序）
unique2 = list(dict.fromkeys(data))
print(f"方法2: {unique2}")

# 方法3: 使用列表推导式
seen = set()
unique3 = [x for x in data if not (x in seen or seen.add(x))]
print(f"方法3: {unique3}")
```
</details>

#### 练习9：嵌套数据结构
创建一个存储班级学生信息的嵌套结构：
```python
class_data = {
    "class_name": "高一(1)班",
    "students": [
        {"name": "张三", "age": 16, "scores": {"语文": 85, "数学": 90}},
        {"name": "李四", "age": 16, "scores": {"语文": 92, "数学": 88}}
    ]
}
```
1. 添加一个新学生
2. 修改某个学生的某科成绩
3. 计算班级某科的平均分

<details>
<summary>参考答案</summary>

```python
class_data = {
    "class_name": "高一(1)班",
    "students": [
        {"name": "张三", "age": 16, "scores": {"语文": 85, "数学": 90}},
        {"name": "李四", "age": 16, "scores": {"语文": 92, "数学": 88}}
    ]
}

# 1. 添加新学生
new_student = {"name": "王五", "age": 16, "scores": {"语文": 88, "数学": 95}}
class_data["students"].append(new_student)
print(f"添加后学生数: {len(class_data['students'])}")

# 2. 修改第一个学生的数学成绩
class_data["students"][0]["scores"]["数学"] = 95
print(f"张三的新成绩: {class_data['students'][0]['scores']}")

# 3. 计算语文平均分
chinese_scores = [s["scores"]["语文"] for s in class_data["students"]]
average = sum(chinese_scores) / len(chinese_scores)
print(f"语文平均分: {average:.2f}")
```
</details>

#### 练习10：数据转换
将以下数据结构互相转换：
1. 列表转字典：`[("a", 1), ("b", 2), ("c", 3)]`
2. 字典转列表：`{"a": 1, "b": 2, "c": 3}`
3. 字符串转集合：`"hello world"`

<details>
<summary>参考答案</summary>

```python
# 1. 列表转字典
pairs = [("a", 1), ("b", 2), ("c", 3)]
dict1 = dict(pairs)
print(f"列表转字典: {dict1}")

# 2. 字典转列表
dict2 = {"a": 1, "b": 2, "c": 3}
list1 = list(dict2.items())
print(f"字典转列表: {list1}")

# 3. 字符串转集合（去重）
text = "hello world"
char_set = set(text)
print(f"字符串转集合: {char_set}")
```
</details>

### 进阶题（11-20题）

#### 练习11：列表排序
对以下学生列表进行多条件排序：先按成绩降序,成绩相同按姓名升序
```python
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 85},
    {"name": "David", "score": 92}
]
```

<details>
<summary>参考答案</summary>

```python
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 85},
    {"name": "David", "score": 92}
]

# 多条件排序
sorted_students = sorted(students, key=lambda x: (-x["score"], x["name"]))
for s in sorted_students:
    print(f"{s['name']}: {s['score']}")
# Bob: 92
# David: 92
# Alice: 85
# Charlie: 85
```
</details>

#### 练习12：defaultdict应用
统计一段文本中每个单词出现的位置（索引）
```python
text = "the cat and the dog and the mouse"
# 期望输出: {"the": [0, 3, 6], "cat": [1], "and": [2, 5], ...}
```

<details>
<summary>参考答案</summary>

```python
from collections import defaultdict

text = "the cat and the dog and the mouse"
words = text.split()

positions = defaultdict(list)
for index, word in enumerate(words):
    positions[word].append(index)

print(dict(positions))
# {'the': [0, 3, 6], 'cat': [1], 'and': [2, 5], 'dog': [4], 'mouse': [7]}
```
</details>

#### 练习13：集合应用
找出三个列表的共同元素和独有元素
```python
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
list3 = [5, 6, 7, 8, 9]
```

<details>
<summary>参考答案</summary>

```python
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
list3 = [5, 6, 7, 8, 9]

set1, set2, set3 = set(list1), set(list2), set(list3)

# 共同元素（三者交集）
common = set1 & set2 & set3
print(f"共同元素: {common}")  # {5}

# list1独有的元素
unique1 = set1 - set2 - set3
print(f"list1独有: {unique1}")  # {1, 2}

# list2独有的元素
unique2 = set2 - set1 - set3
print(f"list2独有: {unique2}")  # set()

# list3独有的元素
unique3 = set3 - set1 - set2
print(f"list3独有: {unique3}")  # {8, 9}

# 所有元素的并集
all_elements = set1 | set2 | set3
print(f"所有元素: {sorted(all_elements)}")
```
</details>

#### 练习14：字典合并
合并多个字典,后面的字典覆盖前面的同名键
```python
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
dict3 = {"c": 5, "d": 6}
# 期望结果: {"a": 1, "b": 3, "c": 5, "d": 6}
```

<details>
<summary>参考答案</summary>

```python
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
dict3 = {"c": 5, "d": 6}

# 方法1: 使用update
merged = {}
merged.update(dict1)
merged.update(dict2)
merged.update(dict3)
print(f"方法1: {merged}")

# 方法2: 使用字典解包（Python 3.5+）
merged = {**dict1, **dict2, **dict3}
print(f"方法2: {merged}")

# 方法3: 使用|运算符（Python 3.9+）
merged = dict1 | dict2 | dict3
print(f"方法3: {merged}")
```
</details>

#### 练习15：数据分组
将学生列表按年龄分组
```python
students = [
    {"name": "Alice", "age": 20},
    {"name": "Bob", "age": 22},
    {"name": "Charlie", "age": 20},
    {"name": "David", "age": 21}
]
# 期望: {20: [...], 21: [...], 22: [...]}
```

<details>
<summary>参考答案</summary>

```python
from collections import defaultdict

students = [
    {"name": "Alice", "age": 20},
    {"name": "Bob", "age": 22},
    {"name": "Charlie", "age": 20},
    {"name": "David", "age": 21}
]

# 使用defaultdict
grouped = defaultdict(list)
for student in students:
    grouped[student["age"]].append(student["name"])

print(dict(grouped))
# {20: ['Alice', 'Charlie'], 22: ['Bob'], 21: ['David']}

# 使用字典推导式（另一种方式）
ages = set(s["age"] for s in students)
grouped2 = {age: [s["name"] for s in students if s["age"] == age] 
            for age in ages}
print(grouped2)
```
</details>

#### 练习16-20 参考答案

```python
# 练习16：列表扁平化
nested = [[1, 2], [3, 4], [5, 6]]
flattened = [num for sublist in nested for num in sublist]
print(f"扁平化: {flattened}")

# 练习17：字典反转（多值）
# 当多个键对应同一个值时,反转后一个值对应多个键
original = {"a": 1, "b": 2, "c": 1, "d": 2}
from collections import defaultdict
reversed_dict = defaultdict(list)
for key, value in original.items():
    reversed_dict[value].append(key)
print(f"反转（多值）: {dict(reversed_dict)}")

# 练习18：找出列表中出现次数最多的元素
from collections import Counter
data = [1, 2, 3, 2, 4, 2, 5, 2]
most_common = Counter(data).most_common(1)[0]
print(f"最常见元素: {most_common}")

# 练习19：两个列表的交集、并集、差集
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
intersection = list(set(list1) & set(list2))
union = list(set(list1) | set(list2))
difference = list(set(list1) - set(list2))
print(f"交集: {intersection}")
print(f"并集: {union}")
print(f"差集: {difference}")

# 练习20：嵌套字典的深度更新
def deep_update(base_dict, update_dict):
    """深度更新字典"""
    for key, value in update_dict.items():
        if key in base_dict and isinstance(base_dict[key], dict) and isinstance(value, dict):
            deep_update(base_dict[key], value)
        else:
            base_dict[key] = value
    return base_dict

base = {"a": 1, "b": {"c": 2, "d": 3}}
update = {"b": {"d": 4, "e": 5}, "f": 6}
result = deep_update(base, update)
print(f"深度更新: {result}")
```

### 挑战题（21-30题）

#### 练习21：实现LRU缓存
使用字典实现一个简单的LRU（最近最少使用）缓存

<details>
<summary>参考答案</summary>

```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.cache = OrderedDict()
        self.capacity = capacity
    
    def get(self, key):
        if key not in self.cache:
            return -1
        # 移到末尾（最近使用）
        self.cache.move_to_end(key)
        return self.cache[key]
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            # 删除最老的项（第一个）
            self.cache.popitem(last=False)

# 测试
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))  # 1
cache.put(3, 3)  # 删除key 2
print(cache.get(2))  # -1 (未找到)
```
</details>

#### 练习22：查找两个列表的差异
找出两个列表中新增、删除、修改的元素

```python
old_list = [{"id": 1, "value": "a"}, {"id": 2, "value": "b"}]
new_list = [{"id": 2, "value": "c"}, {"id": 3, "value": "d"}]
```

<details>
<summary>参考答案</summary>

```python
old_list = [{"id": 1, "value": "a"}, {"id": 2, "value": "b"}]
new_list = [{"id": 2, "value": "c"}, {"id": 3, "value": "d"}]

old_dict = {item["id"]: item for item in old_list}
new_dict = {item["id"]: item for item in new_list}

# 新增
added = [new_dict[id] for id in new_dict if id not in old_dict]
print(f"新增: {added}")  # [{'id': 3, 'value': 'd'}]

# 删除
removed = [old_dict[id] for id in old_dict if id not in new_dict]
print(f"删除: {removed}")  # [{'id': 1, 'value': 'a'}]

# 修改
modified = [{"id": id, "old": old_dict[id], "new": new_dict[id]}
            for id in old_dict if id in new_dict and old_dict[id] != new_dict[id]]
print(f"修改: {modified}")
# [{'id': 2, 'old': {'id': 2, 'value': 'b'}, 'new': {'id': 2, 'value': 'c'}}]
```
</details>

#### 练习23-30：更多挑战

```python
# 练习23：实现一个简单的词频统计器
def word_frequency_analyzer(text):
    """分析文本词频,返回Top N"""
    from collections import Counter
    import re
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words).most_common()

# 练习24：实现多键排序
def multi_key_sort(data, keys):
    """按多个键排序"""
    for key in reversed(keys):
        reverse = key.startswith('-')
        key_name = key[1:] if reverse else key
        data = sorted(data, key=lambda x: x[key_name], reverse=reverse)
    return data

# 练习25：合并重叠区间
def merge_intervals(intervals):
    """合并重叠的区间"""
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for current in intervals[1:]:
        last = merged[-1]
        if current[0] <= last[1]:
            merged[-1] = (last[0], max(last[1], current[1]))
        else:
            merged.append(current)
    return merged

# 测试
intervals = [(1, 3), (2, 6), (8, 10), (15, 18)]
print(merge_intervals(intervals))  # [(1, 6), (8, 10), (15, 18)]

# 练习26：实现字典的深度拷贝
import copy
def deep_copy_dict(d):
    return copy.deepcopy(d)

# 练习27：实现集合的幂集
def power_set(s):
    """生成集合的所有子集"""
    result = [[]]
    for elem in s:
        result.extend([subset + [elem] for subset in result])
    return result

# 测试
print(power_set([1, 2, 3]))

# 练习28：找出列表中所有重复的元素
def find_all_duplicates(lst):
    from collections import Counter
    counter = Counter(lst)
    return [item for item, count in counter.items() if count > 1]

# 练习29：实现一个简单的倒排索引
def build_inverted_index(documents):
    from collections import defaultdict
    index = defaultdict(set)
    for doc_id, content in documents.items():
        for word in content.split():
            index[word.lower()].add(doc_id)
    return dict(index)

# 测试
docs = {
    "doc1": "Python is great",
    "doc2": "Java is also great",
    "doc3": "Python is powerful"
}
print(build_inverted_index(docs))

# 练习30：实现一个简单的图（邻接表）
class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
    
    def add_edge(self, u, v):
        self.graph[u].append(v)
    
    def get_neighbors(self, u):
        return self.graph[u]

# 测试
g = Graph()
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 2)
print(dict(g.graph))
```
</details>

---

## 本章总结

### 核心要点回顾

1. **列表（List）**
   - 可变、有序的序列
   - 15+个核心方法：append, extend, insert, remove, pop, clear, index, count, sort, reverse, copy等
   - 列表推导式：简洁高效的列表创建方式
   - 时间复杂度：索引O(1),搜索O(n),插入/删除O(n)

2. **元组（Tuple）**
   - 不可变、有序的序列
   - 元组解包：优雅的多值赋值
   - namedtuple：具名元组,更好的可读性
   - 应用场景：固定数据、字典键、函数返回值

3. **字典（Dict）**
   - 键值对映射,Python 3.7+保持插入顺序
   - 15+个核心方法：get, setdefault, update, pop, popitem, keys, values, items等
   - 字典推导式：简洁创建字典
   - defaultdict：自动初始化的字典
   - 时间复杂度：查找/插入/删除都是O(1)

4. **集合（Set）**
   - 无序、唯一元素的集合
   - 集合运算：并集、交集、差集、对称差集
   - 快速成员检查：O(1)时间复杂度
   - 应用：去重、数学集合运算、快速查找

5. **性能对比**
   - 成员检查：集合/字典 >> 列表/元组
   - 索引访问：列表/元组最快
   - 末尾操作：列表append/pop效率高
   - 内存占用：元组 < 列表 < 集合 < 字典

### 选择指南

| 需求 | 推荐类型 | 理由 |
|------|----------|------|
| 需要索引访问 | 列表/元组 | O(1)索引 |
| 频繁修改 | 列表 | 可变 |
| 数据不变 | 元组 | 不可变,内存效率高 |
| 快速查找 | 集合/字典 | O(1)查找 |
| 键值映射 | 字典 | 天然支持 |
| 去重 | 集合 | 自动去重 |
| 保持顺序 | 列表/元组/字典 | 有序 |

### 最佳实践

1. **选择合适的数据类型**
   - 根据操作频率选择
   - 考虑内存和性能
   - 优先使用内置类型

2. **避免常见陷阱**
   - 注意可变/不可变类型的区别
   - 理解浅拷贝vs深拷贝
   - 小心列表的默认参数陷阱

3. **利用推导式**
   - 代码更简洁
   - 性能通常更好
   - 但要注意可读性

4. **合理使用collections模块**
   - defaultdict：自动初始化
   - Counter：计数器
   - OrderedDict：有序字典（3.7+已不必要）
   - namedtuple：具名元组

### 进阶方向

1. **深入理解底层实现**
   - CPython中列表的动态数组实现
   - 字典的哈希表实现
   - 集合的内部机制

2. **高级数据结构**
   - deque：双端队列
   - ChainMap：链式字典
   - heapq：堆队列

3. **函数式编程**
   - map, filter, reduce
   - 生成器表达式
   - itertools模块

---

**恭喜你完成第3章学习！**

掌握数据类型是Python编程的基础。通过本章的学习,你应该能够：
- ✅ 熟练使用列表、元组、字典、集合
- ✅ 理解各种数据类型的性能特征
- ✅ 根据场景选择合适的数据类型
- ✅ 使用推导式优雅地创建数据结构
- ✅ 运用数据类型解决实际问题

下一章我们将学习**控制流程**,包括条件语句、循环、异常处理等,让程序能够根据不同情况做出不同的决策。

---

**练习建议：**
1. 完成所有30道练习题
2. 尝试用不同数据类型实现同一功能,对比性能
3. 阅读优秀开源项目中数据类型的使用
4. 动手实现一个小项目,综合运用本章知识

**参考资源：**
- [Python官方文档 - 数据结构](https://docs.python.org/zh-cn/3/tutorial/datastructures.html)
- [Real Python - Lists and Tuples](https://realpython.com/python-lists-tuples/)
- [Real Python - Dictionaries](https://realpython.com/python-dicts/)
- [Python时间复杂度](https://wiki.python.org/moin/TimeComplexity)

---

**作者：** MiniMax Agent  
**创建日期：** 2025-11-02  
**版本：** 1.0

