#!/usr/bin/env python3
"""
许可证和版权信息
License and Copyright Information

作者: MiniMax AI
版本: 1.0.0
日期: 2025-10-30
许可证: MIT License
"""

import os
from datetime import datetime
from typing import Dict, Any


# 版权和许可证信息
COPYRIGHT_INFO = {
    'author': 'MiniMax AI',
    'version': '1.0.0',
    'date': '2025-10-30',
    'license': 'MIT License',
    'copyright': f"Copyright (c) {datetime.now().year} MiniMax AI",
    'description': '黑洞光线追踪系统 - 用于科学研究的开源软件'
}

# MIT许可证文本
MIT_LICENSE_TEXT = """
MIT License

Copyright (c) 2025 MiniMax AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

# 第三方库许可证信息
THIRD_PARTY_LICENSES = {
    'numpy': {
        'license': 'BSD-3-Clause',
        'copyright': 'Copyright (c) 2005-2023, NumPy Developers.',
        'url': 'https://numpy.org/'
    },
    'matplotlib': {
        'license': 'PSF-like',
        'copyright': 'Copyright (c) 2012-2023 Matplotlib Development Team',
        'url': 'https://matplotlib.org/'
    },
    'scipy': {
        'license': 'BSD-3-Clause',
        'copyright': 'Copyright (c) 2001-2023, SciPy Developers',
        'url': 'https://scipy.org/'
    },
    'tkinter': {
        'license': 'Python Software Foundation License',
        'copyright': 'Copyright (c) 2001-2023 Python Software Foundation',
        'url': 'https://www.python.org/'
    },
    'pathlib': {
        'license': 'Python Software Foundation License',
        'copyright': 'Copyright (c) 2001-2023 Python Software Foundation',
        'url': 'https://www.python.org/'
    },
    'json': {
        'license': 'Python Software Foundation License',
        'copyright': 'Copyright (c) 2001-2023 Python Software Foundation',
        'url': 'https://www.python.org/'
    }
}

# 开源声明
ACKNOWLEDGMENTS = """
致谢和开源声明

本项目使用了以下开源库，感谢它们的开发者：

1. NumPy - 数值计算的基础库
   https://numpy.org/
   
2. Matplotlib - 科学计算可视化
   https://matplotlib.org/
   
3. SciPy - 科学计算工具包
   https://scipy.org/

4. Python标准库 - 提供了丰富的基础功能
   https://www.python.org/

特别感谢：
- Python社区提供了优秀的开发环境
- 开源科学计算社区的无私贡献
- 所有参与科学计算和可视化开发的开发者

本项目遵循开源精神，欢迎社区贡献和改进建议。
"""


def get_copyright_info() -> Dict[str, Any]:
    """获取版权信息"""
    return COPYRIGHT_INFO.copy()


def get_license_info() -> Dict[str, Any]:
    """获取许可证信息"""
    info = COPYRIGHT_INFO.copy()
    info.update({
        'main_license': 'MIT License',
        'text': MIT_LICENSE_TEXT,
        'third_party': THIRD_PARTY_LICENSES.copy()
    })
    return info


def print_copyright():
    """打印版权信息"""
    print("=" * 60)
    print(f"{COPYRIGHT_INFO['description']}")
    print("-" * 60)
    print(f"版本: {COPYRIGHT_INFO['version']}")
    print(f"作者: {COPYRIGHT_INFO['author']}")
    print(f"日期: {COPYRIGHT_INFO['date']}")
    print(f"版权: {COPYRIGHT_INFO['copyright']}")
    print(f"许可证: {COPYRIGHT_INFO['license']}")
    print("=" * 60)


def print_license():
    """打印完整许可证信息"""
    print_copyright()
    print("\n" + "=" * 60)
    print("MIT LICENSE")
    print("=" * 60)
    print(MIT_LICENSE_TEXT)
    
    print("\n" + "=" * 60)
    print("THIRD-PARTY LICENSES")
    print("=" * 60)
    
    for lib, info in THIRD_PARTY_LICENSES.items():
        print(f"\n{lib.upper()}:")
        print(f"  许可证: {info['license']}")
        print(f"  版权: {info['copyright']}")
        print(f"  网址: {info['url']}")
    
    print("\n" + "=" * 60)
    print("ACKNOWLEDGMENTS")
    print("=" * 60)
    print(ACKNOWLEDGMENTS)


def generate_license_file(output_path: str = "LICENSE") -> None:
    """生成许可证文件"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(MIT_LICENSE_TEXT)
    
    print(f"许可证文件已生成: {output_path}")


