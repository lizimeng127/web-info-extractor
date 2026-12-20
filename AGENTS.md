# AGENTS.md

## 项目目标
构建网页信息提取工具，输入 URL，输出网页标题和去重后的有效超链接列表。

## 主要功能
- 用 requests 获取 HTML，用 beautifulsoup4 解析
- 提取 title 文本，缺失返回空字符串
- 提取 a 标签的 href，转绝对 URL，仅保留 http/https
- 按首次出现顺序去重

## 开发工具
Python 3.11+、uv、pytest、pytest-cov、Ruff、pre-commit

## 实际项目结构
- src/web_info_extractor/__init__.py：核心功能（parse_html、WebInfoExtractor、main）
- src/web_info_extractor/__main__.py：python -m 入口
- tests/test_web_info_extractor.py：单元测试
- AGENTS.md：本文件
- pyproject.toml：依赖与 Ruff 配置
- .pre-commit-config.yaml：提交前检查配置

## 编码规范
PEP 8，行宽 88，函数职责单一

## 测试命令
uv run pytest --cov=web_info_extractor --cov-branch --cov-report=term-missing

## 覆盖率要求
- 语句覆盖率 100%
- 分支覆盖率 ≥ 50%

## 质量检查命令
uv run ruff check .
uv run ruff format --check .
uv run pre-commit run --all-files

## 对 Coding Agent 的要求
- 修改前先读本文件
- 业务代码约 100 行，不超过 150 行
- 不添加不必要依赖
- 完成后运行测试和 Ruff
