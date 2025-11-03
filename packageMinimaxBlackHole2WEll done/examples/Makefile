# 光线弯曲效果示例程序 Makefile
# Light Bending Examples Makefile

# 编译器设置
CXX = g++
CXXFLAGS = -std=c++17 -O2 -Wall -Wextra -I../ray_tracker/include
TARGET = light_bending_examples
SOURCES = main.cpp basic_examples.cpp advanced_examples.cpp scientific_examples.cpp educational_examples.cpp interactive_examples.cpp

# 默认目标
all: $(TARGET)

# 编译可执行文件
$(TARGET): $(SOURCES)
	@echo "🔨 编译光线弯曲效果示例程序..."
	$(CXX) $(CXXFLAGS) $(SOURCES) -o $(TARGET)
	@echo "✓ 编译完成！"

# 运行程序
run: $(TARGET)
	@echo "🚀 运行程序..."
	./$(TARGET)

# 清理编译文件
clean:
	@echo "🧹 清理编译文件..."
	rm -f $(TARGET)
	rm -rf output/
	@echo "✓ 清理完成！"

# 创建输出目录
setup:
	@echo "📁 创建输出目录..."
	mkdir -p output/{basic,advanced,scientific,educational,interactive,frames}
	@echo "✓ 输出目录已创建"

# 只编译不运行
build: $(TARGET)

# 检查依赖
check:
	@echo "🔍 检查编译环境..."
	@if ! command -v $(CXX) &> /dev/null; then \
		echo "❌ 未找到 $(CXX) 编译器"; \
		exit 1; \
	fi
	@echo "✓ $(CXX) 编译器可用"
	@if [ -d "../ray_tracker/include" ]; then \
		echo "✓ 找到光线追踪库头文件"; \
	else \
		echo "⚠️ 未找到光线追踪库，将使用模拟函数"; \
	fi

# 安装到系统
install: $(TARGET)
	@echo "📦 安装程序..."
	sudo cp $(TARGET) /usr/local/bin/
	sudo cp README.md /usr/local/share/doc/light-bending-examples/
	@echo "✓ 安装完成！"

# 卸载程序
uninstall:
	@echo "🗑️ 卸载程序..."
	sudo rm -f /usr/local/bin/$(TARGET)
	sudo rm -f /usr/local/share/doc/light-bending-examples/README.md
	@echo "✓ 卸载完成！"

# 帮助信息
help:
	@echo "光线弯曲效果示例程序 Makefile"
	@echo ""
	@echo "可用目标:"
	@echo "  make          - 编译程序 (默认)"
	@echo "  make run      - 编译并运行程序"
	@echo "  make build    - 仅编译不运行"
	@echo "  make clean    - 清理编译文件"
	@echo "  make setup    - 创建输出目录"
	@echo "  make check    - 检查编译环境"
	@echo "  make install  - 安装到系统"
	@echo "  make uninstall- 从系统卸载"
	@echo "  make help     - 显示此帮助信息"
	@echo ""
	@echo "示例:"
	@echo "  make clean && make run    # 清理并重新运行"
	@echo "  make setup && make run    # 创建目录并运行"

# Phony targets (不产生文件的目标)
.PHONY: all run clean setup build check install uninstall help

# 默认目标
.DEFAULT_GOAL := all