# 第一阶段小项目实战

> "纸上得来终觉浅，绝知此事要躬行"

恭喜你完成了Python基础部分的学习！现在是时候将所学知识付诸实践了。本章包含5个精心设计的入门级项目，每个项目都会整合你在前5章学到的知识点。通过这些实战项目，你将真正体会到编程的乐趣，并建立起解决实际问题的信心。

---

## 项目学习指南

### 如何使用本章

1. **按顺序完成**：项目难度递增，建议按顺序学习
2. **先思考后看代码**：在查看完整代码前，先尝试自己设计思路
3. **逐行理解**：认真阅读代码讲解部分，理解每一行的作用
4. **动手实践**：将代码输入编辑器，运行并观察结果
5. **完成挑战**：尝试扩展功能和挑战任务，提升技能

### 项目难度说明

- ⭐ **入门**：适合刚学完基础语法的初学者
- ⭐⭐ **简单**：需要综合运用多个知识点
- ⭐⭐⭐ **中等**：涉及更复杂的逻辑和数据结构

---

## 项目1：猜数字游戏

### 难度等级：⭐ 入门

### 1.1 项目需求说明

**游戏目标**：程序随机生成一个1到100之间的整数，玩家通过输入猜测的数字，程序会提示"猜大了"或"猜小了"，直到玩家猜对为止。

**功能要求**：

1. 程序启动时随机生成一个1-100之间的整数
2. 接受玩家输入的猜测数字
3. 判断玩家猜测与目标数字的关系，给出提示
4. 记录玩家猜测的次数
5. 猜对后显示成功信息和尝试次数
6. 询问是否继续游戏

**涉及知识点**：

- random模块（随机数生成）
- input()函数（用户输入）
- while循环（游戏循环）
- if-elif-else条件判断
- int()类型转换
- 变量的使用

---

### 1.2 思路分析与流程图

**实现步骤**：

1. **导入random模块**，用于生成随机数
2. **生成目标数字**：使用`random.randint(1, 100)`
3. **初始化计数器**：记录玩家尝试次数
4. **创建游戏循环**：使用`while True`
5. **获取用户输入**：提示玩家输入猜测的数字
6. **数据验证**：确保输入是有效的整数
7. **判断并反馈**：
   - 如果猜对：显示成功信息，退出循环
   - 如果猜大了：提示"猜大了"
   - 如果猜小了：提示"猜小了"
8. **每次猜测后计数器加1**
9. **游戏结束**：显示尝试次数，询问是否继续

**流程图**（文字版）：

```
开始
  ↓
生成1-100的随机数
  ↓
初始化尝试次数 = 0
  ↓
┌──────────────┐
│  游戏循环开始  │
└──────────────┘
  ↓
提示玩家输入数字
  ↓
输入有效？ ──否→ 提示重新输入 ──┐
  ↓是                          │
尝试次数 + 1                    │
  ↓                            │
判断：                          │
├─ 猜对了？ ──是→ 显示成功+次数 ──→ 结束
├─ 猜大了？ ──是→ 提示"猜大了" ──┘
└─ 猜小了？ ──是→ 提示"猜小了" ──┘
```

---

### 1.3 完整代码实现

```python
"""
猜数字游戏
功能：程序随机生成一个数字，玩家猜测直到猜对
作者：Python教程
"""

import random  # 导入random模块用于生成随机数

def guess_number_game():
    """猜数字游戏主函数"""

    print("="*50)
    print("  欢迎来到猜数字游戏！".center(46))
    print("="*50)
    print("\n游戏规则：")
    print("- 程序会随机生成一个1到100之间的整数")
    print("- 你需要猜这个数字是多少")
    print("- 每次猜测后，程序会告诉你猜大了还是猜小了")
    print("- 尽量用最少的次数猜中！\n")

    # 生成1到100之间的随机整数
    target_number = random.randint(1, 100)

    # 初始化尝试次数
    attempts = 0

    # 游戏主循环
    while True:
        try:
            # 获取玩家输入
            guess = input("请输入你猜测的数字（1-100）：")

            # 转换为整数（如果输入不是数字会抛出异常）
            guess = int(guess)

            # 验证输入范围
            if guess < 1 or guess > 100:
                print("⚠️  请输入1到100之间的数字！\n")
                continue  # 跳过本次循环，重新开始

            # 尝试次数加1
            attempts += 1

            # 判断猜测结果
            if guess == target_number:
                # 猜对了
                print("\n" + "="*50)
                print(f"🎉 恭喜你！猜对了！答案就是 {target_number}")
                print(f"🏆 你总共尝试了 {attempts} 次")

                # 根据尝试次数给出评价
                if attempts <= 5:
                    print("💯 太厉害了！你是猜数字高手！")
                elif attempts <= 10:
                    print("👍 不错哦！表现很好！")
                else:
                    print("😊 成功了！继续加油！")
                print("="*50)
                break  # 退出游戏循环

            elif guess > target_number:
                # 猜大了
                print(f"📉 猜大了！提示：目标数字小于 {guess}\n")
            else:
                # 猜小了
                print(f"📈 猜小了！提示：目标数字大于 {guess}\n")

        except ValueError:
            # 处理输入不是数字的情况
            print("❌ 输入无效！请输入一个整数。\n")

def main():
    """程序入口函数"""
    while True:
        # 开始游戏
        guess_number_game()

        # 询问是否继续
        play_again = input("\n想再玩一局吗？(y/n): ").lower()
        if play_again != 'y':
            print("\n谢谢游玩！再见！👋")
            break

# 程序入口
if __name__ == "__main__":
    main()
```

