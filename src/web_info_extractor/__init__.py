"""网页信息提取：解析标题与去重后的绝对链接。"""

from __future__ import annotations

import sys
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

DEFAULT_TIMEOUT = 10


def parse_html(html: str, base_url: str) -> tuple[str, list[str]]:
    """解析 HTML，返回标题与按首次出现去重的绝对 http/https 链接列表。"""
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    links: list[str] = []
    seen: set[str] = set()
    for anchor in soup.find_all("a"):
        href = anchor.get("href")
        if not href or not href.strip():
            continue
        absolute = urljoin(base_url, href.strip())
        if urlparse(absolute).scheme not in ("http", "https"):
            continue
        if absolute not in seen:
            seen.add(absolute)
            links.append(absolute)

    return title, links


class WebInfoExtractor:
    """抓取网页并提取标题与链接。"""

    def __init__(self, timeout: float = DEFAULT_TIMEOUT) -> None:
        self.timeout = timeout

    def extract(self, url: str) -> tuple[str, list[str]]:
        """获取 url 对应网页；请求失败时返回空结果。"""
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException:
            return "", []
        return parse_html(response.text, url)


def main() -> None:
    """命令行入口：python -m web_info_extractor <url>。"""
    if len(sys.argv) != 2:
        print("用法: python -m web_info_extractor <url>", file=sys.stderr)
        raise SystemExit(2)

    title, links = WebInfoExtractor().extract(sys.argv[1])
    print(f"标题: {title or '(无)'}")
    print(f"链接数: {len(links)}")
    for link in links:
        print(link)


if __name__ == "__main__":
    main()
