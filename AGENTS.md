# AGENTS.md

## 项目目标
构建网页信息提取工具，输入 URL，输出网页标题和去重后的有效超链接列表。

## 主要功能
- 用 requests 获取 HTML，用 beautifulsoup4 解析
- 提取 title 文本，缺失返回空字符串
- 提取 a 标签的 href，转绝对 URL，仅保留 http/https
- 按首次出现顺序去重

## 开发工具
Python 3.12+、uv、pytest、Ruff

## 代码组织
- src/web_info_extractor/ 放业务代码
- tests/ 放测试
- HTML 解析与 HTTP 请求分离，便于测试

## 编码规范
PEP 8，行宽 88，函数职责单一

## 对 Coding Agent 的要求
- 修改前先读本文件
- 业务代码约 100 行，不超过 150 行
- 不添加不必要依赖
- 完成后运行测试和 Ruff