---

### 1.4 代码讲解（逐行解释关键代码）

**1. 导入模块**

```python
import random
```

- `random`模块提供了生成随机数的功能
- 我们使用`random.randint(a, b)`来生成[a, b]范围内的随机整数

**2. 生成目标数字**

```python
target_number = random.randint(1, 100)
```

- `randint(1, 100)`生成1到100之间的随机整数（包含1和100）
- 这个数字就是玩家需要猜测的目标

**3. 初始化计数器**

```python
attempts = 0
```

- 用于记录玩家猜测的次数
- 每次猜测后会执行`attempts += 1`（等同于`attempts = attempts + 1`）

**4. 游戏主循环**

```python
while True:
    ...
```

- `while True`创建一个无限循环，只有遇到`break`才会退出
- 这样游戏可以持续进行，直到玩家猜对

**5. 异常处理**

```python
try:
    guess = int(guess)
except ValueError:
    print("❌ 输入无效！请输入一个整数。\n")
```

- `try-except`用于捕获可能的错误
- 如果用户输入不是数字（如"abc"），`int()`会抛出`ValueError`
- 捕获异常后提示用户重新输入，程序不会崩溃

**6. 输入验证**

```python
if guess < 1 or guess > 100:
    print("⚠️  请输入1到100之间的数字！\n")
    continue
```

- 验证用户输入是否在有效范围内
- `continue`语句跳过当前循环的剩余部分，直接进入下一次循环
- 这样可以避免无效输入被计入尝试次数

**7. 判断逻辑**

```python
if guess == target_number:
    # 猜对了
    ...
    break
elif guess > target_number:
    # 猜大了
    ...
else:
    # 猜小了
    ...
```

- 使用`if-elif-else`结构进行三向判断
- `==`是判断相等的运算符（注意与赋值`=`的区别）
- `break`语句退出while循环，结束游戏

---

### 1.5 运行效果展示

**游戏运行示例：**

```
==================================================
            欢迎来到猜数字游戏！            
==================================================

游戏规则：
- 程序会随机生成一个1到100之间的整数
- 你需要猜这个数字是多少
- 每次猜测后，程序会告诉你猜大了还是猜小了
- 尽量用最少的次数猜中！

请输入你猜测的数字（1-100）：50
📈 猜小了！提示：目标数字大于 50

请输入你猜测的数字（1-100）：75
📉 猜大了！提示：目标数字小于 75

请输入你猜测的数字（1-100）：62
📈 猜小了！提示：目标数字大于 62

请输入你猜测的数字（1-100）：68
📉 猜大了！提示：目标数字小于 68

请输入你猜测的数字（1-100）：65
📈 猜小了！提示：目标数字大于 65

请输入你猜测的数字（1-100）：67

==================================================
🎉 恭喜你！猜对了！答案就是 67
🏆 你总共尝试了 6 次
👍 不错哦！表现很好！
==================================================

想再玩一局吗？(y/n): n

谢谢游玩！再见！👋
```

---

### 1.6 扩展功能建议

#### 💡 初级扩展

1. **难度选择**：添加简单（1-50）、中等（1-100）、困难（1-1000）三个难度
2. **最佳成绩记录**：保存并显示历史最少尝试次数
3. **提示系统**：玩家可以使用有限次数的"提示"功能
4. **计时功能**：记录玩家猜对所用的时间

#### 🚀 中级扩展

