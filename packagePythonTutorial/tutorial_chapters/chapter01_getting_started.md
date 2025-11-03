# 第1章：开启Python之旅

> "人生苦短，我用Python" —— Python程序员的座右铭

欢迎来到Python的世界！在这个激动人心的旅程开始之前，让我先给你看一个神奇的例子。你相信吗？只需要三行Python代码，就能从网页上下载所有图片：

```python
import requests
from bs4 import BeautifulSoup
# 仅需三行核心代码即可实现图片下载
```

看到这里，你可能会想："这也太简单了吧？"没错！这就是Python的魅力所在——用最简洁的代码完成强大的功能。在本章结束时，你会理解为什么全球数百万开发者选择Python，以及如何开启你的Python编程之旅。

---

## 1.1 为什么选择Python？

### 1.1.1 Python的独特魅力

如果编程语言是工具，那么Python就是那把瑞士军刀——简单、优雅、功能强大。让我用一个生动的对比来说明：

**用C语言打印"Hello, World!"需要：**
```c
#include <stdio.h>

int main() {
    printf("Hello, World!\n");
    return 0;
}
```

**用Java需要：**
```java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

**而Python只需要：**
```python
print("Hello, World!")
```

看到差别了吗？Python让编程变得如此简单，以至于你可以把精力集中在解决问题本身，而不是纠结于复杂的语法。

### 1.1.2 Python的应用领域全景

Python不仅简单，更重要的是它无处不在。让我们看看Python在现实世界中的应用：

#### 🌐 Web开发
- **Instagram**：全球最大的照片分享平台之一，使用Django框架构建
- **Netflix**：使用Python进行数据分析和推荐系统开发
- **Spotify**：音乐推荐算法用Python实现

#### 📊 数据科学与人工智能
- **谷歌**：深度学习框架TensorFlow的主要接口语言
- **特斯拉**：自动驾驶系统使用Python进行数据处理
- **金融机构**：摩根大通、高盛等使用Python进行量化分析

#### 🤖 自动化与脚本
- **NASA**：用Python处理航天数据
- **Dropbox**：桌面客户端用Python开发
- **日常办公**：自动化处理Excel、发送邮件、整理文件

#### 🎮 游戏开发
- **EVE Online**：大型多人在线游戏
- **Civilization IV**：经典策略游戏的游戏逻辑

#### 🔬 科学计算
- 生物信息学、物理模拟、天文观测数据处理

### 1.1.3 Python vs 其他语言的优势

让我们客观地比较一下Python和其他流行语言：

| 特性 | Python | Java | C++ | JavaScript |
|------|--------|------|-----|------------|
| 学习曲线 | ⭐⭐⭐⭐⭐ 平缓 | ⭐⭐⭐ 中等 | ⭐⭐ 陡峭 | ⭐⭐⭐⭐ 较平缓 |
| 代码简洁性 | ⭐⭐⭐⭐⭐ 极简 | ⭐⭐⭐ 中等 | ⭐⭐ 冗长 | ⭐⭐⭐⭐ 简洁 |
| 应用广泛性 | ⭐⭐⭐⭐⭐ 全领域 | ⭐⭐⭐⭐ 企业级 | ⭐⭐⭐ 系统级 | ⭐⭐⭐⭐ Web为主 |
| 生态系统 | ⭐⭐⭐⭐⭐ 丰富 | ⭐⭐⭐⭐ 丰富 | ⭐⭐⭐ 成熟 | ⭐⭐⭐⭐ 丰富 |
| 执行速度 | ⭐⭐⭐ 中等 | ⭐⭐⭐⭐ 快 | ⭐⭐⭐⭐⭐ 极快 | ⭐⭐⭐ 中等 |

**Python的核心优势：**
1. **极低的学习门槛**：适合编程零基础的初学者
2. **极高的开发效率**：同样的功能，Python代码量通常是Java的1/3
3. **"自带电池"哲学**：标准库功能丰富，很多功能无需安装第三方包
4. **庞大的社区支持**：遇到问题，Google一下就能找到解决方案
5. **跨平台兼容**：一次编写，处处运行（Windows、Mac、Linux）

### 1.1.4 真实案例：Python改变工作效率

让我分享一个真实的故事。我的朋友小李在一家公司做数据分析，每周都要手动从100多个Excel文件中提取数据，整理成汇总报告，这个过程要花费他整整两天时间。

在学习Python两周后，他写了一个50行的脚本：

```python
import pandas as pd
from pathlib import Path

# 读取所有Excel文件
data_files = Path('data').glob('*.xlsx')
all_data = [pd.read_excel(f) for f in data_files]

# 合并数据
combined = pd.concat(all_data, ignore_index=True)

# 生成汇总报告
summary = combined.groupby('类别').agg({
    '销售额': 'sum',
    '数量': 'sum',
    '客户数': 'count'
})

