# 生成PDF版本指南

由于教程内容非常庞大（17000+行），建议分章节生成PDF。

## 方法1：使用在线工具
1. 访问 https://www.markdowntopdf.com/
2. 上传单个章节的.md文件
3. 下载生成的PDF

## 方法2：使用pandoc（推荐）
```bash
# 安装pandoc
sudo apt-get install pandoc

# 生成单个章节PDF
pandoc chapter01_getting_started.md -o chapter01.pdf

# 生成所有章节
for file in tutorial_chapters/*.md; do
    pandoc "$file" -o "${file%.md}.pdf"
done
```

## 方法3：使用Python（markdown-pdf）
```bash
uv pip install markdown-pdf

# 生成PDF
markdown-pdf tutorial_chapters/chapter01_getting_started.md
```

## 已完成章节列表
1. chapter01_getting_started.md (第1章)
2. chapter02_basic_syntax.md (第2章)
3. chapter03_data_types.md (第3章)
4. chapter04_control_flow.md (第4章)
5. chapter05_functions.md (第5章)
6. projects_stage1.md (第一阶段项目)

每个文件都是独立完整的，可以单独阅读。