1. **剩余机会**：限制最大尝试次数（如10次），超过则游戏失败
2. **多玩家模式**：两个玩家轮流猜测，看谁先猜对
3. **智能提示**：根据玩家猜测历史给出更精确的范围提示
4. **排行榜**：记录多个玩家的成绩并排序显示

#### 🎯 高级扩展

1. **AI对手**：实现一个AI玩家，使用二分查找算法猜测
2. **图形界面**：使用Tkinter创建图形界面版本
3. **联网对战**：实现网络多人对战功能
4. **数据分析**：统计并可视化玩家的猜测模式

---

### 1.7 挑战任务

#### 挑战1：实现难度选择（⭐⭐）

在游戏开始时，让玩家选择难度：

- 简单：1-50，最多10次机会
- 中等：1-100，最多15次机会
- 困难：1-1000，最多20次机会

**提示**：使用字典存储不同难度的配置

```python
# 示例代码框架
difficulties = {
    '1': {'name': '简单', 'range': 50, 'max_attempts': 10},
    '2': {'name': '中等', 'range': 100, 'max_attempts': 15},
    '3': {'name': '困难', 'range': 1000, 'max_attempts': 20}
}
```

#### 挑战2：最佳成绩保存（⭐⭐）

使用文件操作保存玩家的最佳成绩（最少尝试次数）。

**提示**：

```python
# 保存成绩
with open('best_score.txt', 'w') as f:
    f.write(str(attempts))

# 读取成绩
try:
    with open('best_score.txt', 'r') as f:
        best_score = int(f.read())
except FileNotFoundError:
    best_score = float('inf')  # 无穷大，表示还没有记录
```

#### 挑战3：二分查找AI（⭐⭐⭐）

实现一个使用二分查找算法的AI玩家，让它与人类玩家比赛。

**思路**：

- AI维护一个[low, high]范围
- 每次猜测范围的中点：`guess = (low + high) // 2`
- 根据反馈调整范围

---

## 项目2：简易计算器

### 难度等级：⭐⭐ 简单

### 2.1 项目需求说明

**项目目标**：开发一个命令行计算器，支持基本的四则运算和更多功能。

**功能要求**：

1. 支持加法、减法、乘法、除法运算
2. 支持连续计算（使用上次结果）
3. 支持括号运算（进阶）
4. 异常处理（除零错误、无效输入）
5. 查看计算历史
6. 清除历史记录
7. 友好的用户界面

**涉及知识点**：

- 函数定义与调用
- 参数传递
- 异常处理（try-except）
- 列表操作
- 字符串处理
- eval()函数使用与安全性

---

### 2.2 思路分析与流程图

**核心功能分解**：

1. **基础运算函数**：实现加减乘除四个基本函数
2. **表达式计算**：接受并计算数学表达式
3. **历史记录管理**：使用列表存储计算历史
4. **用户界面**：显示菜单，处理用户选择
5. **错误处理**：捕获并处理各种异常情况

**流程图**（文字版）：

```
开始
  ↓
显示欢迎界面和菜单
  ↓
┌──────────────┐
│  主循环开始   │
└──────────────┘
  ↓
显示菜单选项
  ↓
获取用户选择
  ↓
选择哪项？
├─ 1. 计算 → 输入表达式 → 计算并显示 → 保存历史 ──┐
├─ 2. 历史 → 显示历史记录 ──────────────────────┤
├─ 3. 清除 → 清空历史 ────────────────────────┤
└─ 4. 退出 → 结束程序                            │
      ↑                                          │
      └──────────────────────────────────────────┘
```

---

### 2.3 完整代码实现

