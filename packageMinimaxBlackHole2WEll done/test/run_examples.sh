#!/bin/bash
# 黑洞模拟系统测试示例运行脚本

echo "🧪 黑洞模拟系统测试示例"
echo "========================"

# 运行示例测试
echo "运行物理准确性验证测试..."
cd /workspace/test
python3 validation_tests/test_physics_accuracy.py

echo ""
echo "运行Python可视化和集成测试..."
python3 python_tests/test_visualization_integration.py

echo ""
echo "运行系统集成测试..."
python3 integration_tests/test_system_integration.py

echo ""
echo "测试示例完成!"
echo "要运行完整测试套件，请使用:"
echo "  python3 run_all_tests.py"