def generate_third_party_licenses_file(output_path: str = "THIRD_PARTY_LICENSES.md") -> None:
    """生成第三方许可证文件"""
    content = f"""# 第三方许可证

本项目使用的第三方库及其许可证信息：

"""
    
    for lib, info in THIRD_PARTY_LICENSES.items():
        content += f"""## {lib}

- **许可证**: {info['license']}
- **版权**: {info['copyright']}
- **网址**: {info['url']}

"""
    
    content += "\n## 致谢\n\n"
    content += ACKNOWLEDGMENTS
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"第三方许可证文件已生成: {output_path}")


def generate_copyright_notice(output_path: str = "COPYRIGHT.txt") -> None:
    """生成版权声明文件"""
    content = f"""黑洞光线追踪系统版权声明

版本: {COPYRIGHT_INFO['version']}
作者: {COPYRIGHT_INFO['author']}
日期: {COPYRIGHT_INFO['date']}
版权: {COPYRIGHT_INFO['copyright']}
许可证: {COPYRIGHT_INFO['license']}

{description}

本软件按"现状"提供，不提供任何形式的明示或暗示担保。
使用本软件造成的任何直接或间接损失，开发者概不负责。

如需更多信息，请参阅 LICENSE 文件。
"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"版权声明文件已生成: {output_path}")


def check_license_compliance() -> Dict[str, Any]:
    """检查许可证合规性"""
    compliance_report = {
        'compliant': True,
        'warnings': [],
        'missing_files': [],
        'recommendations': []
    }
    
    # 检查必需文件是否存在
    required_files = ['LICENSE', 'README.md', 'requirements.txt']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        compliance_report['missing_files'] = missing_files
        compliance_report['compliant'] = False
    
    # 检查开源许可证兼容性
    compliance_report['recommendations'].extend([
        "确保所有依赖库都使用兼容的开源许可证",
        "在商业使用时遵守MIT许可证的要求",
        "保留原作者的版权声明",
        "提供源代码访问（如果需要）"
    ])
    
    # 检查版权年份
    current_year = datetime.now().year
    copyright_year = int(COPYRIGHT_INFO['date'].split('-')[0])
    
    if copyright_year < current_year:
        compliance_report['warnings'].append(
            f"版权年份 ({copyright_year}) 可能需要更新到当前年份 ({current_year})"
        )
    
    return compliance_report


def print_license_compliance_report():
    """打印许可证合规性报告"""
    report = check_license_compliance()
    
    print("=" * 60)
    print("许可证合规性报告")
    print("=" * 60)
    
    if report['compliant']:
        print("✓ 许可证合规性检查通过")
    else:
        print("✗ 发现许可证合规性问题")
    
    if report['missing_files']:
        print(f"\n缺少文件:")
        for file in report['missing_files']:
            print(f"  - {file}")
    
    if report['warnings']:
        print(f"\n警告:")
        for warning in report['warnings']:
            print(f"  - {warning}")
    
    if report['recommendations']:
        print(f"\n建议:")
        for rec in report['recommendations']:
            print(f"  - {rec}")
    
    print("=" * 60)


def get_attribution_text() -> str:
    """获取署名文本（用于第三方集成）"""
    return f"""
本项目基于黑洞光线追踪系统开发，使用了以下开源组件：

- {COPYRIGHT_INFO['description']} v{COPYRIGHT_INFO['version']}
- 版权 {COPYRIGHT_INFO['copyright']}
- 许可证: {COPYRIGHT_INFO['license']}

详细许可证信息请参阅项目文档。
    """.strip()


def validate_license_format(license_text: str) -> bool:
    """验证许可证文本格式"""
    # 基本的格式检查
    required_elements = [
        'MIT License',
        'Permission is hereby granted',
        'THE SOFTWARE IS PROVIDED "AS IS"'
    ]
    
    for element in required_elements:
        if element not in license_text:
            return False
    
    return True


if __name__ == '__main__':
    # 测试许可证系统
    print("许可证和版权信息测试")
    print("-" * 40)
    
    # 显示版权信息
    print_copyright()
    
    # 显示许可证
    print("\n" + "=" * 60)
    print("许可证信息")
    print("=" * 60)
    print_license()
    
    # 检查合规性
    print("\n" + "=" * 60)
    print_license_compliance_report()
    
    # 生成许可证文件
    print("\n" + "=" * 60)
    print("生成许可证文件")
    print("=" * 60)
    generate_license_file()
    generate_third_party_licenses_file()
    generate_copyright_notice()
    
    # 显示署名文本
    print("\n" + "=" * 60)
    print("署名文本")
    print("=" * 60)
    print(get_attribution_text())