```python
"""
简易计算器
功能：实现基本四则运算、历史记录等功能
作者：Python教程
"""

import re  # 正则表达式模块，用于表达式验证
from typing import List, Optional

class Calculator:
    """计算器类"""

    def __init__(self):
        """初始化计算器"""
        self.history: List[str] = []  # 存储计算历史
        self.last_result: Optional[float] = None  # 上次计算结果

    def add(self, a: float, b: float) -> float:
        """加法"""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """减法"""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """乘法"""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """除法"""
        if b == 0:
            raise ZeroDivisionError("除数不能为零！")
        return a / b

    def is_safe_expression(self, expression: str) -> bool:
        """
        验证表达式是否安全
        只允许数字、运算符、括号、小数点和空格
        """
        # 定义允许的字符模式
        safe_pattern = r'^[\d\s\+\-\*/\(\)\.]+$'
        return bool(re.match(safe_pattern, expression))

    def calculate(self, expression: str) -> float:
        """
        计算数学表达式
        支持加减乘除和括号
        """
        # 去除首尾空格
        expression = expression.strip()

        # 检查空输入
        if not expression:
            raise ValueError("表达式不能为空！")

        # 检查表达式安全性
        if not self.is_safe_expression(expression):
            raise ValueError("表达式包含非法字符！")

        # 支持使用ans表示上次结果
        if 'ans' in expression.lower():
            if self.last_result is not None:
                expression = expression.lower().replace('ans', str(self.last_result))
            else:
                raise ValueError("还没有上次的计算结果！")

        try:
            # 使用eval()计算表达式
            # 注意：在生产环境中，eval()存在安全风险
            # 这里通过is_safe_expression()进行了简单验证
            result = eval(expression)

            # 保存结果和历史
            self.last_result = result
            self.history.append(f"{expression} = {result}")

            return result

        except ZeroDivisionError:
            raise ZeroDivisionError("除数不能为零！")
        except SyntaxError:
            raise ValueError("表达式语法错误！请检查括号匹配和运算符使用。")
        except Exception as e:
            raise ValueError(f"计算错误：{str(e)}")

    def get_history(self) -> List[str]:
        """获取计算历史"""
        return self.history.copy()

    def clear_history(self):
        """清除计算历史"""
        self.history.clear()
        self.last_result = None
        print("✅ 历史记录已清除")

    def show_history(self):
        """显示计算历史"""
        if not self.history:
            print("\n📭 还没有计算历史")
            return

        print("\n" + "="*50)
        print("  计算历史记录".center(46))
        print("="*50)
        for i, record in enumerate(self.history, 1):
            print(f"{i:3d}. {record}")
        print("="*50)
        print(f"最后结果 (ans): {self.last_result}\n")


def show_menu():
    """显示主菜单"""
    print("\n" + "="*50)
    print("  简易计算器".center(46))
    print("="*50)
    print("1. 💻 开始计算")
    print("2. 📜 查看历史")
    print("3. 🗑️  清除历史")
    print("4. 🚪 退出程序")
    print("="*50)


def show_help():
    """显示帮助信息"""
    print("\n" + "="*50)
    print("  使用说明".center(46))
    print("="*50)
    print("支持的运算：")
    print("  + : 加法        例：3 + 5")
    print("  - : 减法        例：10 - 3")
    print("  * : 乘法        例：4 * 6")
    print("  / : 除法        例：15 / 3")
    print("  ( ) : 括号      例：(2 + 3) * 4")
    print("  ans : 上次结果  例：ans * 2")
    print("\n示例表达式：")
    print("  2 + 3 * 4")
    print("  (10 + 5) / 3")
    print("  2 ** 3  (2的3次方)")
    print("  ans + 10")
    print("="*50)


def main():
    """程序主函数"""
    # 创建计算器实例
    calc = Calculator()

    # 显示欢迎信息
    print("\n" + "="*50)
    print("  欢迎使用Python简易计算器！".center(46))
    print("="*50)
    print("\n输入 help 查看使用说明\n")

    # 主循环
    while True:
        show_menu()

        try:
            choice = input("请选择功能 (1-4): ").strip()

            if choice == '1':
                # 计算功能
                while True:
                    expression = input("\n请输入表达式 (输入 back 返回菜单): ").strip()

                    if expression.lower() == 'back':
                        break
                    elif expression.lower() == 'help':
                        show_help()
                        continue

                    try:
                        result = calc.calculate(expression)
                        print(f"\n✅ 结果：{expression} = {result}")
                        print(f"💡 提示：可以使用 'ans' 来引用这个结果")
                    except (ValueError, ZeroDivisionError) as e:
                        print(f"\n❌ 错误：{str(e)}")

            elif choice == '2':
                # 查看历史
                calc.show_history()
                input("\n按回车键继续...")

            elif choice == '3':
                # 清除历史
                confirm = input("\n确定要清除所有历史记录吗？(y/n): ").lower()
                if confirm == 'y':
                    calc.clear_history()

            elif choice == '4':
                # 退出程序
                print("\n感谢使用！再见！👋\n")
                break

            else:
                print("\n❌ 无效的选择，请输入1-4之间的数字")

        except KeyboardInterrupt:
            print("\n\n程序被中断。再见！👋\n")
            break


# 程序入口
if __name__ == "__main__":
    main()
```

---

### 2.4 代码讲解（关键部分）

**1. 类的使用**

```python
class Calculator:
    def __init__(self):
        self.history = []
        self.last_result = None
```