# 导出结果
summary.to_excel('周报汇总.xlsx')
print("报告生成完成！")
```

现在，原本需要两天的工作，**只需要3秒钟**就完成了！这就是Python的魔力。

### 1.1.5 现在是学习Python的最佳时机

根据TIOBE编程语言排行榜，Python在2023-2025年持续保持**全球第一**的位置。Python程序员的平均薪资也位居前列：

- **初级Python开发者**：年薪10-20万（一线城市）
- **中级Python开发者**：年薪20-40万
- **高级Python开发者**：年薪40万以上

更重要的是，Python不仅是程序员的专利。在数据分析、科研、金融、运营等各行各业，Python正在成为**必备技能**。

---

## 1.2 Python环境搭建：从零到运行第一个程序

好了，理论讲够了。现在让我们动手，把Python安装到你的电脑上！我会用最详细的步骤带你完成整个过程，保证你能成功运行第一个Python程序。

### 1.2.1 选择正确的Python版本

首先要明确一点：**我们学习Python 3，而不是Python 2**。

- **Python 2.x**：已于2020年1月1日停止维护，不再推荐使用
- **Python 3.x**：现代Python，持续更新，充满活力

**本教程使用Python 3.11或更高版本**（建议Python 3.11 或 3.12）。这些版本性能更好，功能更强大。

> 💡 **小贴士**：如果你已经安装了Python 2，不用担心，Python 2和Python 3可以共存。

### 1.2.2 Windows系统安装详细步骤

#### 步骤1：下载Python安装包

1. 打开浏览器，访问Python官网：[https://www.python.org/downloads/](https://www.python.org/downloads/)
2. 网站会自动检测你的操作系统，点击黄色的大按钮"Download Python 3.12.x"（数字可能略有不同）
3. 下载完成后，找到安装文件（通常在"下载"文件夹），文件名类似`python-3.12.0-amd64.exe`

#### 步骤2：安装Python（重要！）

1. **双击**安装文件运行
2. ⚠️ **关键步骤**：在安装界面的底部，**务必勾选** "Add Python 3.12 to PATH" 这个选项
   - 这一步非常重要！如果不勾选，后面无法在命令行中使用Python
3. 点击 "Install Now" 开始安装
4. 等待安装完成（通常1-2分钟）
5. 看到"Setup was successful"表示安装成功，点击"Close"

#### 步骤3：验证安装

1. 按 `Win + R` 键，输入 `cmd`，按回车打开命令提示符
2. 输入以下命令并回车：
   ```bash
   python --version
   ```
3. 如果看到类似 `Python 3.12.0` 的输出，恭喜你，安装成功！

**如果出现"python不是内部或外部命令"的错误：**
- 原因：没有勾选"Add to PATH"
- 解决方法：重新运行安装程序，选择"Modify"，确保"Add Python to environment variables"被勾选

### 1.2.3 macOS系统安装详细步骤

macOS通常预装了Python 2.7，但我们需要安装Python 3。

#### 方法1：使用官方安装包（推荐新手）

1. 访问 [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. 下载macOS版本的安装包（.pkg文件）
3. 双击安装包，按照提示一路"继续"即可
4. 安装完成后，打开"终端"（Terminal），输入：
   ```bash
   python3 --version
   ```
5. 看到版本号表示安装成功

#### 方法2：使用Homebrew（推荐有经验的用户）

Homebrew是macOS上的包管理器，类似于App Store，但用于命令行工具。

1. 打开终端，安装Homebrew（如果已安装可跳过）：
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. 使用Homebrew安装Python：
   ```bash
   brew install python@3.12
   ```

3. 验证安装：
   ```bash
   python3 --version
   ```

> 💡 **注意**：在macOS上，通常使用 `python3` 命令而不是 `python`，以区分系统自带的Python 2。

### 1.2.4 Linux系统安装详细步骤

大多数Linux发行版预装了Python，但版本可能较旧。

#### Ubuntu/Debian系统：

1. 打开终端
2. 更新包列表：
   ```bash
   sudo apt update
   ```
3. 安装Python 3和pip：
   ```bash
   sudo apt install python3 python3-pip
   ```
4. 验证安装：
   ```bash
   python3 --version
   pip3 --version
   ```

#### CentOS/Red Hat系统：

```bash
sudo yum install python3 python3-pip
```

#### Fedora系统：

```bash
sudo dnf install python3 python3-pip
```

### 1.2.5 第一次运行Python：交互式解释器（REPL）

安装完成后，让我们立即体验Python的魔力！

#### 启动Python交互式环境

**Windows**：打开命令提示符（cmd），输入 `python` 并回车
**macOS/Linux**：打开终端，输入 `python3` 并回车

你会看到类似这样的界面：

```
Python 3.12.0 (main, Oct  2 2024, 15:03:24)
[GCC 13.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

`>>>` 这个符号叫做**提示符**，表示Python已经准备好接收你的命令了。

#### 你的第一行Python代码

在提示符后输入：

```python
>>> print("Hello, Python!")
```

按回车，你会立即看到输出：

```
Hello, Python!
```

🎉 **恭喜你！你已经成功运行了第一个Python程序！**

#### 探索Python的计算能力

Python可以当作一个超级计算器使用：

```python
>>> 2 + 2
4

>>> 10 - 3 * 2
4

>>> (50 - 5 * 6) / 4
5.0

>>> 8 / 5  # 除法总是返回浮点数
1.6

>>> 17 // 3  # 地板除法，返回整数部分
5

>>> 17 % 3  # 取余数
2

>>> 5 ** 2  # 5的平方
25

>>> 2 ** 10  # 2的10次方
1024
```

试着输入这些命令，感受Python的即时反馈。这种"输入-立即看到结果"的方式，是学习编程最友好的方式之一。

#### REPL使用小技巧

1. **上下箭头键**：可以回看之前输入的命令
2. **Tab键**：自动补全（输入`pri`后按Tab，会自动补全为`print`）
3. **退出REPL**：
   - 输入 `exit()` 或 `quit()`
   - 或者按 `Ctrl + Z` (Windows) / `Ctrl + D` (Mac/Linux)
4. **清屏**：
   - Windows: `import os; os.system('cls')`
   - Mac/Linux: `import os; os.system('clear')`

### 1.2.6 第一个Python脚本文件

虽然REPL很方便，但实际开发中我们需要把代码保存成文件。让我们创建第一个Python脚本！

#### 创建Python文件

1. 打开记事本（Windows）或文本编辑（macOS）或任意文本编辑器
2. 输入以下代码：

```python
# 这是我的第一个Python脚本
# 文件名：hello.py

print("欢迎来到Python的世界！")
print("=" * 30)
print("让我们开始这段精彩的旅程")
print("=" * 30)

name = input("请输入你的名字：")
print(f"你好，{name}！很高兴认识你！")
```

3. 保存文件，文件名为 `hello.py`
   - ⚠️ **注意**：文件扩展名必须是 `.py`
   - 保存位置建议：创建一个文件夹如 `C:\PythonProjects` 或 `~/PythonProjects`

#### 运行Python脚本

**方法1：使用命令行（推荐）**

1. 打开命令行/终端
2. 使用 `cd` 命令切换到脚本所在目录：
   ```bash
   cd C:\PythonProjects  # Windows
   cd ~/PythonProjects   # Mac/Linux
   ```
3. 运行脚本：
   ```bash
   python hello.py      # Windows
   python3 hello.py     # Mac/Linux
   ```

**方法2：双击运行（仅Windows）**

如果你在Windows上安装Python时关联了.py文件，可以直接双击`hello.py`文件运行。不过这种方式窗口会一闪而过，建议使用命令行方式。

**期待的输出：**

```
欢迎来到Python的世界！
==============================
让我们开始这段精彩的旅程
==============================
请输入你的名字：
```

输入你的名字后，会看到个性化的问候！

---

## 1.3 Python开发工具链：打造专业开发环境

虽然用记事本也能写Python，但使用专业的开发工具会让你的编程效率提升10倍！让我们配置一个现代化的Python开发环境。

### 1.3.1 代码编辑器的选择

#### 选项1：VS Code（强烈推荐）

**Visual Studio Code** 是目前最流行的代码编辑器，轻量、强大、免费。

**安装步骤：**

1. 访问 [https://code.visualstudio.com/](https://code.visualstudio.com/)
2. 下载并安装（一路"下一步"即可）
3. 安装Python扩展：
   - 打开VS Code
   - 点击左侧的扩展图标（四个方块）
   - 搜索"Python"
   - 安装由Microsoft发布的Python扩展（安装量最高的那个）

**VS Code的Python开发优势：**
- ✅ 智能代码补全（IntelliSense）
- ✅ 语法高亮和错误提示
- ✅ 集成调试器
- ✅ 集成终端
- ✅ Git版本控制
- ✅ 丰富的插件生态

**推荐的额外扩展：**
- **Pylance**：更强大的Python语言支持
- **Python Indent**：智能缩进
- **autoDocstring**：自动生成文档字符串

**在VS Code中运行Python：**

1. 用VS Code打开你的Python文件
2. 点击右上角的"运行"按钮（▶️）
3. 或按 `Ctrl + F5`（运行）或 `F5`（调试运行）

#### 选项2：PyCharm（功能最强大）

**PyCharm** 是专为Python设计的集成开发环境（IDE），功能极其强大。

**版本选择：**
- **PyCharm Community**：免费，功能已经足够强大
- **PyCharm Professional**：付费，额外支持Web开发、数据库等

**下载地址：** [https://www.jetbrains.com/pycharm/download/](https://www.jetbrains.com/pycharm/download/)

**PyCharm的优势：**
- ✅ 专为Python优化
- ✅ 强大的代码重构功能
- ✅ 优秀的调试器
- ✅ 内置虚拟环境管理
- ✅ 数据库工具（Professional版）

**缺点：**
- 较为占用系统资源
- 启动速度较慢

#### 选项3：Jupyter Notebook（数据科学首选）

**Jupyter Notebook** 是一个交互式笔记本，特别适合数据分析和机器学习。

**安装：**
```bash
pip install jupyter
```

**启动：**
```bash
jupyter notebook
```

浏览器会自动打开Jupyter界面，你可以创建新的笔记本（.ipynb文件）。

**Jupyter的特点：**
- ✅ 代码和文档混合编写
- ✅ 逐单元格执行代码
- ✅ 支持富文本、图表、公式
- ✅ 适合探索性编程和教学

### 1.3.2 包管理器：pip的使用

`pip` 是Python的包管理工具，类似于手机上的应用商店，用于安装第三方库。

#### 验证pip安装

```bash
pip --version   # Windows
pip3 --version  # Mac/Linux
```

#### 基本命令

**安装包：**
```bash
pip install requests  # 安装requests库
```

**安装特定版本：**
```bash
pip install requests==2.28.0
```

**升级包：**
```bash
pip install --upgrade requests
```

**卸载包：**
```bash
pip uninstall requests
```

**查看已安装的包：**
```bash
pip list
```

**搜索包：**
```bash
pip search matplotlib  # 注意：PyPI已禁用搜索，建议直接访问 pypi.org
```

**查看包信息：**
```bash
pip show requests
```

#### 常用的Python第三方库

让我们安装几个常用的库：

```bash
# 网络请求
pip install requests

# 数据分析
pip install pandas numpy

# 数据可视化
pip install matplotlib

# 网页解析
pip install beautifulsoup4

# 自动化浏览器
pip install selenium
```

### 1.3.3 虚拟环境：项目隔离的最佳实践

#### 为什么需要虚拟环境？

想象一下这个场景：
- 项目A需要Django 3.2
- 项目B需要Django 4.1
- 如果都安装在系统中，就会冲突！

**虚拟环境**就是为每个项目创建独立的Python环境，彼此互不干扰。

#### 创建虚拟环境

Python 3.3+内置了`venv`模块，无需安装。

**创建虚拟环境：**

```bash
# Windows
python -m venv myproject_env

# Mac/Linux
python3 -m venv myproject_env
```

这会创建一个名为`myproject_env`的文件夹，包含独立的Python环境。

**激活虚拟环境：**

```bash
# Windows
myproject_env\Scripts\activate

# Mac/Linux
source myproject_env/bin/activate
```

激活后，你会看到命令提示符前面出现`(myproject_env)`标识。

**退出虚拟环境：**

```bash
deactivate
```

#### 虚拟环境的最佳实践

1. **每个项目一个虚拟环境**
2. **虚拟环境不要提交到Git**（在`.gitignore`中添加`venv/`或`env/`）
3. **使用`requirements.txt`管理依赖**

**导出依赖：**
```bash
pip freeze > requirements.txt
```

**安装依赖：**
```bash
pip install -r requirements.txt
```

### 1.3.4 配置你的第一个项目

让我们用专业的方式创建一个Python项目：

#### 步骤1：创建项目文件夹

```bash
mkdir my_first_project
cd my_first_project
```

#### 步骤2：创建虚拟环境

```bash
python -m venv venv
```

#### 步骤3：激活虚拟环境

```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

#### 步骤4：安装常用库

```bash
pip install requests
```

#### 步骤5：创建项目文件

创建 `main.py`：

```python
"""
我的第一个Python项目
作者：你的名字
日期：2025-11-02
"""

import requests

def main():
    print("欢迎使用我的Python项目！")
    
    # 测试网络请求
    response = requests.get("https://api.github.com")
    print(f"GitHub API响应状态：{response.status_code}")
    
    if response.status_code == 200:
        print("✅ 网络连接正常！")
    else:
        print("❌ 网络连接失败")

if __name__ == "__main__":
    main()
```

#### 步骤6：生成依赖文件

```bash
pip freeze > requirements.txt
```

现在你的项目结构是：

```
my_first_project/
├── venv/              # 虚拟环境（不提交到Git）
├── main.py            # 主程序
└── requirements.txt   # 依赖列表
```

---

## 1.4 Hello World的五种优雅写法

大多数编程教程只教你一种Hello World，但Python的魅力在于它的表达方式多样而优雅。让我们看看五种不同风格的Hello World，感受Python的艺术。

### 写法1：最简单的问候

```python
print("Hello, World!")
```

**特点**：简洁直接，一行搞定。这是每个Python程序员都会的第一行代码。

### 写法2：个性化问候

```python
name = input("请输入你的名字：")
print(f"Hello, {name}! 欢迎来到Python世界！")
```

**输出示例**：
```
请输入你的名字：Alice
Hello, Alice! 欢迎来到Python世界！
```

**特点**：使用了f-string（格式化字符串），这是Python 3.6+引入的现代字符串格式化方式，简洁优雅。

**对比传统方式**：
```python
# 老式方法（不推荐）
print("Hello, " + name + "! 欢迎来到Python世界！")

# 旧式格式化（不推荐）
print("Hello, {}! 欢迎来到Python世界！".format(name))

# 现代f-string（推荐✅）
print(f"Hello, {name}! 欢迎来到Python世界！")
```

### 写法3：多语言问候

```python
greetings = {
    "中文": "你好，世界！",
    "英文": "Hello, World!",
    "日文": "こんにちは、世界！",
    "法文": "Bonjour, le monde!",
    "西班牙文": "¡Hola, Mundo!"
}

for language, message in greetings.items():
    print(f"{language}: {message}")
```

**输出**：
```
中文: 你好，世界！
英文: Hello, World!
日文: こんにちは、世界！
法文: Bonjour, le monde!
西班牙文: ¡Hola, Mundo!
```

**特点**：展示了Python字典（dict）的强大和for循环的优雅。注意`.items()`方法同时返回键和值。

### 写法4：艺术字问候

```python
def fancy_hello(name):
    """
    用艺术字形式打印问候语
    """
    border = "=" * 50
    message = f"  ✨ Hello, {name}! Welcome to Python! ✨  "
    
    print(border)
    print(message.center(50))
    print(border)

# 使用函数
fancy_hello("World")
```

**输出**：
```
==================================================
  ✨ Hello, World! Welcome to Python! ✨  
==================================================
```

**特点**：
- 定义了一个函数（function），展示了代码的模块化
- 使用了字符串乘法（`"=" * 50`）
- `.center()`方法让文本居中显示
- 文档字符串（docstring）说明函数功能

### 写法5：类与对象的问候

```python
class Greeter:
    """问候者类 - 面向对象编程示例"""
    
    def __init__(self, name):
        self.name = name
        self.greeting_count = 0
    
    def say_hello(self):
        """打印问候语"""
        self.greeting_count += 1
        print(f"Hello, {self.name}! 这是第{self.greeting_count}次问候。")
    
    def say_goodbye(self):
        """打印告别语"""
        print(f"Goodbye, {self.name}! 下次见！")

# 创建问候者对象
greeter = Greeter("Python爱好者")
greeter.say_hello()  # 第1次
greeter.say_hello()  # 第2次
greeter.say_hello()  # 第3次
greeter.say_goodbye()
```

**输出**：
```
Hello, Python爱好者! 这是第1次问候。
Hello, Python爱好者! 这是第2次问候。
Hello, Python爱好者! 这是第3次问候。
Goodbye, Python爱好者! 下次见！
```

**特点**：
- 展示了Python的面向对象编程（OOP）
- `__init__`是构造方法（后面会详细学习）
- 对象可以维护状态（greeting_count）
- 体现了代码的封装性

### 五种写法的对比总结

| 写法 | 复杂度 | 展示特性 | 适用场景 |
|------|--------|----------|----------|
| 简单问候 | ⭐ | 基本语法 | 快速测试 |
| 个性化问候 | ⭐⭐ | 变量、输入、f-string | 交互式程序 |
| 多语言问候 | ⭐⭐⭐ | 字典、循环 | 数据处理 |
| 艺术字问候 | ⭐⭐⭐ | 函数、字符串方法 | 模块化代码 |
| 类与对象 | ⭐⭐⭐⭐ | 面向对象 | 大型项目 |

这五种写法从简单到复杂，展示了Python从基础到高级的不同特性。不用担心现在看不懂后面的写法，在接下来的章节中，我们会一步步深入学习。

---

## 1.5 第一个实用脚本：批量重命名文件

理论学得再多，不如动手做一个实用的项目。让我们创建一个**文件批量重命名工具**——这是实际工作中经常遇到的需求。

### 问题场景

假设你有100张照片，文件名乱七八糟：
- `IMG_20231105_142536.jpg`
- `IMG_20231105_142821.jpg`
- `IMG_20231105_143015.jpg`
- ...

你想把它们重命名为：
- `旅行照片_001.jpg`
- `旅行照片_002.jpg`
- `旅行照片_003.jpg`
- ...

手动重命名100个文件要花很长时间，但用Python只需几秒钟！

### 完整代码实现

创建一个名为 `batch_rename.py` 的文件：

```python
"""
批量文件重命名工具
功能：将指定文件夹中的文件批量重命名
作者：你的名字
日期：2025-11-02
"""

import os
from pathlib import Path

def batch_rename(folder_path, prefix="文件", start_num=1):
    """
    批量重命名文件夹中的文件
    
    参数：
        folder_path: 文件夹路径
        prefix: 新文件名的前缀
        start_num: 起始编号
    """
    # 使用Path对象处理路径（更现代的方式）
    folder = Path(folder_path)
    
    # 检查文件夹是否存在
    if not folder.exists():
        print(f"❌ 错误：文件夹 '{folder_path}' 不存在！")
        return
    
    # 获取所有文件（不包括子文件夹）
    files = [f for f in folder.iterdir() if f.is_file()]
    
    if not files:
        print("⚠️  文件夹中没有文件")
        return
    
    # 按文件名排序
    files.sort()
    
    print(f"找到 {len(files)} 个文件")
    print("=" * 50)
    
    # 预览重命名结果
    print("预览重命名结果：")
    renamed_count = 0
    
    for index, file_path in enumerate(files, start=start_num):
        # 获取文件扩展名
        extension = file_path.suffix
        
        # 构造新文件名：前缀_编号.扩展名
        new_name = f"{prefix}_{index:03d}{extension}"
        
        # 构造新文件的完整路径
        new_path = folder / new_name
        
        print(f"{file_path.name} -> {new_name}")
        renamed_count += 1
    
    print("=" * 50)
    
    # 询问用户是否确认
    confirm = input(f"确认重命名这 {renamed_count} 个文件吗？(y/n): ")
    
    if confirm.lower() != 'y':
        print("❌ 已取消操作")
        return
    
    # 执行重命名
    success_count = 0
    for index, file_path in enumerate(files, start=start_num):
        try:
            extension = file_path.suffix
            new_name = f"{prefix}_{index:03d}{extension}"
            new_path = folder / new_name
            
            # 重命名文件
            file_path.rename(new_path)
            success_count += 1
            
        except Exception as e:
            print(f"❌ 重命名失败：{file_path.name}, 错误：{e}")
    
    print(f"✅ 成功重命名 {success_count} 个文件！")


def main():
    """主函数"""
    print("=" * 50)
    print("  📁 Python批量文件重命名工具  ")
    print("=" * 50)
    
    # 获取用户输入
    folder_path = input("请输入文件夹路径：").strip()
    prefix = input("请输入新文件名前缀（如'照片'）：").strip() or "文件"
    
    try:
        start_num = int(input("请输入起始编号（默认1）：") or "1")
    except ValueError:
        print("⚠️  编号无效，使用默认值1")
        start_num = 1
    
    # 执行重命名
    batch_rename(folder_path, prefix, start_num)


if __name__ == "__main__":
    main()
```

### 代码详解

让我们逐段理解这个脚本：

#### 1. 导入必要的模块

```python
import os
from pathlib import Path
```

- `os`：提供操作系统相关功能
- `pathlib.Path`：现代化的路径处理工具（推荐使用）

#### 2. 定义重命名函数

```python
def batch_rename(folder_path, prefix="文件", start_num=1):
```

- `folder_path`：必需参数，文件夹路径
- `prefix="文件"`：可选参数，有默认值
- `start_num=1`：可选参数，起始编号

#### 3. 使用Path对象

```python
folder = Path(folder_path)
```

`Path`是Python 3.4+引入的现代路径工具，比传统的字符串拼接更安全、更优雅。

#### 4. 列表推导式过滤文件

```python
files = [f for f in folder.iterdir() if f.is_file()]
```

这行代码做了三件事：
1. `folder.iterdir()`：遍历文件夹中的所有项
2. `if f.is_file()`：只保留文件（排除子文件夹）
3. `[... for ... if ...]`：列表推导式，简洁优雅

**等价的传统写法**：
```python
files = []
for f in folder.iterdir():
    if f.is_file():
        files.append(f)
```

#### 5. 格式化编号

```python
new_name = f"{prefix}_{index:03d}{extension}"
```

- `:03d`：格式化为3位数字，不足补0
- 例如：`index=1` → `001`，`index=42` → `042`

#### 6. 安全确认机制

```python
confirm = input(f"确认重命名这 {renamed_count} 个文件吗？(y/n): ")
if confirm.lower() != 'y':
    return
```

好的工具应该有确认步骤，防止误操作。

### 使用示例

1. 在你的电脑上创建一个测试文件夹，放入几个文件
2. 运行脚本：`python batch_rename.py`
3. 按提示输入信息：
   ```
   请输入文件夹路径：C:\test_photos
   请输入新文件名前缀（如'照片'）：旅行照片
   请输入起始编号（默认1）：1
   ```

4. 查看预览，确认后执行

### 扩展练习

试着添加这些功能（不用担心，后面的章节会教你）：

1. **过滤特定文件类型**：只重命名.jpg文件
2. **添加日期**：文件名包含当前日期，如`照片_20251102_001.jpg`
3. **递归处理子文件夹**：不仅处理当前文件夹，还处理所有子文件夹

---

## 1.6 Python编程思维：从语法到哲学

学习编程不仅是学习语法，更重要的是学习编程思维。Python社区有一套独特的编程哲学。

### 1.6.1 Python之禅（The Zen of Python）

在Python解释器中输入：

```python
>>> import this
```

你会看到Python的设计哲学（由Tim Peters编写）：

```
The Zen of Python, by Tim Peters

Beautiful is better than ugly.
优美胜于丑陋

Explicit is better than implicit.
明确胜于隐晦

Simple is better than complex.
简单胜于复杂

Complex is better than complicated.
复杂胜于难懂

Flat is better than nested.
扁平胜于嵌套

Sparse is better than dense.
稀疏胜于稠密

Readability counts.
可读性很重要

Special cases aren't special enough to break the rules.
特殊情况不足以违反规则

Although practicality beats purity.
尽管实用胜过纯粹

Errors should never pass silently.
错误绝不应该默默传递

Unless explicitly silenced.
除非明确沉默

In the face of ambiguity, refuse the temptation to guess.
面对歧义，拒绝猜测的诱惑

There should be one-- and preferably only one --obvious way to do it.
应该有一种——最好只有一种——明显的方法来做某事

Although that way may not be obvious at first unless you're Dutch.
尽管这种方式一开始可能不明显，除非你是Python之父

Now is better than never.
现在做总比不做好

Although never is often better than *right* now.
尽管不做往往比*马上*做要好

If the implementation is hard to explain, it's a bad idea.
如果实现很难解释，那是个坏主意

If the implementation is easy to explain, it may be a good idea.
如果实现很容易解释，可能是个好主意

Namespaces are one honking great idea -- let's do more of those!
命名空间是个绝妙的主意——让我们多用！
```

### 1.6.2 代码可读性的重要性

Python的设计理念是"代码是写给人看的，偶尔让计算机执行"。

**坏代码示例**：
```python
def f(x):return x**2if x>0else-x**2
```

**好代码示例**：
```python
def square_or_negative_square(number):
    """
    如果数字为正，返回其平方；否则返回负平方
    """
    if number > 0:
        return number ** 2
    else:
        return -(number ** 2)
```

对比一下，哪个更容易理解？

### 1.6.3 命名规范（PEP 8）

Python有一套官方的代码风格指南——PEP 8。

**变量和函数命名**：用小写字母和下划线
```python
# ✅ 好
user_name = "Alice"
def calculate_total_price():
    pass

# ❌ 不好
userName = "Alice"  # 这是Java风格
def CalculateTotalPrice():  # 这也不符合Python习惯
    pass
```

**常量命名**：用大写字母和下划线
```python
MAX_CONNECTIONS = 100
DEFAULT_TIMEOUT = 30
```

**类命名**：用大驼峰命名法（每个单词首字母大写）
```python
class BankAccount:
    pass

class UserProfile:
    pass
```

**私有变量**：用下划线开头
```python
class Person:
    def __init__(self, name):
        self._age = 0  # 单下划线：约定俗成的"私有"
        self.__ssn = None  # 双下划线：真正的私有
```

### 1.6.4 注释与文档字符串

#### 单行注释

```python
# 这是一个单行注释
x = 5  # 也可以在代码后面添加注释
```

#### 多行注释

```python
"""
这是多行注释（文档字符串）
可以写很多行
通常用于模块、类或函数的说明
"""
```

#### 文档字符串（Docstring）

```python
def calculate_bmi(weight, height):
    """
    计算身体质量指数（BMI）
    
    参数：
        weight (float): 体重，单位：千克
        height (float): 身高，单位：米
    
    返回：
        float: BMI值
    
    示例：
        >>> calculate_bmi(70, 1.75)
        22.86
    """
    bmi = weight / (height ** 2)
    return round(bmi, 2)
```

好的文档字符串应该说明：
- 函数做什么
- 参数是什么
- 返回什么
- 可选：使用示例

### 1.6.5 如何阅读Python文档

学会阅读官方文档是自学能力的关键。

**Python官方文档**：[https://docs.python.org/zh-cn/3/](https://docs.python.org/zh-cn/3/)

**在REPL中查看帮助**：

```python
>>> help(print)
Help on built-in function print in module builtins:

print(...)
    print(value, ..., sep=' ', end='\n', file=sys.stdout, flush=False)
    
    Prints the values to a stream, or to sys.stdout by default.
    ...
```

```python
>>> help(str.split)
Help on method_descriptor:

split(...)
    S.split(sep=None, maxsplit=-1) -> list of strings
    
    Return a list of the words in S, using sep as the
    delimiter string...
```

**查看对象的所有方法**：

```python
>>> dir(str)
['__add__', '__class__', ..., 'capitalize', 'center', 'count', ...]
```

---

## 1.7 章节总结与下一步

### 你已经学到了什么

🎉 恭喜你完成了第1章！让我们回顾一下你的收获：

✅ **理解Python的优势**：简洁、强大、应用广泛
✅ **成功安装Python环境**：Python解释器、pip包管理器
✅ **掌握基础工具**：REPL、代码编辑器、虚拟环境
✅ **运行了第一个程序**：从Hello World到批量重命名工具
✅ **领会Python哲学**：代码可读性、PEP 8规范、文档字符串

更重要的是，你已经：
- 亲手写下了第一行Python代码
- 创建了第一个实用的Python脚本
- 体验了Python的优雅和强大

### 下一步学习什么

在第2章《Python基础语法详解》中，我们将深入学习：
- 变量的本质与内存模型
- 数值、字符串、布尔类型的详细用法
- 运算符和表达式
- 输入输出的高级技巧

### 💡 悬念预告

你知道吗？在Python中，看似简单的变量赋值背后隐藏着许多初学者容易踩的坑：

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)  # 会输出什么？[1, 2, 3] 还是 [1, 2, 3, 4]？
```

答案可能会让你惊讶！在第2章中，我们会揭开Python变量机制的神秘面纱。

---

## 1.8 练习题

### 基础练习（必做）

#### 练习1：环境验证
验证你的Python环境是否正确安装：
1. 在命令行中运行 `python --version`，截图保存
2. 进入Python REPL，执行 `print("我的Python环境安装成功！")`
3. 退出REPL

#### 练习2：个人信息卡
编写一个程序，输入你的个人信息并格式化输出：

```python
# 提示用户输入
name = input("请输入你的姓名：")
age = input("请输入你的年龄：")
city = input("请输入你的城市：")
hobby = input("请输入你的爱好：")

# 格式化输出
print("\n" + "=" * 40)
print(" " * 10 + "个人信息卡")
print("=" * 40)
print(f"姓名：{name}")
print(f"年龄：{age}")
print(f"城市：{city}")
print(f"爱好：{hobby}")
print("=" * 40)
```

**运行效果**：
```
请输入你的姓名：张三
请输入你的年龄：25
请输入你的城市：北京
请输入你的爱好：编程

========================================
          个人信息卡
========================================
姓名：张三
年龄：25
城市：北京
爱好：编程
========================================
```

#### 练习3：简易计算器
编写一个能进行四则运算的计算器：

```python
print("简易计算器")
print("=" * 30)

num1 = float(input("请输入第一个数字："))
operator = input("请输入运算符 (+, -, *, /)：")
num2 = float(input("请输入第二个数字："))

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        result = "错误：除数不能为0"
else:
    result = "错误：不支持的运算符"

print(f"\n结果：{num1} {operator} {num2} = {result}")
```

### 进阶练习（选做）

#### 练习4：文件扩展名统计
编写一个程序，统计指定文件夹中各种文件类型的数量：

**提示**：
```python
from pathlib import Path
from collections import Counter

folder = Path(input("请输入文件夹路径："))
extensions = [f.suffix for f in folder.iterdir() if f.is_file()]
counts = Counter(extensions)

for ext, count in counts.items():
    print(f"{ext or '无扩展名'}: {count}个文件")
```

#### 练习5：安装并使用第三方库
1. 使用pip安装`requests`库
2. 编写程序检查网站是否可访问：

```python
import requests

url = input("请输入网址（如 https://www.python.org）：")

try:
    response = requests.get(url, timeout=5)
    print(f"✅ 网站可访问！状态码：{response.status_code}")
except Exception as e:
    print(f"❌ 网站无法访问：{e}")
```

### 挑战练习（高级）

#### 练习6：增强版批量重命名工具
在本章的批量重命名工具基础上，添加以下功能：
1. 支持只重命名特定扩展名的文件（如只重命名.jpg文件）
2. 在文件名中加入当前日期
3. 添加撤销功能（保存重命名记录，可以恢复）

**提示**：使用`datetime`模块获取当前日期：
```python
from datetime import datetime
today = datetime.now().strftime("%Y%m%d")
```

---

## 1.9 学习资源推荐

### 官方资源
- **Python官方网站**：[https://www.python.org/](https://www.python.org/)
- **Python官方文档（中文）**：[https://docs.python.org/zh-cn/3/](https://docs.python.org/zh-cn/3/)
- **Python包索引（PyPI）**：[https://pypi.org/](https://pypi.org/)

### 在线学习平台
- **Real Python**：[https://realpython.com/](https://realpython.com/) （英文，质量极高）
- **廖雪峰Python教程**：[https://www.liaoxuefeng.com/wiki/1016959663602400](https://www.liaoxuefeng.com/wiki/1016959663602400) （中文，适合入门）
- **Python Tutor**：[https://pythontutor.com/](https://pythontutor.com/) （代码可视化执行）

### 编程练习网站
- **LeetCode**：[https://leetcode.cn/](https://leetcode.cn/) （算法题）
- **HackerRank**：[https://www.hackerrank.com/domains/python](https://www.hackerrank.com/domains/python)
- **Codewars**：[https://www.codewars.com/](https://www.codewars.com/) （游戏化学习）

### 社区
- **Stack Overflow**：编程问答社区
- **GitHub**：开源项目宝库
- **Python中文社区**：[https://www.pythontab.com/](https://www.pythontab.com/)

---

## 1.10 常见问题FAQ

### Q1：Python 2和Python 3有什么区别？
**A**：Python 3是现代版本，已经不建议使用Python 2（2020年停止维护）。主要区别：
- `print`在Python 2是语句，Python 3是函数
- Python 3默认使用Unicode，对中文更友好
- Python 3有更多新特性（f-string、类型注解等）

### Q2：学Python需要数学基础吗？
**A**：基础编程不需要高深数学。加减乘除够用了！只有在数据科学、机器学习领域才需要线性代数、概率统计等数学知识。

### Q3：Python运行很慢怎么办？
**A**：Python的执行速度确实比C/C++慢，但：
- 对于大多数应用，这点速度差异不重要
- 开发效率的提升远超执行速度的损失
- 性能瓶颈可以用C扩展、Cython、NumPy等方式优化

### Q4：应该用PyCharm还是VS Code？
**A**：
- **新手推荐VS Code**：轻量、启动快、免费
- **专业开发推荐PyCharm**：功能强大、智能提示更好
- 两者都学习一下，根据项目选择

### Q5：Mac/Linux上python和python3有什么区别？
**A**：
- `python`通常指向Python 2（系统预装）
- `python3`指向Python 3
- 建议始终使用`python3`命令，确保使用正确的版本

### Q6：代码报错"ModuleNotFoundError: No module named 'xxx'"怎么办？
**A**：这表示缺少某个库，使用pip安装：
```bash
pip install xxx  # 将xxx替换为实际的模块名
```

### Q7：如何查看Python安装路径？
**A**：在Python REPL中执行：
```python
>>> import sys
>>> print(sys.executable)
```

---

**🎊 恭喜你完成第1章！你已经迈出了Python编程的第一步。**

记住：编程是一门手艺，需要大量练习。不要只是阅读代码，一定要亲手敲一遍、运行一遍、修改一遍。在遇到错误时不要气馁，每个程序员都是从无数错误中成长起来的。

准备好了吗？让我们在第2章中继续深入Python的世界！ 🚀

---

**本章要点回顾**：
✅ Python的应用领域和优势
✅ 完整的环境搭建流程
✅ 开发工具链配置（VS Code/PyCharm、pip、虚拟环境）
✅ 5种Hello World优雅写法
✅ 第一个实用脚本：批量重命名工具
✅ Python编程思维与代码规范
✅ 丰富的练习题和学习资源

**下一章预告**：第2章将深入讲解Python基础语法，包括变量的本质、数据类型、运算符等核心概念。我们会通过大量代码示例和常见陷阱警示，帮你打下坚实的基础！
