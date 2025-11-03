# C++现代特性教程 - 从入门到实战

## 目录
1. [C++11/14/17/20新特性概览](#第1章cpp11141720新特性概览)
2. [智能指针（unique_ptr, shared_ptr）](#第2章智能指针unique_ptr-shared_ptr)
3. [Lambda表达式（闭包和函数对象）](#第3章lambda表达式闭包和函数对象)
4. [Move语义和右值引用（性能优化）](#第4章move语义和右值引用性能优化)
5. [函数式编程技巧（现代编程范式）](#第5章函数式编程技巧现代编程范式)
6. [并发编程基础（std::thread）](#第6章并发编程基础stdthread)
7. [实战现代C++项目重构](#第7章实战现代cpp项目重构)
8. [代码示例和练习](#第8章代码示例和练习)

---

## 第1章：C++11/14/17/20新特性概览

### 1.1 引言：为什么要学习现代C++

现代C++（C++11及以后）不仅仅是语法的改进，更是一种新的编程哲学。它强调：
- **安全性**：通过RAII、智能指针等机制避免内存泄漏
- **效率**：利用移动语义、constexpr等提升程序性能
- **可读性**：使用auto、lambda表达式等简化代码
- **并发性**：提供现代的并发编程工具

### 1.2 主要特性对比

| 特性 | C++11 | C++14 | C++17 | C++20 |
|------|--------|--------|--------|--------|
| 智能指针 | ✓ | - | - | - |
| Lambda | ✓ | 泛型lambda | - | - |
| Move语义 | ✓ | - | - | - |
| auto | ✓ | 改进 | CTAD | - |
| 结构化绑定 | - | - | ✓ | - |
| 概念 | - | - | - | ✓ |
| 模块 | - | - | - | ✓ |

### 1.3 兼容性考虑

**新代码策略：**
```cpp
// 现代C++推荐写法
#include <memory>
#include <vector>
#include <algorithm>

// 使用智能指针和现代容器
std::vector<std::unique_ptr<Data>> data_list;
std::sort(data_list.begin(), data_list.end(), [](const auto& a, const auto& b) {
    return a->value < b->value;
});
```

**渐进式迁移策略：**
1. 先替换危险的代码（裸指针、malloc/free）
2. 逐步引入lambda和现代容器
3. 最后重构核心算法使用现代特性

---

## 第2章：智能指针（unique_ptr, shared_ptr）

### 2.1 智能指针基础理论

智能指针解决了C++最古老的问题：**内存管理**。通过RAII（Resource Acquisition Is Initialization）模式，智能指针自动管理对象的生命周期。

#### 内存泄漏的根源
```cpp
// 问题代码：容易忘记释放
void problem_function() {
    int* ptr = new int[1000];
    some_function_that_might_throw(); // 如果这里抛出异常，内存泄漏！
    delete[] ptr; // 可能永远不会执行
}

// 解决方案：使用unique_ptr
void modern_solution() {
    std::unique_ptr<int[]> ptr(new int[1000]); // 自动管理
    some_function_that_might_throw(); // 异常安全
    // 无需手动delete，析构时自动释放
}
```

### 2.2 unique_ptr详解

`unique_ptr`表示独占所有权，适用于以下场景：
- 对象的生命周期明确
- 不需要共享所有权
- 需要自动内存管理

#### 基本用法
```cpp
#include <memory>

// 创建unique_ptr的几种方式
std::unique_ptr<int> p1 = std::make_unique<int>(42);
std::unique_ptr<std::string> p2 = std::make_unique<std::string>("Hello");

// 自定义删除器
auto deleter = [](int* ptr) {
    std::cout << "Deleting " << *ptr << std::endl;
    delete ptr;
};
std::unique_ptr<int, decltype(deleter)> p3(new int(100), deleter);

// 数组unique_ptr
std::unique_ptr<int[]> arr = std::make_unique<int[]>(10);

// 所有权转移（move）
std::unique_ptr<int> p4 = std::move(p1);
```

#### 性能对比：unique_ptr vs 裸指针
```cpp
#include <chrono>
#include <iostream>

class Timer {
public:
    Timer() { start = std::chrono::high_resolution_clock::now(); }
    ~Timer() { 
        auto end = std::chrono::high_resolution_clock::now();
        auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
        std::cout << "Time: " << duration.count() << " μs\n";
    }
private:
    std::chrono::time_point<std::chrono::high_resolution_clock> start;
};

void benchmark_unique_ptr() {
    Timer timer;
    for (int i = 0; i < 1000000; ++i) {
        auto ptr = std::make_unique<int>(i);
        // 正常使用ptr
    }
}

void benchmark_raw_ptr() {
    Timer timer;
    for (int i = 0; i < 1000000; ++i) {
        int* ptr = new int(i);
        delete ptr; // 需要手动管理
    }
}

// 结果显示：unique_ptr开销几乎为0，几乎无性能损失
```

### 2.3 shared_ptr详解

`shared_ptr`实现共享所有权，使用引用计数管理生命周期。

#### 基本用法
```cpp
#include <memory>

class Node {
public:
    std::vector<std::shared_ptr<Node>> children;
    std::weak_ptr<Node> parent; // weak_ptr打破循环引用
    
    ~Node() { 
        std::cout << "Node destroyed\n"; 
    }
};

void shared_ptr_basics() {
    // 创建shared_ptr
    auto node1 = std::make_shared<Node>();
    auto node2 = std::make_shared<Node>();
    
    // 共享所有权
    node1->children.push_back(node2);
    node2->parent = node1; // 使用weak_ptr避免循环引用
    
    // 引用计数
    std::cout << "Ref count: " << node1.use_count() << std::endl; // 2
}

// 自定义删除器
void custom_deleter_demo() {
    auto deleter = [](File* f) {
        std::cout << "Closing file\n";
        close_file(f);
        delete f;
    };
    
    std::shared_ptr<File> file(new File("data.txt"), deleter);
    // 使用file
} // 自动调用deleter
```

#### 性能优化策略

**1. 使用make_shared优化内存分配**
```cpp
// 方式1：推荐，性能更好
auto ptr = std::make_shared<MyClass>();

// 方式2：两次内存分配，性能较差
std::shared_ptr<MyClass> ptr(new MyClass());
```

**2. 避免shared_ptr的循环引用**
```cpp
class Parent;
class Child {
public:
    std::weak_ptr<Parent> parent; // 使用weak_ptr
    std::shared_ptr<Parent> shared_parent; // 错误：会造成循环引用
};

class Parent {
public:
    std::vector<std::weak_ptr<Child>> children; // 使用weak_ptr
};
```

### 2.4 weak_ptr应用场景

`weak_ptr`用于打破shared_ptr的循环引用，同时提供安全的观察者模式实现。

```cpp
class Subject {
    std::vector<std::weak_ptr<Observer>> observers;
public:
    void notify() {
        auto it = observers.begin();
        while (it != observers.end()) {
            if (auto observer = it->lock()) { // 安全检查对象是否存在
                observer->update();
                ++it;
            } else {
                it = observers.erase(it); // 清理过期观察者
            }
        }
    }
    
    void add_observer(std::shared_ptr<Observer> obs) {
        observers.push_back(std::weak_ptr<Observer>(obs));
    }
};
```

### 2.5 最佳实践

#### 1. 选择合适的智能指针
```cpp
// 原则1：默认使用unique_ptr
std::unique_ptr<MyClass> ptr = std::make_unique<MyClass>();

// 原则2：只有真正需要共享时才使用shared_ptr
std::shared_ptr<MyClass> shared = std::make_shared<MyClass>();

// 原则3：观察者模式使用weak_ptr
std::weak_ptr<Observer> observer = shared_observer;
```

#### 2. 函数参数传递策略
```cpp
void process(std::shared_ptr<MyClass> ptr) { // 所有权转移
    // 函数内使用ptr
}

void observe(const std::shared_ptr<MyClass>& ptr) { // 只读访问
    // 观察ptr，不修改引用计数
}

void observe_weak(const std::weak_ptr<MyClass>& ptr) { // 可能过期的观察
    if (auto locked = ptr.lock()) {
        // 使用locked
    }
}
```

---

## 第3章：Lambda表达式（闭包和函数对象）

### 3.1 Lambda表达式基础

Lambda表达式是现代C++最重要的特性之一，它允许在需要函数对象的地方直接定义匿名函数。

#### 基本语法
```cpp
[capture-list](parameter-list) -> return_type {
    // 函数体
}

// 最简形式
[]() { std::cout << "Hello Lambda!\n"; }();

auto lambda = []() { return 42; };
int result = lambda();
```

#### 捕获列表详解
```cpp
int x = 10, y = 20;

// 按值捕获
auto lambda_by_value = [x]() { std::cout << x << "\n"; };

// 按引用捕获
auto lambda_by_ref = [&x, y]() { std::cout << ++x << " " << y << "\n"; };

// 混合捕获
auto lambda_mixed = [=, &x]() { std::cout << x << " " << y << "\n"; };

// 移动捕获（C++14）
int z = 30;
auto lambda_move = [z = std::move(z)]() { std::cout << z << "\n"; };
```

### 3.2 Lambda表达式的实际应用

#### 1. STL算法增强
```cpp
#include <algorithm>
#include <vector>
#include <string>

void stl_algorithms_demo() {
    std::vector<std::string> names = {"Alice", "Bob", "Charlie", "David"};
    
    // 传统方法：手写循环
    for (auto& name : names) {
        std::transform(name.begin(), name.end(), name.begin(), ::toupper);
    }
    
    // 现代方法：使用lambda
    std::transform(names.begin(), names.end(), names.begin(), 
                   [](std::string& s) {
                       std::transform(s.begin(), s.end(), s.begin(), ::toupper);
                       return s;
                   });
    
    // 更简洁的方式
    std::for_each(names.begin(), names.end(), 
                  [](auto& s) { std::transform(s.begin(), s.end(), s.begin(), ::toupper); });
    
    // 复杂条件筛选
    names.erase(std::remove_if(names.begin(), names.end(), 
                              [](const std::string& s) { return s.length() > 5; }),
               names.end());
}
```

#### 2. 延迟计算和缓存
```cpp
class LazyEvaluator {
    std::function<int()> compute_func;
    mutable std::optional<int> cached_value;
    mutable bool computed = false;
    
public:
    LazyEvaluator(std::function<int()> func) : compute_func(func) {}
    
    int get() const {
        if (!computed) {
            cached_value = compute_func();
            computed = true;
        }
        return *cached_value;
    }
};

// 使用示例
auto expensive_computation = []() {
    std::this_thread::sleep_for(std::chrono::seconds(2));
    return 42;
};

LazyEvaluator lazy(expensive_computation);
// 这里不计算
// ...
// 第一次访问时才计算
int result = lazy.get(); // 等待2秒后返回42
// 第二次访问直接返回缓存值
int result2 = lazy.get(); // 立即返回42
```

### 3.3 泛型Lambda（C++14）

泛型Lambda允许使用auto参数类型，使lambda更加灵活。

```cpp
// C++11版本：需要指定具体类型
auto add_int = [](int a, int b) { return a + b; };

// C++14版本：泛型lambda
auto add_generic = [](auto a, auto b) { return a + b; };

// 使用
int sum1 = add_generic(5, 3);          // int + int
double sum2 = add_generic(5.5, 3.2);   // double + double
std::string sum3 = add_generic(std::string("Hello "), std::string("World")); // string + string

// 复杂的泛型lambda
auto print_and_return = [](auto value) {
    std::cout << "Value: " << value << "\n";
    return value;
};
```

### 3.4 Lambda的性能优化案例

#### 1. 内联优化
```cpp
#include <chrono>

// 频繁调用的小lambda会被内联
auto fast_compare = [](int a, int b) { return a < b; };

// 避免栈分配：捕获策略很重要
void performance_comparison() {
    const int SIZE = 1000000;
    std::vector<int> data(SIZE);
    std::iota(data.begin(), data.end(), 0);
    
    // 测试1：按值捕获（大对象）
    auto start = std::chrono::high_resolution_clock::now();
    int large_object = 1000000;
    auto lambda_by_value = [large_object](int x) { return x + large_object; };
    std::transform(data.begin(), data.end(), data.begin(), lambda_by_value);
    auto end = std::chrono::high_resolution_clock::now();
    std::cout << "By value: " << std::chrono::duration_cast<std::chrono::microseconds>(end - start).count() << " μs\n";
    
    // 测试2：按引用捕获
    start = std::chrono::high_resolution_clock::now();
    auto lambda_by_ref = [&large_object](int x) { return x + large_object; };
    std::transform(data.begin(), data.end(), data.begin(), lambda_by_ref);
    end = std::chrono::high_resolution_clock::now();
    std::cout << "By reference: " << std::chrono::duration_cast<std::chrono::microseconds>(end - start).count() << " μs\n";
}
```

#### 2. 避免不必要的捕获
```cpp
// 糟糕的写法：捕获不需要的变量
int unused_var = 0;
auto bad_lambda = [unused_var](int x) { return x > 0; };

// 好的写法：不捕获或只捕获必需的
auto good_lambda = [](int x) { return x > 0; };
auto good_lambda_ref = [&x](int val) { return val > x; }; // 只捕获x
```

### 3.5 Lambda与函数对象的对比

#### 传统函数对象
```cpp
class Comparator {
    int threshold_;
public:
    Comparator(int threshold) : threshold_(threshold) {}
    
    bool operator()(int value) const {
        return value > threshold_;
    }
};

// 使用
std::vector<int> data = {1, 5, 3, 8, 2, 9};
auto it = std::find_if(data.begin(), data.end(), Comparator(5));
```

#### Lambda版本
```cpp
auto it = std::find_if(data.begin(), data.end(), [](int value) {
    return value > 5;
});
```

#### 性能对比
```cpp
#include <benchmark/benchmark.h>

// 现代编译器优化后，lambda和函数对象性能相近
// Lambda优势：
// 1. 代码更简洁
// 2. 闭包语义清晰
// 3. 减少代码维护成本

// 函数对象优势：
// 1. 可以有状态和方法
// 2. 性能可预测
// 3. 便于调试
```

---

## 第4章：Move语义和右值引用（性能优化）

### 4.1 Move语义基础理论

Move语义是现代C++最重要的性能优化特性之一，它允许高效地转移资源所有权而不是复制资源。

#### 左值 vs 右值
```cpp
int a = 10;          // a是左值，10是右值
int& ref_a = a;      // 左值引用
int&& rref_a = 10;   // 右值引用

// 关键概念：
// 左值：有持久地址的对象
// 右值：临时对象或即将被销毁的对象
```

#### std::move和std::forward
```cpp
#include <utility>

class String {
    char* data_;
    size_t size_;
public:
    // 移动构造函数
    String(String&& other) noexcept 
        : data_(other.data_), size_(other.size_) {
        other.data_ = nullptr;
        other.size_ = 0;
    }
    
    // 传统拷贝构造函数
    String(const String& other) 
        : size_(other.size_) {
        data_ = new char[size_ + 1];
        std::copy(other.data_, other.data_ + size_, data_);
    }
};

// 使用示例
String s1("Hello World");           // 构造新对象
String s2 = std::move(s1);          // 移动构造，s1变为空

// std::forward用于完美转发
template<typename T>
void wrapper(T&& arg) {
    some_function(std::forward<T>(arg));
}
```

### 4.2 移动构造函数和移动赋值运算符

#### 完整实现
```cpp
class Resource {
    int* data_;
    size_t size_;
    
public:
    // 默认构造函数
    Resource() : data_(nullptr), size_(0) {}
    
    // 参数构造函数
    Resource(size_t size) : size_(size) {
        data_ = new int[size];
        std::cout << "Allocated " << size << " integers\n";
    }
    
    // 拷贝构造函数
    Resource(const Resource& other) : size_(other.size_) {
        data_ = new int[size_];
        std::copy(other.data_, other.data_ + size_, data_);
        std::cout << "Copied resource\n";
    }
    
    // 移动构造函数
    Resource(Resource&& other) noexcept 
        : data_(other.data_), size_(other.size_) {
        other.data_ = nullptr;
        other.size_ = 0;
        std::cout << "Moved resource\n";
    }
    
    // 拷贝赋值运算符
    Resource& operator=(const Resource& other) {
        if (this != &other) {
            delete[] data_;
            size_ = other.size_;
            data_ = new int[size_];
            std::copy(other.data_, other.data_ + size_, data_);
        }
        return *this;
    }
    
    // 移动赋值运算符
    Resource& operator=(Resource&& other) noexcept {
        if (this != &other) {
            delete[] data_;
            data_ = other.data_;
            size_ = other.size_;
            other.data_ = nullptr;
            other.size_ = 0;
        }
        return *this;
    }
    
    ~Resource() {
        delete[] data_;
        if (data_) std::cout << "Deallocated resource\n";
    }
    
    // 访问函数
    size_t size() const { return size_; }
    int* data() { return data_; }
};
```

### 4.3 性能优化实战案例

#### 1. 容器性能优化
```cpp
#include <vector>
#include <chrono>

class PerformanceTest {
    static void benchmark_vector_operations() {
        const int ITERATIONS = 10000;
        const int VECTOR_SIZE = 1000;
        
        // 测试push_back的性能
        auto start = std::chrono::high_resolution_clock::now();
        std::vector<Resource> vec1;
        for (int i = 0; i < ITERATIONS; ++i) {
            vec1.push_back(Resource(VECTOR_SIZE)); // 会触发移动构造
        }
        auto end = std::chrono::high_resolution_clock::now();
        std::cout << "Vector push_back time: " 
                  << std::chrono::duration_cast<std::chrono::milliseconds>(end - start).count() 
                  << " ms\n";
        
        // 测试emplace_back的性能（推荐方式）
        start = std::chrono::high_resolution_clock::now();
        std::vector<Resource> vec2;
        for (int i = 0; i < ITERATIONS; ++i) {
            vec2.emplace_back(VECTOR_SIZE); // 直接构造，避免拷贝/移动
        }
        end = std::chrono::high_resolution_clock::now();
        std::cout << "Vector emplace_back time: " 
                  << std::chrono::duration_cast<std::chrono::milliseconds>(end - start).count() 
                  << " ms\n";
    }
    
public:
    static void run_all_tests() {
        benchmark_vector_operations();
    }
};

// 运行测试
PerformanceTest::run_all_tests();
```

#### 2. 工厂函数优化
```cpp
// 传统方式：返回拷贝
class Product {
    std::vector<int> data_;
public:
    Product(std::vector<int> data) : data_(std::move(data)) {}
    
    // 传统工厂函数
    static Product create_copy(std::vector<int> data) {
        return Product(std::move(data)); // 需要移动
    }
    
    // 现代工厂函数：使用完美转发
    template<typename... Args>
    static Product create(Args&&... args) {
        return Product(std::forward<Args>(args)...); // 完美转发
    }
};

// 使用示例
std::vector<int> data = {1, 2, 3, 4, 5};

// 方式1：需要额外的拷贝/移动
Product p1 = Product::create_copy(data);

// 方式2：最优化，直接构造
Product p2 = Product::create(std::vector<int>{1, 2, 3, 4, 5});
```

### 4.4 常见陷阱和最佳实践

#### 1. 不要对const对象使用移动
```cpp
// 错误：const对象不能移动
const std::string s1 = "Hello";
std::string s2 = std::move(s1); // s1仍然是const，移动会退化到拷贝

// 正确：
std::string s3 = "Hello";
std::string s4 = std::move(s3); // 真正的移动
```

#### 2. 移动构造函数应该标记为noexcept
```cpp
class SafeResource {
    int* data_;
    
public:
    SafeResource() : data_(new int[1000]) {}
    
    SafeResource(SafeResource&& other) noexcept : data_(other.data_) {
        other.data_ = nullptr;
    }
    
    ~SafeResource() { delete[] data_; }
};

// 为什么要noexcept？
// 1. 标准库容器在realloc时需要检查移动构造是否异常安全
// 2. 标记noexcept可以让编译器优化移动而不是拷贝
```

#### 3. 避免自move
```cpp
class SelfMove {
    std::string data_;
    
public:
    SelfMove(std::string data) : data_(std::move(data)) {}
    
    // 错误的移动赋值
    SelfMove& operator=(SelfMove&& other) {
        data_ = std::move(other.data_); // 如果other就是*this，会有问题
        return *this;
    }
    
    // 正确的移动赋值
    SelfMove& operator=(SelfMove&& other) noexcept {
        if (this != &other) {
            data_ = std::move(other.data_);
        }
        return *this;
    }
};
```

### 4.5 性能测量和优化策略

#### 完整性能测试框架
```cpp
class MovePerformanceAnalyzer {
    template<typename Func>
    static long long measure_time(Func&& func) {
        auto start = std::chrono::high_resolution_clock::now();
        func();
        auto end = std::chrono::high_resolution_clock::now();
        return std::chrono::duration_cast<std::chrono::nanoseconds>(end - start).count();
    }
    
public:
    static void compare_copy_vs_move() {
        const int iterations = 100000;
        
        // 测试拷贝
        long long copy_time = measure_time([&]() {
            std::vector<std::string> source;
            for (int i = 0; i < 1000; ++i) {
                source.push_back("A very long string that should benefit from move semantics");
            }
            
            std::vector<std::string> destination;
            for (auto& s : source) {
                destination.push_back(s); // 拷贝
            }
        });
        
        // 测试移动
        long long move_time = measure_time([&]() {
            std::vector<std::string> source;
            for (int i = 0; i < 1000; ++i) {
                source.push_back("A very long string that should benefit from move semantics");
            }
            
            std::vector<std::string> destination;
            for (auto& s : source) {
                destination.push_back(std::move(s)); // 移动
            }
        });
        
        std::cout << "Copy time: " << copy_time / 1000 << " μs\n";
        std::cout << "Move time: " << move_time / 1000 << " μs\n";
        std::cout << "Speedup: " << static_cast<double>(copy_time) / move_time << "x\n";
    }
};

// 实际测试结果通常显示移动操作有2-3x的性能提升
```

---

## 第5章：函数式编程技巧（现代编程范式）

### 5.1 函数式编程在C++中的应用

现代C++支持函数式编程范式，通过组合高阶函数、不可变数据和惰性求值来编写更清晰、更可维护的代码。

#### 函数式编程核心概念
```cpp
#include <functional>
#include <algorithm>
#include <vector>
#include <iostream>

// 1. 高阶函数：将函数作为参数或返回值
using TransformFunc = std::function<int(int)>;
using FilterFunc = std::function<bool(int)>;

std::vector<int> transform_vector(const std::vector<int>& input, TransformFunc transform) {
    std::vector<int> result;
    result.reserve(input.size());
    std::transform(input.begin(), input.end(), std::back_inserter(result), transform);
    return result;
}

std::vector<int> filter_vector(const std::vector<int>& input, FilterFunc filter) {
    std::vector<int> result;
    std::copy_if(input.begin(), input.end(), std::back_inserter(result), filter);
    return result;
}

// 2. 函数组合
auto compose = [](auto f, auto g) {
    return [f, g](auto x) {
        return f(g(x));
    };
};

// 3. 柯里化
auto add = [](int a) {
    return [a](int b) {
        return a + b;
    };
};
```

### 5.2 函数组合和管道模式

#### 管道操作符实现
```cpp
#include <type_traits>

template<typename T>
class Pipeline {
    T value_;
    
public:
    explicit Pipeline(T value) : value_(std::move(value)) {}
    
    template<typename F>
    auto operator>>(F&& func) const {
        using ResultType = decltype(std::forward<F>(func)(value_));
        if constexpr (std::is_same_v<ResultType, void>) {
            std::forward<F>(func)(value_);
            return Pipeline(value_);
        } else {
            return Pipeline(std::forward<F>(func)(value_));
        }
    }
    
    auto get() const { return value_; }
};

auto pipeline = [](auto value) {
    return Pipeline<decltype(value)>(std::move(value));
};

// 使用示例
auto result = pipeline(std::vector<int>{1, 2, 3, 4, 5})
    >> [](auto& vec) { 
        std::sort(vec.begin(), vec.end()); 
        return vec; 
    }
    >> [](auto& vec) { 
        std::vector<int> filtered;
        std::copy_if(vec.begin(), vec.end(), std::back_inserter(filtered), 
                    [](int x) { return x > 3; });
        return filtered;
    }
    >> [](auto& vec) {
        int sum = 0;
        for (auto x : vec) sum += x;
        return sum;
    };

std::cout << "Result: " << result.get() << std::endl; // 输出: 7
```

### 5.3 函数式数据处理

#### 惰性求值的范围适配器
```cpp
#include <range/v3/all.hpp> // 需要ranges库

void functional_data_processing() {
    using namespace ranges;
    
    auto data = views::iota(1, 21) |  // 生成1到20
                views::filter([](int x) { return x % 2 == 0; }) | // 过滤偶数
                views::transform([](int x) { return x * x; }) |   // 平方
                views::take(5); // 取前5个
    
    std::vector<int> result;
    ranges::copy(data, std::back_inserter(result));
    
    // result: {4, 16, 36, 64, 100}
    for (auto x : result) {
        std::cout << x << " ";
    }
}
```

#### 手写惰性求值系统
```cpp
template<typename T>
class LazyValue {
    std::function<T()> evaluator_;
    mutable std::optional<T> cached_value_;
    mutable bool evaluated_ = false;
    
public:
    explicit LazyValue(std::function<T()> evaluator) 
        : evaluator_(std::move(evaluator)) {}
    
    const T& get() const {
        if (!evaluated_) {
            cached_value_ = evaluator_();
            evaluated_ = true;
        }
        return *cached_value_;
    }
    
    // 转换操作
    template<typename F>
    auto map(F&& func) const {
        using ResultType = decltype(std::forward<F>(func)(get()));
        return LazyValue<ResultType>(
            [func = std::forward<F>(func), this]() {
                return func(this->get());
            }
        );
    }
    
    // 绑定操作
    template<typename F>
    auto flat_map(F&& func) const {
        using ResultType = decltype(std::forward<F>(func)(get()));
        return LazyValue<ResultType>(
            [func = std::forward<F>(func), this]() {
                auto inner = func(this->get());
                return inner.get();
            }
        );
    }
};

// 使用示例
LazyValue<int> expensive_computation([]() {
    std::this_thread::sleep_for(std::chrono::seconds(1));
    return 42;
});

auto doubled = expensive_computation.map([](int x) { return x * 2; });
auto final_result = doubled.map([](int x) { return x + 10; });

// 只有在这里才真正计算
std::cout << final_result.get() << std::endl; // 输出: 94
```

### 5.4 不可变数据结构

#### 不可变向量实现
```cpp
template<typename T>
class ImmutableVector {
    std::shared_ptr<std::vector<T>> data_;
    
public:
    ImmutableVector() : data_(std::make_shared<std::vector<T>>()) {}
    
    explicit ImmutableVector(std::vector<T> data) 
        : data_(std::make_shared<std::vector<T>>(std::move(data))) {}
    
    // 添加元素（返回新的向量）
    ImmutableVector<T> push_back(T value) const {
        auto new_data = std::make_shared<std::vector<T>>(*data_);
        new_data->push_back(std::move(value));
        return ImmutableVector<T>(std::move(*new_data));
    }
    
    // 更新元素（返回新的向量）
    ImmutableVector<T> update(size_t index, T value) const {
        if (index >= size()) {
            throw std::out_of_range("Index out of range");
        }
        
        auto new_data = std::make_shared<std::vector<T>>(*data_);
        (*new_data)[index] = std::move(value);
        return ImmutableVector<T>(std::move(*new_data));
    }
    
    // 访问元素
    const T& operator[](size_t index) const {
        if (index >= size()) {
            throw std::out_of_range("Index out of range");
        }
        return (*data_)[index];
    }
    
    size_t size() const { return data_->size(); }
    bool empty() const { return data_->empty(); }
    
    // 共享检查
    bool is_shared() const { return data_.use_count() > 1; }
};

// 使用示例
void immutable_data_demo() {
    auto vec1 = ImmutableVector<int>(std::vector<int>{1, 2, 3});
    auto vec2 = vec1.push_back(4);  // vec1保持不变，vec2是新的向量
    auto vec3 = vec2.update(1, 10); // vec2保持不变，vec3是新的向量
    
    // 多个版本共存
    std::cout << "vec1 size: " << vec1.size() << std::endl; // 3
    std::cout << "vec2 size: " << vec2.size() << std::endl; // 4
    std::cout << "vec3[1]: " << vec3[1] << std::endl;       // 10
}
```

### 5.5 函数式编程在并发中的应用

#### 反应式编程模式
```cpp
#include <queue>
#include <condition_variable>
#include <atomic>

template<typename T>
class EventStream {
    std::queue<T> queue_;
    std::mutex mutex_;
    std::condition_variable condition_;
    std::atomic<bool> closed_{false};
    
public:
    void publish(T value) {
        std::lock_guard<std::mutex> lock(mutex_);
        if (!closed_) {
            queue_.push(std::move(value));
            condition_.notify_one();
        }
    }
    
    template<typename F>
    auto map(F&& func) {
        using ResultType = decltype(std::forward<F>(func)(T{}));
        
        auto new_stream = std::make_shared<EventStream<ResultType>>();
        
        std::thread worker([this, func = std::forward<F>(func), new_stream]() {
            while (true) {
                T value;
                {
                    std::unique_lock<std::mutex> lock(mutex_);
                    condition_.wait(lock, [this]() { 
                        return !queue_.empty() || closed_; 
                    });
                    
                    if (closed_ && queue_.empty()) break;
                    
                    value = std::move(queue_.front());
                    queue_.pop();
                }
                
                try {
                    auto result = func(value);
                    new_stream->publish(std::move(result));
                } catch (...) {
                    // 处理错误
                }
            }
        });
        
        worker.detach();
        return new_stream;
    }
    
    template<typename F>
    void subscribe(F&& func) {
        std::thread worker([this, func = std::forward<F>(func)]() {
            while (true) {
                T value;
                {
                    std::unique_lock<std::mutex> lock(mutex_);
                    condition_.wait(lock, [this]() { 
                        return !queue_.empty() || closed_; 
                    });
                    
                    if (closed_ && queue_.empty()) break;
                    
                    value = std::move(queue_.front());
                    queue_.pop();
                }
                
                try {
                    func(value);
                } catch (...) {
                    // 处理错误
                }
            }
        });
        
        worker.detach();
    }
    
    void close() {
        std::lock_guard<std::mutex> lock(mutex_);
        closed_ = true;
        condition_.notify_all();
    }
};

// 使用示例
void reactive_programming_demo() {
    auto input_stream = std::make_shared<EventStream<int>>();
    auto doubled_stream = input_stream->map([](int x) { return x * 2; });
    auto filtered_stream = doubled_stream->map([](int x) { 
        return x > 10 ? std::optional<int>(x) : std::nullopt; 
    });
    
    // 订阅最终结果
    filtered_stream->subscribe([](const std::optional<int>& value) {
        if (value.has_value()) {
            std::cout << "Valid result: " << value.value() << std::endl;
        }
    });
    
    // 发布数据
    for (int i = 0; i < 10; ++i) {
        input_stream->publish(i);
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    
    input_stream->close();
}
```

### 5.6 函数式编程的性能优化

#### 内存池优化
```cpp
class FunctionalPool {
    std::unique_ptr<char[]> pool_;
    size_t pool_size_;
    std::atomic<size_t> offset_{0};
    
public:
    FunctionalPool(size_t size) : pool_size_(size) {
        pool_ = std::make_unique<char[]>(size);
    }
    
    // 分配临时对象
    template<typename T, typename... Args>
    T* allocate_temp(Args&&... args) {
        size_t required = sizeof(T) + alignof(T);
        if (offset_ + required > pool_size_) {
            throw std::bad_alloc();
        }
        
        T* ptr = reinterpret_cast<T*>(pool_.get() + offset_);
        offset_ += required;
        
        new (ptr) T(std::forward<Args>(args)...);
        return ptr;
    }
    
    // 清理所有临时对象
    void reset() {
        offset_ = 0;
    }
};

// 函数式操作的性能优化版本
template<typename T>
class FunctionalVector {
    std::vector<T> data_;
    std::unique_ptr<FunctionalPool> pool_;
    
public:
    explicit FunctionalVector(size_t pool_size = 1024 * 1024) 
        : pool_(std::make_unique<FunctionalPool>(pool_size)) {}
    
    // 函数式map操作（内存池优化）
    template<typename F>
    auto functional_map(F&& func) {
        using ResultType = decltype(std::forward<F>(func)(T{}));
        FunctionalVector<ResultType> result(pool_->pool_size_);
        
        for (const auto& item : data_) {
            auto* temp = result.pool_->allocate_temp(std::forward<F>(func)(item));
            // temp会在result析构时自动清理
        }
        
        return result;
    }
};
```

---

## 第6章：并发编程基础（std::thread）

### 6.1 现代C++并发基础

现代C++在C++11标准中引入了完整的并发支持，包括线程、互斥锁、条件变量、原子操作等。

#### 基础线程创建
```cpp
#include <thread>
#include <future>
#include <mutex>
#include <condition_variable>
#include <atomic>
#include <vector>

// 1. 基本线程创建
void basic_thread_demo() {
    // 方式1：函数指针
    std::thread t1([]() {
        std::cout << "Thread 1 executing\n";
        std::this_thread::sleep_for(std::chrono::seconds(1));
        std::cout << "Thread 1 completed\n";
    });
    
    // 方式2：Lambda表达式
    std::thread t2([](int data) {
        std::cout << "Thread 2 processing data: " << data << "\n";
    }, 42);
    
    // 方式3：成员函数
    class Worker {
    public:
        void process(int id) {
            std::cout << "Worker thread " << id << " processing\n";
        }
    };
    
    Worker worker;
    std::thread t3(&Worker::process, &worker, 123);
    
    // 等待线程完成
    t1.join();
    t2.join();
    t3.join();
    
    std::cout << "All threads completed\n";
}

// 2. 线程池实现
class ThreadPool {
    std::vector<std::thread> workers_;
    std::queue<std::function<void()>> tasks_;
    std::mutex queue_mutex_;
    std::condition_variable condition_;
    bool stop_;
    
public:
    ThreadPool(size_t thread_count) : stop_(false) {
        for (size_t i = 0; i < thread_count; ++i) {
            workers_.emplace_back([this]() {
                worker_thread();
            });
        }
    }
    
    ~ThreadPool() {
        {
            std::unique_lock<std::mutex> lock(queue_mutex_);
            stop_ = true;
        }
        
        condition_.notify_all();
        
        for (std::thread& worker : workers_) {
            if (worker.joinable()) {
                worker.join();
            }
        }
    }
    
    template<class F, class... Args>
    auto enqueue(F&& f, Args&&... args) 
        -> std::future<typename std::result_of<F(Args...)>::type> {
        
        using return_type = typename std::result_of<F(Args...)>::type;
        
        auto task = std::make_shared<std::packaged_task<return_type()>>(
            std::bind(std::forward<F>(f), std::forward<Args>(args)...)
        );
        
        std::future<return_type> result = task->get_future();
        
        {
            std::unique_lock<std::mutex> lock(queue_mutex_);
            if (stop_) {
                throw std::runtime_error("enqueue on stopped ThreadPool");
            }
            tasks_.emplace([task]() { (*task)(); });
        }
        
        condition_.notify_one();
        return result;
    }
    
private:
    void worker_thread() {
        while (true) {
            std::function<void()> task;
            
            {
                std::unique_lock<std::mutex> lock(queue_mutex_);
                condition_.wait(lock, [this]() { 
                    return stop_ || !tasks_.empty(); 
                });
                
                if (stop_ && tasks_.empty()) {
                    return;
                }
                
                if (!tasks_.empty()) {
                    task = std::move(tasks_.front());
                    tasks_.pop();
                }
            }
            
            if (task) {
                task();
            }
        }
    }
};
```

### 6.2 互斥锁和死锁预防

#### 不同类型的互斥锁
```cpp
#include <shared_mutex>

class SharedData {
    mutable std::mutex data_mutex_;
    std::shared_mutex shared_mutex_;
    int data_;
    std::string info_;
    
public:
    SharedData() : data_(0), info_("initial") {}
    
    // 独占锁：写入操作
    void update_data(int new_data) {
        std::lock_guard<std::mutex> lock(data_mutex_);
        data_ = new_data;
        info_ = "updated";
        std::cout << "Data updated: " << data_ << "\n";
    }
    
    // 共享锁：读取操作
    int read_data() const {
        std::shared_lock<std::shared_mutex> lock(shared_mutex_);
        return data_;
    }
    
    // 读写混合操作
    void complex_update(int new_data, const std::string& new_info) {
        std::unique_lock<std::mutex> write_lock(data_mutex_);
        std::unique_lock<std::shared_mutex> shared_lock(shared_mutex_);
        
        data_ = new_data;
        info_ = new_info;
    }
};

// 死锁预防
class DeadlockPrevention {
    std::mutex mutex1_;
    std::mutex mutex2_;
    
public:
    void unsafe_operation1() {
        // 错误：可能导致死锁
        std::lock_guard<std::mutex> lock1(mutex1_);
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        std::lock_guard<std::mutex> lock2(mutex2_); // 可能与另一个线程死锁
    }
    
    void safe_operation1() {
        // 正确：使用std::lock避免死锁
        std::lock(mutex1_, mutex2_);
        std::lock_guard<std::mutex> lock1(mutex1_, std::adopt_lock);
        std::lock_guard<std::mutex> lock2(mutex2_, std::adopt_lock);
    }
    
    void safe_operation2() {
        // 使用std::scoped_lock（C++17）
        std::scoped_lock lock(mutex1_, mutex2_);
        // 执行临界区操作
    }
};
```

### 6.3 条件变量和线程同步

#### 生产者-消费者模式
```cpp
#include <queue>
#include <deque>

template<typename T>
class ThreadSafeQueue {
    mutable std::mutex mutex_;
    std::queue<T> queue_;
    std::condition_variable condition_;
    
public:
    void push(T item) {
        {
            std::lock_guard<std::mutex> lock(mutex_);
            queue_.push(std::move(item));
        }
        condition_.notify_one();
    }
    
    bool try_pop(T& item) {
        std::lock_guard<std::mutex> lock(mutex_);
        if (queue_.empty()) {
            return false;
        }
        item = std::move(queue_.front());
        queue_.pop();
        return true;
    }
    
    bool wait_and_pop(T& item) {
        std::unique_lock<std::mutex> lock(mutex_);
        condition_.wait(lock, [this]() { return !queue_.empty(); });
        item = std::move(queue_.front());
        queue_.pop();
        return true;
    }
    
    bool empty() const {
        std::lock_guard<std::mutex> lock(mutex_);
        return queue_.empty();
    }
    
    size_t size() const {
        std::lock_guard<std::mutex> lock(mutex_);
        return queue_.size();
    }
};

// 高级同步：屏障（Barrier）
class Latch {
    std::mutex mutex_;
    std::condition_variable condition_;
    std::atomic<int> counter_;
    int expected_;
    
public:
    explicit Latch(int expected) : expected_(expected), counter_(expected) {}
    
    void count_down() {
        std::unique_lock<std::mutex> lock(mutex_);
        if (--counter_ == 0) {
            condition_.notify_all();
        }
    }
    
    void wait() {
        std::unique_lock<std::mutex> lock(mutex_);
        condition_.wait(lock, [this]() { return counter_ == 0; });
    }
    
    bool try_wait() const {
        std::lock_guard<std::mutex> lock(mutex_);
        return counter_ == 0;
    }
};
```

### 6.4 原子操作和无锁编程

#### 原子类型使用
```cpp
#include <atomic>

class LockFreeStack {
    struct Node {
        int data;
        Node* next;
        Node(int data) : data(data), next(nullptr) {}
    };
    
    std::atomic<Node*> head_;
    std::atomic<size_t> counter_{0};
    
public:
    void push(int data) {
        Node* new_node = new Node(data);
        new_node->next = head_.load(std::memory_order_relaxed);
        
        while (!head_.compare_exchange_weak(
            new_node->next, 
            new_node,
            std::memory_order_release,
            std::memory_order_relaxed)) {
            // CAS失败，重试
        }
        
        counter_.fetch_add(1, std::memory_order_relaxed);
    }
    
    bool pop(int& result) {
        Node* old_head = head_.load(std::memory_order_relaxed);
        
        while (old_head && !head_.compare_exchange_weak(
            old_head,
            old_head->next,
            std::memory_order_acquire,
            std::memory_order_relaxed)) {
            // CAS失败，重试
        }
        
        if (old_head) {
            result = old_head->data;
            counter_.fetch_sub(1, std::memory_order_relaxed);
            delete old_head;
            return true;
        }
        
        return false;
    }
    
    size_t size() const {
        return counter_.load(std::memory_order_relaxed);
    }
};

// 原子指针包装器
template<typename T>
class AtomicSmartPointer {
    std::atomic<T*> ptr_;
    
public:
    AtomicSmartPointer(T* ptr = nullptr) : ptr_(ptr) {}
    
    ~AtomicSmartPointer() {
        T* expected = ptr_.load();
        while (expected && !ptr_.compare_exchange_strong(expected, nullptr)) {
            // 清理旧的指针
        }
    }
    
    // 禁止拷贝
    AtomicSmartPointer(const AtomicSmartPointer&) = delete;
    AtomicSmartPointer& operator=(const AtomicSmartPointer&) = delete;
    
    // 移动操作
    AtomicSmartPointer(AtomicSmartPointer&& other) 
        : ptr_(other.ptr_.exchange(nullptr)) {}
    
    AtomicSmartPointer& operator=(AtomicSmartPointer&& other) {
        T* old_ptr = ptr_.exchange(other.ptr_.exchange(nullptr));
        delete old_ptr;
        return *this;
    }
    
    T* load() const { return ptr_.load(); }
    void store(T* new_ptr) {
        T* old_ptr = ptr_.exchange(new_ptr);
        delete old_ptr;
    }
};
```

### 6.5 并发性能优化策略

#### 线程局部存储
```cpp
class ThreadLocalCache {
    thread_local static std::unordered_map<int, int> cache_;
    static std::mutex global_mutex_;
    static std::unordered_map<int, int> global_cache_;
    
public:
    static int get_cached_value(int key) {
        // 快速路径：检查线程本地缓存
        auto it = cache_.find(key);
        if (it != cache_.end()) {
            return it->second;
        }
        
        // 慢路径：检查全局缓存
        {
            std::lock_guard<std::mutex> lock(global_mutex_);
            auto git = global_cache_.find(key);
            if (git != global_cache_.end()) {
                int value = git->second;
                cache_[key] = value; // 更新本地缓存
                return value;
            }
        }
        
        // 计算新值
        int value = expensive_computation(key);
        {
            std::lock_guard<std::mutex> lock(global_mutex_);
            global_cache_[key] = value;
        }
        cache_[key] = value; // 更新本地缓存
        
        return value;
    }
    
private:
    static int expensive_computation(int key) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        return key * key;
    }
};

thread_local std::unordered_map<int, int> ThreadLocalCache::cache_;
std::mutex ThreadLocalCache::global_mutex_;
std::unordered_map<int, int> ThreadLocalCache::global_cache_;
```

#### 性能监控和调优
```cpp
class PerformanceMonitor {
    std::atomic<uint64_t> total_operations_{0};
    std::atomic<uint64_t> total_time_ns_{0};
    std::atomic<uint64_t> max_operation_time_ns_{0};
    
public:
    template<typename Func>
    auto measure_and_record(Func&& func) {
        auto start = std::chrono::high_resolution_clock::now();
        
        if constexpr (std::is_same_v<std::invoke_result_t<Func>, void>) {
            func();
            auto end = std::chrono::high_resolution_clock::now();
            auto duration = std::chrono::duration_cast<std::chrono::nanoseconds>(end - start).count();
            record_performance(duration);
        } else {
            auto result = func();
            auto end = std::chrono::high_resolution_clock::now();
            auto duration = std::chrono::duration_cast<std::chrono::nanoseconds>(end - start).count();
            record_performance(duration);
            return result;
        }
    }
    
    void record_performance(uint64_t duration_ns) {
        total_operations_.fetch_add(1);
        total_time_ns_.fetch_add(duration_ns);
        
        uint64_t current_max = max_operation_time_ns_.load();
        while (duration_ns > current_max && 
               !max_operation_time_ns_.compare_exchange_weak(current_max, duration_ns)) {
            // CAS失败，重试
        }
    }
    
    void print_statistics() const {
        uint64_t ops = total_operations_.load();
        uint64_t total_time = total_time_ns_.load();
        uint64_t max_time = max_operation_time_ns_.load();
        
        if (ops > 0) {
            std::cout << "Performance Statistics:\n";
            std::cout << "Total operations: " << ops << "\n";
            std::cout << "Total time: " << total_time / 1000000.0 << " ms\n";
            std::cout << "Average time: " << (total_time / ops) / 1000000.0 << " ms\n";
            std::cout << "Max time: " << max_time / 1000000.0 << " ms\n";
            std::cout << "Throughput: " << (ops * 1000000000.0) / total_time << " ops/sec\n";
        }
    }
    
    void reset() {
        total_operations_ = 0;
        total_time_ns_ = 0;
        max_operation_time_ns_ = 0;
    }
};

// 使用示例
class ConcurrentProcessor {
    PerformanceMonitor monitor_;
    
public:
    void process_batch(std::vector<int> data) {
        monitor_.measure_and_record([&data]() {
            // 并行处理数据
            std::vector<std::thread> threads;
            for (size_t i = 0; i < std::thread::hardware_concurrency(); ++i) {
                threads.emplace_back([this, &data, i]() {
                    size_t chunk_size = data.size() / std::thread::hardware_concurrency();
                    size_t start = i * chunk_size;
                    size_t end = (i == std::thread::hardware_concurrency() - 1) 
                                 ? data.size() : (i + 1) * chunk_size;
                    
                    for (size_t j = start; j < end; ++j) {
                        process_item(data[j]);
                    }
                });
            }
            
            for (auto& t : threads) {
                t.join();
            }
        });
    }
    
    void print_performance() {
        monitor_.print_statistics();
    }
    
private:
    void process_item(int item) {
        // 模拟处理工作
        std::this_thread::sleep_for(std::chrono::microseconds(item % 100));
    }
};
```

---

## 第7章：实战现代C++项目重构

### 7.1 项目重构策略

现代C++重构不仅是语法的更新，更是代码质量和开发效率的提升。本章通过一个具体的日志系统重构案例，展示现代C++特性的综合应用。

#### 原始代码分析
```cpp
// 旧版日志系统（C++03风格）
#include <cstdio>
#include <cstring>
#include <ctime>
#include <vector>

class Logger {
    FILE* file_;
    char buffer_[1024];
    
public:
    Logger(const char* filename) {
        file_ = fopen(filename, "w");
        if (!file_) {
            throw "Failed to open log file";
        }
    }
    
    ~Logger() {
        if (file_) {
            fclose(file_);
        }
    }
    
    void log(const char* level, const char* message) {
        if (!file_) return;
        
        time_t now = time(nullptr);
        strftime(buffer_, sizeof(buffer_), "%Y-%m-%d %H:%M:%S", localtime(&now));
        fprintf(file_, "[%s] %s: %s\n", buffer_, level, message);
        fflush(file_);
    }
};

// 使用示例
void old_usage() {
    Logger logger("app.log");
    logger.log("INFO", "Application started");
    logger.log("ERROR", "Something went wrong");
}
```

### 7.2 现代C++重构版本

#### 第一阶段：使用智能指针和现代构造
```cpp
#include <memory>
#include <fstream>
#include <sstream>
#include <chrono>

enum class LogLevel {
    DEBUG, INFO, WARNING, ERROR
};

class ModernLogger {
    std::unique_ptr<std::ofstream> file_;
    std::string buffer_;
    
    ModernLogger(std::unique_ptr<std::ofstream> file) 
        : file_(std::move(file)) {}
    
public:
    // 工厂函数，返回智能指针
    static std::unique_ptr<ModernLogger> create(const std::string& filename) {
        auto file = std::make_unique<std::ofstream>(filename);
        if (!file->is_open()) {
            return nullptr;
        }
        return std::unique_ptr<ModernLogger>(new ModernLogger(std::move(file)));
    }
    
    void log(LogLevel level, const std::string& message) {
        if (!file_) return;
        
        auto now = std::chrono::system_clock::now();
        auto time_t_now = std::chrono::system_clock::to_time_t(now);
        auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(
            now.time_since_epoch()) % 1000;
        
        std::ostringstream oss;
        oss << std::put_time(std::localtime(&time_t_now), "%Y-%m-%d %H:%M:%S")
            << '.' << std::setfill('0') << std::setw(3) << ms.count()
            << " [" << to_string(level) << "] " << message << '\n';
        
        *file_ << oss.str();
        file_->flush();
    }
    
    // 禁用拷贝，启用移动
    ModernLogger(const ModernLogger&) = delete;
    ModernLogger& operator=(const ModernLogger&) = delete;
    ModernLogger(ModernLogger&&) = default;
    ModernLogger& operator=(ModernLogger&&) = default;
    
private:
    static std::string to_string(LogLevel level) {
        switch (level) {
            case LogLevel::DEBUG: return "DEBUG";
            case LogLevel::INFO: return "INFO";
            case LogLevel::WARNING: return "WARNING";
            case LogLevel::ERROR: return "ERROR";
            default: return "UNKNOWN";
        }
    }
};
```

#### 第二阶段：添加Lambda回调和函数式特性
```cpp
#include <functional>
#include <vector>
#include <memory>

class LogHandler {
public:
    using LogCallback = std::function<void(LogLevel, const std::string&)>;
    
private:
    std::vector<LogCallback> callbacks_;
    std::mutex callbacks_mutex_;
    
public:
    void add_callback(LogCallback callback) {
        std::lock_guard<std::mutex> lock(callbacks_mutex_);
        callbacks_.push_back(std::move(callback));
    }
    
    void remove_callback(const LogCallback& callback) {
        std::lock_guard<std::mutex> lock(callbacks_mutex_);
        callbacks_.erase(std::remove(callbacks_.begin(), callbacks_.end(), callback), 
                        callbacks_.end());
    }
    
    void notify(LogLevel level, const std::string& message) {
        std::lock_guard<std::mutex> lock(callbacks_mutex_);
        for (const auto& callback : callbacks_) {
            try {
                callback(level, message);
            } catch (const std::exception& e) {
                // 防止一个回调失败影响其他回调
                std::cerr << "Log callback error: " << e.what() << std::endl;
            }
        }
    }
};

class AdvancedLogger {
    std::unique_ptr<ModernLogger> file_logger_;
    std::unique_ptr<LogHandler> handler_;
    LogLevel min_level_;
    std::mutex logger_mutex_;
    
public:
    AdvancedLogger(std::unique_ptr<ModernLogger> file_logger, 
                   std::unique_ptr<LogHandler> handler = nullptr,
                   LogLevel min_level = LogLevel::DEBUG)
        : file_logger_(std::move(file_logger))
        , handler_(std::move(handler))
        , min_level_(min_level) {}
    
    // 链式API
    AdvancedLogger& set_min_level(LogLevel level) {
        std::lock_guard<std::mutex> lock(logger_mutex_);
        min_level_ = level;
        return *this;
    }
    
    AdvancedLogger& add_file_output(const std::string& filename) {
        auto file_logger = ModernLogger::create(filename);
        if (file_logger) {
            file_logger_ = std::move(file_logger);
        }
        return *this;
    }
    
    AdvancedLogger& add_callback(LogHandler::LogCallback callback) {
        if (!handler_) {
            handler_ = std::make_unique<LogHandler>();
        }
        handler_->add_callback(std::move(callback));
        return *this;
    }
    
    void log(LogLevel level, const std::string& message) {
        std::lock_guard<std::mutex> lock(logger_mutex_);
        
        if (level >= min_level_) {
            // 输出到文件
            if (file_logger_) {
                file_logger_->log(level, message);
            }
            
            // 通知回调函数
            if (handler_) {
                handler_->notify(level, message);
            }
        }
    }
    
    // 便捷方法
    void debug(const std::string& message) { log(LogLevel::DEBUG, message); }
    void info(const std::string& message) { log(LogLevel::INFO, message); }
    void warning(const std::string& message) { log(LogLevel::WARNING, message); }
    void error(const std::string& message) { log(LogLevel::ERROR, message); }
};
```

### 7.3 异步日志系统

#### 异步日志实现
```cpp
#include <deque>
#include <condition_variable>
#include <atomic>

class AsyncLogger {
    struct LogEntry {
        LogLevel level;
        std::string message;
        std::chrono::steady_clock::time_point timestamp;
        
        LogEntry(LogLevel lvl, std::string msg)
            : level(lvl), message(std::move(msg)), 
              timestamp(std::chrono::steady_clock::now()) {}
    };
    
    std::deque<LogEntry> queue_;
    std::mutex queue_mutex_;
    std::condition_variable condition_;
    std::thread worker_thread_;
    std::atomic<bool> running_{true};
    std::vector<std::unique_ptr<AdvancedLogger>> outputs_;
    
public:
    AsyncLogger() {
        worker_thread_ = std::thread(&AsyncLogger::worker_function, this);
    }
    
    ~AsyncLogger() {
        running_ = false;
        condition_.notify_all();
        if (worker_thread_.joinable()) {
            worker_thread_.join();
        }
    }
    
    AsyncLogger(const AsyncLogger&) = delete;
    AsyncLogger& operator=(const AsyncLogger&) = delete;
    
    void add_output(std::unique_ptr<AdvancedLogger> logger) {
        outputs_.push_back(std::move(logger));
    }
    
    void log(LogLevel level, const std::string& message) {
        {
            std::unique_lock<std::mutex> lock(queue_mutex_);
            queue_.emplace_back(level, message);
        }
        condition_.notify_one();
    }
    
    void flush() {
        // 等待队列清空
        std::unique_lock<std::mutex> lock(queue_mutex_);
        condition_.wait(lock, [this]() { return queue_.empty(); });
    }
    
private:
    void worker_function() {
        while (running_ || !queue_.empty()) {
            LogEntry entry;
            
            {
                std::unique_lock<std::mutex> lock(queue_mutex_);
                condition_.wait(lock, [this]() { 
                    return !queue_.empty() || !running_; 
                });
                
                if (queue_.empty() && !running_) {
                    break;
                }
                
                entry = std::move(queue_.front());
                queue_.pop_front();
            }
            
            // 处理日志条目
            for (const auto& output : outputs_) {
                output->log(entry.level, entry.message);
            }
        }
    }
};

// 性能优化的异步日志器
class OptimizedAsyncLogger {
    struct BatchEntry {
        LogLevel level;
        std::string message;
        BatchEntry(LogLevel lvl, std::string msg) 
            : level(lvl), message(std::move(msg)) {}
    };
    
    std::vector<BatchEntry> current_batch_;
    std::mutex batch_mutex_;
    std::condition_variable batch_condition_;
    std::thread flush_thread_;
    std::atomic<bool> running_{true};
    std::atomic<bool> should_flush_{false};
    
    // 批处理参数
    static constexpr size_t MAX_BATCH_SIZE = 100;
    static constexpr std::chrono::milliseconds FLUSH_TIMEOUT{100};
    
    std::vector<std::unique_ptr<AdvancedLogger>> outputs_;
    
public:
    void add_output(std::unique_ptr<AdvancedLogger> logger) {
        outputs_.push_back(std::move(logger));
    }
    
    void log(LogLevel level, const std::string& message) {
        {
            std::lock_guard<std::mutex> lock(batch_mutex_);
            current_batch_.emplace_back(level, message);
            
            if (current_batch_.size() >= MAX_BATCH_SIZE) {
                should_flush_ = true;
            }
        }
        
        if (should_flush_) {
            batch_condition_.notify_one();
        }
    }
    
    void flush() {
        std::unique_lock<std::mutex> lock(batch_mutex_);
        should_flush_ = true;
        batch_condition_.wait(lock, [this]() { return current_batch_.empty(); });
    }
    
    OptimizedAsyncLogger() {
        flush_thread_ = std::thread(&OptimizedAsyncLogger::flush_worker, this);
    }
    
    ~OptimizedAsyncLogger() {
        running_ = false;
        batch_condition_.notify_all();
        if (flush_thread_.joinable()) {
            flush_thread_.join();
        }
    }
    
private:
    void flush_worker() {
        while (running_) {
            std::unique_lock<std::mutex> lock(batch_mutex_);
            
            auto timeout = std::chrono::milliseconds(FLUSH_TIMEOUT);
            auto wait_result = batch_condition_.wait_for(lock, timeout, 
                [this]() { return should_flush_ && !current_batch_.empty(); });
            
            if (wait_result || (!current_batch_.empty() && should_flush_)) {
                auto batch_to_flush = std::move(current_batch_);
                should_flush_ = false;
                lock.unlock();
                
                // 批量处理
                for (const auto& entry : batch_to_flush) {
                    for (const auto& output : outputs_) {
                        output->log(entry.level, entry.message);
                    }
                }
                
                lock.lock();
                if (current_batch_.empty()) {
                    batch_condition_.notify_all(); // 通知等待flush()的线程
                }
            }
        }
    }
};
```

### 7.4 现代C++最佳实践应用

#### RAII和资源管理
```cpp
class LoggerManager {
    std::vector<std::unique_ptr<AsyncLogger>> loggers_;
    std::shared_mutex loggers_mutex_;
    
public:
    template<typename LoggerType, typename... Args>
    LoggerType& create_logger(Args&&... args) {
        auto logger = std::make_unique<LoggerType>(std::forward<Args>(args)...);
        auto* logger_ptr = logger.get();
        
        {
            std::unique_lock<std::mutex> lock(get_mutex<LoggerType>());
            auto& vector = get_loggers<LoggerType>();
            vector.push_back(std::move(logger));
        }
        
        return *logger_ptr;
    }
    
    template<typename LoggerType>
    LoggerType& get_logger() {
        auto& vector = get_loggers<LoggerType>();
        if (vector.empty()) {
            throw std::runtime_error("No logger of type " + std::string(typeid(LoggerType).name()));
        }
        return *vector.back();
    }
    
    template<typename LoggerType>
    void flush_all() {
        auto& vector = get_loggers<LoggerType>();
        for (const auto& logger : vector) {
            logger->flush();
        }
    }
    
    void flush_all() {
        for (auto& logger : loggers_) {
            logger->flush();
        }
    }
    
private:
    // 异构容器管理不同类型的日志器
    template<typename LoggerType>
    std::vector<std::unique_ptr<LoggerType>>& get_loggers() {
        static std::vector<std::unique_ptr<LoggerType>> loggers;
        return loggers;
    }
    
    std::mutex& get_mutex(std::type_info) {
        static std::mutex mutex;
        return mutex;
    }
};
```

### 7.5 重构效果对比

#### 性能测试
```cpp
class LoggerBenchmark {
public:
    static void compare_loggers() {
        const int iterations = 100000;
        
        // 旧版同步日志
        auto old_logger = std::make_unique<ModernLogger>(
            ModernLogger::create("old_sync.log"));
        
        auto old_start = std::chrono::high_resolution_clock::now();
        for (int i = 0; i < iterations; ++i) {
            old_logger->log(LogLevel::INFO, "Test message " + std::to_string(i));
        }
        auto old_end = std::chrono::high_resolution_clock::now();
        auto old_duration = std::chrono::duration_cast<std::chrono::milliseconds>(old_end - old_start);
        
        // 新版异步日志
        auto new_logger = std::make_unique<AsyncLogger>();
        auto advanced_logger = std::make_unique<AdvancedLogger>(
            ModernLogger::create("new_async.log"));
        new_logger->add_output(std::move(advanced_logger));
        
        auto new_start = std::chrono::high_resolution_clock::now();
        for (int i = 0; i < iterations; ++i) {
            new_logger->log(LogLevel::INFO, "Test message " + std::to_string(i));
        }
        new_logger->flush();
        auto new_end = std::chrono::high_resolution_clock::now();
        auto new_duration = std::chrono::duration_cast<std::chrono::milliseconds>(new_end - new_start);
        
        std::cout << "同步日志时间: " << old_duration.count() << " ms\n";
        std::cout << "异步日志时间: " << new_duration.count() << " ms\n";
        std::cout << "性能提升: " << static_cast<double>(old_duration.count()) / new_duration.count() << "x\n";
    }
};
```

### 7.6 迁移指南

#### 渐进式迁移策略
```cpp
// 阶段1：保留API，升级实现
class LegacyCompatibleLogger {
    std::unique_ptr<ModernLogger> modern_logger_;
    
public:
    LegacyCompatibleLogger(const char* filename) 
        : modern_logger_(ModernLogger::create(filename)) {}
    
    // 保留旧API
    void log(const char* level, const char* message) {
        LogLevel log_level;
        if (strcmp(level, "DEBUG") == 0) log_level = LogLevel::DEBUG;
        else if (strcmp(level, "INFO") == 0) log_level = LogLevel::INFO;
        else if (strcmp(level, "WARNING") == 0) log_level = LogLevel::WARNING;
        else if (strcmp(level, "ERROR") == 0) log_level = LogLevel::ERROR;
        else log_level = LogLevel::DEBUG;
        
        modern_logger_->log(log_level, message);
    }
};

// 阶段2：提供迁移路径
class LoggerFactory {
public:
    enum class LoggerType {
        LEGACY_COMPATIBLE,
        MODERN_SYNC,
        ASYNC_BATCHED
    };
    
    static std::unique_ptr<AdvancedLogger> create_logger(LoggerType type, const std::string& config) {
        switch (type) {
            case LoggerType::LEGACY_COMPATIBLE:
                return std::make_unique<LegacyCompatibleLogger>(config.c_str());
            case LoggerType::MODERN_SYNC:
                return std::make_unique<AdvancedLogger>(ModernLogger::create(config));
            case LoggerType::ASYNC_BATCHED: {
                auto async_logger = std::make_unique<OptimizedAsyncLogger>();
                async_logger->add_output(std::make_unique<AdvancedLogger>(
                    ModernLogger::create(config)));
                return async_logger;
            }
            default:
                return nullptr;
        }
    }
};
```

---

## 第8章：代码示例和练习

### 8.1 综合练习：构建现代文本处理工具

#### 项目需求
构建一个现代文本处理工具，包含以下特性：
- 使用智能指针管理内存
- Lambda表达式进行文本变换
- Move语义优化性能
- 并发处理大文件
- 现代C++最佳实践

#### 完整实现
```cpp
#include <algorithm>
#include <execution>
#include <filesystem>
#include <memory>
#include <thread>
#include <future>
#include <fstream>
#include <sstream>
#include <regex>
#include <chrono>

class TextProcessor {
    struct ProcessingResult {
        std::string content;
        size_t line_count;
        size_t word_count;
        std::chrono::milliseconds processing_time;
        
        ProcessingResult(std::string c, size_t lc, size_t wc, std::chrono::milliseconds pt)
            : content(std::move(c)), line_count(lc), word_count(wc), processing_time(pt) {}
    };
    
    using TransformFunction = std::function<std::string(const std::string&)>;
    
public:
    // 现代文件处理接口
    static std::unique_ptr<TextProcessor> create() {
        return std::make_unique<TextProcessor>();
    }
    
    // 添加文本变换管道
    TextProcessor& add_transform(TransformFunction transform) {
        transforms_.push_back(std::move(transform));
        return *this;
    }
    
    // 管道式处理接口
    template<typename... Transforms>
    auto process_text(const std::string& input) {
        auto start = std::chrono::high_resolution_clock::now();
        
        std::string result = input;
        (transforms_.front() ? ... : (result = std::forward<Transforms>(transforms_)(result)));
        
        // 统计信息
        auto lines = std::count(result.begin(), result.end(), '\n') + 1;
        auto words = std::distance(
            std::sregex_iterator(result.begin(), result.end(), std::regex("\\w+")),
            std::sregex_iterator()
        );
        
        auto end = std::chrono::high_resolution_clock::now();
        
        return ProcessingResult(
            std::move(result), 
            lines, 
            words, 
            std::chrono::duration_cast<std::chrono::milliseconds>(end - start)
        );
    }
    
    // 并行文件处理
    std::vector<ProcessingResult> process_files_parallel(
        const std::vector<std::filesystem::path>& files,
        size_t thread_count = std::thread::hardware_concurrency()) {
        
        std::vector<std::future<ProcessingResult>> futures;
        
        // 使用线程池处理文件
        for (const auto& file : files) {
            futures.emplace_back(
                std::async(std::launch::async, &TextProcessor::process_single_file, this, file)
            );
        }
        
        std::vector<ProcessingResult> results;
        results.reserve(futures.size());
        
        for (auto& future : futures) {
            results.emplace_back(future.get());
        }
        
        return results;
    }
    
    // 内存优化的批量处理
    template<typename InputIterator>
    auto process_batch_optimized(InputIterator begin, InputIterator end) {
        using ResultType = decltype(process_text(*begin));
        std::vector<ResultType> results;
        
        const size_t batch_size = 1000;
        const size_t total_items = std::distance(begin, end);
        
        for (size_t i = 0; i < total_items; i += batch_size) {
            auto batch_end = std::next(begin, std::min(batch_size, total_items - i));
            
            // 并行处理批次
            std::vector<std::future<ResultType>> batch_futures;
            
            std::for_each(std::execution::par, begin, batch_end,
                [&](const auto& item) {
                    batch_futures.emplace_back(
                        std::async(std::launch::async, 
                                  &TextProcessor::process_text, this, item)
                    );
                });
            
            // 收集结果
            for (auto& future : batch_futures) {
                results.emplace_back(future.get());
            }
            
            begin = batch_end;
        }
        
        return results;
    }
    
    // 性能监控
    class PerformanceProfiler {
        std::chrono::time_point<std::chrono::high_resolution_clock> start_time_;
        std::unordered_map<std::string, size_t> operation_counts_;
        std::unordered_map<std::string, std::chrono::microseconds> total_times_;
        
    public:
        PerformanceProfiler() : start_time_(std::chrono::high_resolution_clock::now()) {}
        
        template<typename Func>
        auto measure_operation(const std::string& name, Func&& func) {
            auto start = std::chrono::high_resolution_clock::now();
            auto result = std::forward<Func>(func)();
            auto end = std::chrono::high_resolution_clock::now();
            
            auto duration = std::chrono::duration_cast<std::chrono::microseconds>(end - start);
            
            operation_counts_[name]++;
            total_times_[name] += duration;
            
            return result;
        }
        
        void print_report() const {
            std::cout << "\n=== Performance Report ===\n";
            for (const auto& [name, count] : operation_counts_) {
                auto total_time = total_times_.at(name);
                auto avg_time = total_time.count() / count;
                std::cout << name << ": " << count << " calls, "
                         << avg_time << " μs average\n";
            }
        }
    };

private:
    std::vector<TransformFunction> transforms_;
    
    ProcessingResult process_single_file(const std::filesystem::path& file_path) {
        auto start = std::chrono::high_resolution_clock::now();
        
        std::ifstream file(file_path);
        if (!file.is_open()) {
            throw std::runtime_error("Cannot open file: " + file_path.string());
        }
        
        std::string content((std::istreambuf_iterator<char>(file)),
                           std::istreambuf_iterator<char>());
        
        auto result = process_text(content);
        
        auto end = std::chrono::high_resolution_clock::now();
        result.processing_time = std::chrono::duration_cast<std::chrono::milliseconds>(end - start);
        
        return result;
    }
};
```

### 8.2 练习题目

#### 练习1：实现现代队列
```cpp
// 题目：使用现代C++特性实现一个线程安全的队列
// 要求：
// 1. 使用智能指针管理内存
// 2. 支持move语义
// 3. 提供RAII管理
// 4. 支持批量操作
// 5. 添加性能监控

template<typename T>
class ModernConcurrentQueue {
    // TODO: 实现
};

// 测试代码
void test_modern_queue() {
    ModernConcurrentQueue<int> queue;
    
    // 测试基本操作
    queue.push(1);
    queue.push(2);
    
    // 测试批量操作
    std::vector<int> items = {3, 4, 5};
    queue.push_batch(items.begin(), items.end());
    
    // 测试移动语义
    int value;
    queue.pop(value);
    
    std::cout << "Popped value: " << value << std::endl;
}
```

#### 练习2：实现函数式字符串工具
```cpp
// 题目：使用函数式编程风格实现字符串处理工具
// 要求：
// 1. 不可变字符串操作
// 2. 函数组合
// 3. 管道操作符
// 4. 惰性求值

class FunctionalString {
    std::string data_;
    
public:
    // TODO: 实现
    // - to_upper()
    // - to_lower()
    // - trim()
    // - replace(old, new)
    // - 管道操作符支持
    // - 函数组合
};

// 使用示例
auto result = FunctionalString("  hello world  ")
    | [](const auto& s) { return s.trim(); }
    | [](const auto& s) { return s.to_upper(); }
    | [](const auto& s) { return s.replace("WORLD", "UNIVERSE"); };
```

#### 练习3：异步任务调度器
```cpp
// 题目：实现一个异步任务调度器
// 要求：
// 1. 支持优先级任务
// 2. 任务依赖管理
// 3. 结果缓存
// 4. 错误处理
// 5. 性能优化

class TaskScheduler {
public:
    // TODO: 实现
    // - submit_task(priority, task)
    // - add_dependency(task_id, depends_on_id)
    // - wait_for_completion(task_id)
    // - get_result(task_id)
    // - cancel_task(task_id)
};

// 使用示例
void test_task_scheduler() {
    TaskScheduler scheduler;
    
    auto task1 = scheduler.submit_task(1, []() { 
        std::this_thread::sleep_for(std::chrono::seconds(1));
        return 42; 
    });
    
    auto task2 = scheduler.submit_task(0, [task1]() {
        auto result1 = scheduler.get_result(task1);
        return result1 * 2;
    });
    
    auto final_result = scheduler.wait_for_completion(task2);
    std::cout << "Final result: " << final_result << std::endl;
}
```

### 8.3 性能优化挑战

#### 挑战1：内存池优化
```cpp
// 设计一个内存池，支持以下特性：
// 1. 固定大小对象池
// 2. 变长内存块管理
// 3. 线程安全访问
// 4. 内存碎片整理
// 5. 性能统计

class OptimizedMemoryPool {
public:
    // TODO: 实现内存池接口
    
    template<typename T, typename... Args>
    T* allocate(Args&&... args) {
        // TODO: 优化分配算法
    }
    
    void deallocate(void* ptr) {
        // TODO: 优化回收算法
    }
    
    void print_statistics() {
        // TODO: 显示内存使用统计
    }
};
```

#### 挑战2：算法优化
```cpp
// 优化以下算法的性能：
// 1. 使用现代C++算法
// 2. 减少内存分配
// 3. 并行化处理
// 4. 缓存优化

std::vector<std::string> process_large_dataset_optimized(
    const std::vector<std::string>& data) {
    
    // TODO: 实现优化的数据集处理
    // 输入：大量字符串数据
    // 处理：去重、排序、过滤
    // 输出：处理后的字符串向量
    
    // 性能要求：
    // - 比标准实现快2-3倍
    // - 内存使用减少50%
    // - 支持多线程处理
}
```

### 8.4 项目实践：现代配置管理系统

#### 设计要求
使用现代C++设计一个配置管理系统：
```cpp
class ConfigManager {
public:
    // TODO: 实现配置管理功能
    // 1. JSON/YAML/TOML文件解析
    // 2. 类型安全的配置访问
    // 3. 热重载支持
    // 4. 验证规则
    // 5. 配置变更通知
    
    template<typename T>
    T get(const std::string& key, const T& default_value = T{}) {
        // TODO: 类型安全的配置获取
    }
    
    template<typename T>
    void set(const std::string& key, const T& value) {
        // TODO: 配置设置和验证
    }
    
    void watch(const std::string& key, std::function<void(const ConfigChange&)> callback) {
        // TODO: 配置变更监听
    }
    
    void load_from_file(const std::filesystem::path& file) {
        // TODO: 文件解析和验证
    }
};

// 使用示例
void config_demo() {
    ConfigManager config;
    config.load_from_file("config.json");
    
    // 类型安全访问
    int port = config.get<int>("server.port", 8080);
    std::string host = config.get<std::string>("server.host", "localhost");
    
    // 变更监听
    config.watch("server.port", [](const auto& change) {
        std::cout << "Port changed from " << change.old_value 
                  << " to " << change.new_value << std::endl;
    });
    
    // 动态更新
    config.set("server.port", 9000);
}
```

### 8.5 代码质量检查清单

#### 现代C++最佳实践检查表
```cpp
class CodeQualityChecker {
public:
    // 检查项目
    static void check_modern_cpp_features() {
        std::cout << "=== Modern C++ Code Quality Check ===\n";
        
        // ✓ 使用智能指针而非裸指针
        check_smart_pointers();
        
        // ✓ 使用RAII管理资源
        check_raii_pattern();
        
        // ✓ 启用move语义
        check_move_semantics();
        
        // ✓ 使用const正确性
        check_const_correctness();
        
        // ✓ 异常安全
        check_exception_safety();
        
        // ✓ 线程安全
        check_thread_safety();
        
        // ✓ 性能优化
        check_performance_optimization();
    }
    
private:
    static void check_smart_pointers() {
        std::cout << "1. Smart Pointers:\n";
        std::cout << "   ✓ Prefer unique_ptr for exclusive ownership\n";
        std::cout << "   ✓ Use shared_ptr for shared ownership\n";
        std::cout << "   ✓ Use weak_ptr to break cycles\n";
        std::cout << "   ✓ Use make_unique/make_shared for creation\n";
    }
    
    static void check_raii_pattern() {
        std::cout << "2. RAII Pattern:\n";
        std::cout << "   ✓ Resource acquisition in constructor\n";
        std::cout << "   ✓ Resource release in destructor\n";
        std::cout <<   "   ✓ Use std::lock_guard for mutexes\n";
    }
    
    // 其他检查方法...
};
```

### 8.6 总结和下一步学习

#### 现代C++技能路径图
```cpp
void learning_roadmap() {
    std::cout << "=== Modern C++ Learning Roadmap ===\n\n";
    
    std::cout << "基础阶段:\n";
    std::cout << "1. 智能指针 (unique_ptr, shared_ptr)\n";
    std::cout << "2. Lambda表达式\n";
    std::cout << "3. Move语义和右值引用\n";
    std::cout << "4. Auto类型推导\n\n";
    
    std::cout << "进阶阶段:\n";
    std::cout << "5. 模板编程\n";
    std::cout << "6. 并发编程 (std::thread, std::async)\n";
    std::cout << "7. 范围和算法 (Ranges)\n";
    std::cout << "8. 概念 (C++20 Concepts)\n\n";
    
    std::cout << "专家阶段:\n";
    std::cout << "9. 模板元编程\n";
    std::cout << "10. 高级并发模式\n";
    std::cout << "11. 内存模型和原子操作\n";
    std::cout << "12. 编译器优化技术\n\n";
    
    std::cout << "实践建议:\n";
    std::cout << "- 每周完成一个小项目\n";
    std::cout << "- 参与开源项目贡献\n";
    std::cout << "- 阅读现代C++库源码\n";
    std::cout << "- 性能分析和优化练习\n";
    std::cout << "- 持续学习C++新标准\n";
}
```

---

## 结语

现代C++不仅仅是语法糖的添加，它代表了一种更安全、更高效、更现代的编程范式。通过本教程的学习，您应该已经掌握了：

1. **智能指针**的使用，解决了内存管理的基本问题
2. **Lambda表达式**的应用，让代码更加简洁和表达力强
3. **Move语义**的优化，显著提升程序性能
4. **并发编程**的基础，为多核时代的程序设计做好准备
5. **函数式编程**的技巧，提升代码的抽象层次
6. **现代C++项目重构**的方法，将理论知识应用到实际开发中

### 持续学习建议

1. **实践为主**：理论学习必须配合大量实践
2. **代码审查**：参与代码审查，学习他人经验
3. **性能分析**：学会使用工具分析程序性能
4. **社区参与**：加入C++社区，跟踪最新发展
5. **阅读源码**：学习优秀开源项目的代码

现代C++是一个不断发展的语言，新的特性和最佳实践会持续出现。保持学习的热情，不断提升自己的编程技能。

**开始您的现代C++编程之旅吧！**

---

## 参考资源

### 在线资源
- [cppreference.com](https://en.cppreference.com/w/) - C++参考文档
- [Modern C++](https://moderncpp.com) - 现代C++教程
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) - C++核心指导原则

### 推荐书籍
- 《Effective Modern C++》- Scott Meyers
- 《Modern C++ Programming》- 各种现代C++教程
- 《C++ Concurrency in Action》- Anthony Williams

### 工具和库
- **编译器**：GCC, Clang, MSVC
- **构建工具**：CMake, Conan
- **代码质量**：Clang-Tidy, Cppcheck
- **性能分析**：Valgrind, perf, Intel VTune

祝您学习愉快，编程进步！