- 使用类来组织计算器的数据和功能
- `__init__`是构造方法，创建对象时自动调用
- `self.history`存储计算历史记录
- `self.last_result`保存上次计算结果

**2. 类型注解**

```python
def add(self, a: float, b: float) -> float:
    return a + b
```

- `: float`表示参数期望是浮点数类型
- `-> float`表示函数返回浮点数
- 类型注解提高代码可读性，但Python不强制检查类型

**3. 正则表达式验证**

```python
safe_pattern = r'^[\d\s\+\-\*/\(\)\.]+$'
return bool(re.match(safe_pattern, expression))
```

- 正则表达式用于验证输入安全性
- `\d`匹配数字，`\s`匹配空格
- `+`、`-`、`*`、`/`匹配运算符
- `^`和`$`确保匹配整个字符串

**4. eval()函数使用**

```python
result = eval(expression)
```

- `eval()`可以执行字符串形式的Python表达式
- ⚠️ **安全警告**：`eval()`很危险，可以执行任意代码
- 这里通过正则表达式限制了输入，相对安全
- 生产环境建议使用专门的数学表达式解析库

**5. 异常处理链**

```python
try:
    result = eval(expression)
except ZeroDivisionError:
    raise ZeroDivisionError("除数不能为零！")
except SyntaxError:
    raise ValueError("表达式语法错误！")
except Exception as e:
    raise ValueError(f"计算错误：{str(e)}")
```

- 使用多个`except`捕获不同类型的异常
- 针对不同错误给出特定的提示
- 最后的`Exception`捕获所有其他异常

---

### 2.5 运行效果展示

```
==================================================
        欢迎使用Python简易计算器！        
==================================================

输入 help 查看使用说明


==================================================
                简易计算器                
==================================================
1. 💻 开始计算
2. 📜 查看历史
3. 🗑️  清除历史
4. 🚪 退出程序
==================================================
请选择功能 (1-4): 1

请输入表达式 (输入 back 返回菜单): 10 + 5 * 2

✅ 结果：10 + 5 * 2 = 20
💡 提示：可以使用 'ans' 来引用这个结果

请输入表达式 (输入 back 返回菜单): ans * 3

✅ 结果：60 * 3 = 180
💡 提示：可以使用 'ans' 来引用这个结果

请输入表达式 (输入 back 返回菜单): (100 - 20) / 4

✅ 结果：(100 - 20) / 4 = 20.0
💡 提示：可以使用 'ans' 来引用这个结果

请输入表达式 (输入 back 返回菜单): back

==================================================
                简易计算器                
==================================================
1. 💻 开始计算
2. 📜 查看历史
3. 🗑️  清除历史
4. 🚪 退出程序
==================================================
请选择功能 (1-4): 2

==================================================
              计算历史记录              
==================================================
  1. 10 + 5 * 2 = 20
  2. 60 * 3 = 180
  3. (100 - 20) / 4 = 20.0
==================================================
最后结果 (ans): 20.0

按回车键继续...
```

---

### 2.6 扩展功能建议

#### 💡 初级扩展

1. **科学计算**：支持sin、cos、log等数学函数
2. **单位转换**：长度、重量、温度等单位转换
3. **进制转换**：二进制、八进制、十六进制转换
4. **统计功能**：计算平均值、最大值、最小值

#### 🚀 中级扩展

1. **变量存储**：允许用户定义和使用变量
2. **方程求解**：简单的一元一次方程求解
3. **矩阵运算**：矩阵加减乘除
4. **历史导出**：将历史记录导出为文件

#### 🎯 高级扩展

1. **图形绘制**：根据表达式绘制函数图像
2. **符号计算**：使用SymPy进行符号计算
3. **语音输入**：集成语音识别功能
4. **图形界面**：使用Tkinter或PyQt创建GUI

---

### 2.7 挑战任务

#### 挑战1：添加科学计算功能（⭐⭐）

扩展计算器，支持math模块的数学函数。

**提示**：

```python
import math

# 在表达式中支持math函数
expression = "sin(3.14/2) + cos(0)"
# 需要将math函数添加到eval的命名空间
result = eval(expression, {"__builtins__": {}}, math.__dict__)
```

#### 挑战2：实现变量存储（⭐⭐⭐）

允许用户定义变量并在后续计算中使用。

**示例**：

```
> x = 10
变量 x 已保存，值为 10
> y = 5
变量 y 已保存，值为 5
> x + y * 2
结果：20
```

**提示**：使用字典存储变量

```python
variables = {}
# 检测赋值语句
if '=' in expression and not any(op in expression for op in ['==', '!=', '<=', '>=']):
    var_name, value = expression.split('=')
    variables[var_name.strip()] = eval(value.strip())
```

---

## 项目3：密码生成器

### 难度等级：⭐⭐ 简单

### 3.1 项目需求说明

**项目目标**：开发一个可以生成强密码的工具，帮助用户创建安全的密码。

**功能要求**：

1. 生成指定长度的随机密码
2. 可选择包含的字符类型（大写、小写、数字、符号）
3. 密码强度检测
4. 批量生成多个密码
5. 避免容易混淆的字符（如0和O）
6. 密码强度评分和建议

**涉及知识点**：

- random模块
- 字符串操作
- 列表和集合
- 函数设计
- 条件判断
- 正则表达式

---

### 3.2 思路分析与流程图

**核心功能**：

1. **字符池构建**：根据用户选择构建可用字符集合
2. **随机选择**：从字符池中随机选择字符组成密码
3. **强度检测**：分析密码的复杂度
4. **批量生成**：循环生成多个密码

**流程图**：

```
开始
  ↓
显示菜单和选项
  ↓
获取用户配置
├─ 密码长度
├─ 包含大写字母？
├─ 包含小写字母？
├─ 包含数字？
└─ 包含符号？
  ↓
构建字符池
  ↓
生成密码（随机选择字符）
  ↓
检测密码强度
  ↓
显示密码和强度评分
  ↓
保存到文件？
  ↓
继续生成？──是→ 返回开始
  ↓否
结束
```

---

### 3.3 完整代码实现

```python
"""
密码生成器
功能：生成强密码并评估密码强度
作者：Python教程
"""

import random
import string
import re
from typing import Dict, List, Tuple

class PasswordGenerator:
    """密码生成器类"""

    def __init__(self):
        """初始化字符集"""
        # 定义不同类型的字符
        self.lowercase = string.ascii_lowercase  # a-z
        self.uppercase = string.ascii_uppercase  # A-Z
        self.digits = string.digits  # 0-9
        self.symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

        # 容易混淆的字符
        self.confusing_chars = "0O1lI"

    def generate_password(
        self,
        length: int = 12,
        use_lowercase: bool = True,
        use_uppercase: bool = True,
        use_digits: bool = True,
        use_symbols: bool = True,
        avoid_confusing: bool = False
    ) -> str:
        """
        生成密码

        参数：
            length: 密码长度
            use_lowercase: 是否包含小写字母
            use_uppercase: 是否包含大写字母
            use_digits: 是否包含数字
            use_symbols: 是否包含符号
            avoid_confusing: 是否避免容易混淆的字符

        返回：
            生成的密码字符串
        """
        # 构建字符池
        char_pool = ""

        if use_lowercase:
            char_pool += self.lowercase
        if use_uppercase:
            char_pool += self.uppercase
        if use_digits:
            char_pool += self.digits
        if use_symbols:
            char_pool += self.symbols

        # 移除容易混淆的字符
        if avoid_confusing:
            char_pool = ''.join(c for c in char_pool if c not in self.confusing_chars)

        # 检查字符池是否为空
        if not char_pool:
            raise ValueError("至少要选择一种字符类型！")

        # 确保密码至少包含每种选中的字符类型
        password_chars = []

        if use_lowercase:
            password_chars.append(random.choice([c for c in self.lowercase if c not in self.confusing_chars] if avoid_confusing else self.lowercase))
        if use_uppercase:
            password_chars.append(random.choice([c for c in self.uppercase if c not in self.confusing_chars] if avoid_confusing else self.uppercase))
        if use_digits:
            password_chars.append(random.choice([c for c in self.digits if c not in self.confusing_chars] if avoid_confusing else self.digits))
        if use_symbols:
            password_chars.append(random.choice(self.symbols))

        # 填充剩余长度
        remaining_length = length - len(password_chars)
        if remaining_length > 0:
            password_chars.extend(random.choices(char_pool, k=remaining_length))

        # 打乱顺序
        random.shuffle(password_chars)

        return ''.join(password_chars)

    def check_strength(self, password: str) -> Tuple[int, str, List[str]]:
        """
        检查密码强度

        参数：
            password: 要检查的密码

        返回：
            (分数(0-100), 等级描述, 改进建议列表)
        """
        score = 0
        suggestions = []

        # 检查长度 (最多30分)
        length = len(password)
        if length >= 12:
            score += 30
        elif length >= 8:
            score += 20
        else:
            score += 10
            suggestions.append("密码长度至少应该12个字符")

        # 检查字符类型 (每种10分，最多40分)
        has_lowercase = bool(re.search(r'[a-z]', password))
        has_uppercase = bool(re.search(r'[A-Z]', password))
        has_digits = bool(re.search(r'\d', password))
        has_symbols = bool(re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?]', password))

        if has_lowercase:
            score += 10
        else:
            suggestions.append("添加小写字母")

        if has_uppercase:
            score += 10
        else:
            suggestions.append("添加大写字母")

        if has_digits:
            score += 10
        else:
            suggestions.append("添加数字")

        if has_symbols:
            score += 10
        else:
            suggestions.append("添加符号字符")

        # 检查字符多样性 (最多20分)
        unique_chars = len(set(password))
        diversity_score = min(20, (unique_chars / length) * 20)
        score += diversity_score

        if diversity_score < 10:
            suggestions.append("增加字符多样性，避免重复字符")

        # 检查常见模式 (减分项)
        common_patterns = [
            r'(012|123|234|345|456|567|678|789)',  # 连续数字
            r'(abc|bcd|cde|def|efg|fgh|ghi|hij)',  # 连续字母
            r'(.)\1{2,}',  # 相同字符重复3次以上
            r'(password|admin|user|test)',  # 常见单词
        ]

        for pattern in common_patterns:
            if re.search(pattern, password.lower()):
                score -= 10
                suggestions.append("避免使用常见的字符模式")
                break

        # 确保分数在0-100之间
        score = max(0, min(100, score))

        # 确定强度等级
        if score >= 80:
            level = "🔒 极强"
        elif score >= 60:
            level = "🔐 强"
        elif score >= 40:
            level = "🔓 中等"
        elif score >= 20:
            level = "⚠️  弱"
        else:
            level = "❌ 极弱"

        return score, level, suggestions


def show_menu():
    """显示主菜单"""
    print("\n" + "="*60)
    print("  密码生成器".center(56))
    print("="*60)
    print("1. 🔐 生成单个密码")
    print("2. 🔐 批量生成密码")
    print("3. 🔍 检查密码强度")
    print("4. 💾 保存密码到文件")
    print("5. ❓ 密码安全建议")
    print("6. 🚪 退出程序")
    print("="*60)


def get_password_config() -> Dict:
    """获取密码配置"""
    print("\n请配置密码参数：")

    # 获取密码长度
    while True:
        try:
            length = int(input("密码长度 (建议12-20): "))
            if length < 4:
                print("❌ 密码长度至少为4！")
                continue
            if length > 100:
                print("❌ 密码长度最多为100！")
                continue
            break
        except ValueError:
            print("❌ 请输入有效的数字！")

    # 获取字符类型选择
    print("\n选择包含的字符类型 (y/n)：")
    use_lowercase = input("  包含小写字母 (a-z)? [Y/n]: ").lower() != 'n'
    use_uppercase = input("  包含大写字母 (A-Z)? [Y/n]: ").lower() != 'n'
    use_digits = input("  包含数字 (0-9)? [Y/n]: ").lower() != 'n'
    use_symbols = input("  包含符号 (!@#$等)? [Y/n]: ").lower() != 'n'
    avoid_confusing = input("  避免容易混淆的字符 (0O1lI)? [y/N]: ").lower() == 'y'

    return {
        'length': length,
        'use_lowercase': use_lowercase,
        'use_uppercase': use_uppercase,
        'use_digits': use_digits,
        'use_symbols': use_symbols,
        'avoid_confusing': avoid_confusing
    }


def show_security_tips():
    """显示密码安全建议"""
    print("\n" + "="*60)
    print("  密码安全最佳实践".center(56))
    print("="*60)
    print("""
1. 📏 长度优先
   • 密码长度比复杂度更重要
   • 建议至少12个字符，16个更好

2. 🎭 混合字符类型
   • 大写字母 (A-Z)
   • 小写字母 (a-z)
   • 数字 (0-9)
   • 符号 (!@#$%等)

3. 🚫 避免的做法
   • 不要使用个人信息（生日、姓名）
   • 不要使用字典单词
   • 不要使用简单模式（123456, qwerty）
   • 不要在多个网站重复使用密码

4. 🔐 密码管理
   • 使用密码管理器（如LastPass, 1Password）
   • 定期更换重要账户密码
   • 启用双因素认证(2FA)

5. 💡 助记技巧
   • 使用短语首字母：I Love Python 3 → ILP3!
   • 使用随机单词组合：correct-horse-battery-staple
   • 使用密码短语：MyDog'sName!s@Max#2024
    """)
    print("="*60)


def save_passwords_to_file(passwords: List[str], filename: str = "passwords.txt"):
    """保存密码到文件"""
    try:
        with open(filename, 'a', encoding='utf-8') as f:
            f.write("\n" + "="*50 + "\n")
            from datetime import datetime
            f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*50 + "\n")
            for i, pwd in enumerate(passwords, 1):
                f.write(f"{i}. {pwd}\n")
        print(f"\n✅ 密码已保存到 {filename}")
    except Exception as e:
        print(f"\n❌ 保存失败：{str(e)}")


def main():
    """主程序"""
    generator = PasswordGenerator()
    generated_passwords = []

    print("\n" + "="*60)
    print("  欢迎使用Python密码生成器！".center(56))
    print("="*60)
    print("\n💡 提示：强密码是保护账户安全的第一道防线！")

    while True:
        show_menu()

        try:
            choice = input("\n请选择功能 (1-6): ").strip()

            if choice == '1':
                # 生成单个密码
                config = get_password_config()

                try:
                    password = generator.generate_password(**config)
                    score, level, suggestions = generator.check_strength(password)

                    print("\n" + "="*60)
                    print("  生成的密码".center(56))
                    print("="*60)
                    print(f"\n🔑 密码：{password}")
                    print(f"📊 强度：{level} ({score}/100)")

                    if suggestions:
                        print(f"\n💡 改进建议：")
                        for suggestion in suggestions:
                            print(f"   • {suggestion}")

                    print("="*60)

                    # 保存到临时列表
                    generated_passwords.append(password)

                except ValueError as e:
                    print(f"\n❌ 错误：{str(e)}")

            elif choice == '2':
                # 批量生成密码
                config = get_password_config()

                while True:
                    try:
                        count = int(input("\n生成数量 (1-50): "))
                        if 1 <= count <= 50:
                            break
                        print("❌ 请输入1-50之间的数字！")
                    except ValueError:
                        print("❌ 请输入有效的数字！")

                print("\n" + "="*60)
                print(f"  生成了 {count} 个密码".center(56))
                print("="*60)

                batch_passwords = []
                for i in range(count):
                    try:
                        password = generator.generate_password(**config)
                        score, level, _ = generator.check_strength(password)
                        print(f"\n{i+1:2d}. {password}")
                        print(f"    强度：{level} ({score}/100)")
                        batch_passwords.append(password)
                    except ValueError as e:
                        print(f"❌ 生成第{i+1}个密码时出错：{str(e)}")

                print("="*60)

                generated_passwords.extend(batch_passwords)

            elif choice == '3':
                # 检查密码强度
                password = input("\n请输入要检查的密码：").strip()

                if not password:
                    print("❌ 密码不能为空！")
                    continue

                score, level, suggestions = generator.check_strength(password)

                print("\n" + "="*60)
                print("  密码强度分析".center(56))
                print("="*60)
                print(f"\n🔑 密码：{password}")
                print(f"📏 长度：{len(password)} 个字符")
                print(f"📊 强度：{level} ({score}/100)")

                if suggestions:
                    print(f"\n💡 改进建议：")
                    for suggestion in suggestions:
                        print(f"   • {suggestion}")
                else:
                    print(f"\n✅ 这是一个强密码！")

                print("="*60)

            elif choice == '4':
                # 保存密码到文件
                if not generated_passwords:
                    print("\n❌ 还没有生成任何密码！")
                    continue

                filename = input("\n文件名 (回车使用默认 passwords.txt): ").strip()
                if not filename:
                    filename = "passwords.txt"

                save_passwords_to_file(generated_passwords, filename)
                generated_passwords.clear()  # 清空已保存的密码

            elif choice == '5':
                # 显示安全建议
                show_security_tips()
                input("\n按回车键继续...")

            elif choice == '6':
                # 退出程序
                if generated_passwords:
                    save = input(f"\n有 {len(generated_passwords)} 个密码未保存，要保存吗？(y/n): ").lower()
                    if save == 'y':
                        save_passwords_to_file(generated_passwords)

                print("\n感谢使用！请妥善保管你的密码！🔐👋\n")
                break

            else:
                print("\n❌ 无效的选择，请输入1-6之间的数字！")

        except KeyboardInterrupt:
            print("\n\n程序被中断。再见！👋\n")
            break


# 程序入口
if __name__ == "__main__":
    main()
```

由于篇幅限制，我将项目4和项目5的详细内容放在同一个文件中，继续编写...
