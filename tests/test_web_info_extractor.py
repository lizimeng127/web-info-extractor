"""parse_html、WebInfoExtractor 与命令行入口的单元测试。"""

import runpy
from unittest.mock import patch

import requests

from web_info_extractor import WebInfoExtractor, main, parse_html

BASE = "https://example.com/a/page"


def test_parse_html_title_and_absolute_links():
    html = """
    <html><head><title>  测试标题  </title></head><body>
    <a href="/rel">相对</a>
    <a href="//cdn.example.com/x">协议相对</a>
    <a href="https://other.com/full">绝对</a>
    <a href="mailto:a@b.com">邮件</a>
    <a href="javascript:void(0)">脚本</a>
    <a>无 href</a>
    <a href="  ">空白</a>
    </body></html>
    """
    title, links = parse_html(html, BASE)
    assert title == "测试标题"
    assert links == [
        "https://example.com/rel",
        "https://cdn.example.com/x",
        "https://other.com/full",
    ]


def test_parse_html_dedupe_by_first_occurrence():
    html = """
    <a href="/x">1</a><a href="https://example.com/x">2</a>
    <a href="/y">3</a><a href="/x">4</a>
    """
    _, links = parse_html(html, BASE)
    assert links == ["https://example.com/x", "https://example.com/y"]


def test_parse_html_missing_title():
    title, links = parse_html("<a href='/z'>z</a>", BASE)
    assert title == ""
    assert links == ["https://example.com/z"]


def test_extract_uses_timeout_and_parses():
    response = requests.Response()
    response.status_code = 200
    response._content = b"<title>ok</title><a href='/p'>p</a>"
    with patch("web_info_extractor.requests.get", return_value=response) as get:
        result = WebInfoExtractor(timeout=3).extract(BASE)
    assert result == ("ok", ["https://example.com/p"])
    get.assert_called_once_with(BASE, timeout=3)


def test_extract_handles_request_exception():
    with patch(
        "web_info_extractor.requests.get",
        side_effect=requests.Timeout("timeout"),
    ):
        assert WebInfoExtractor().extract(BASE) == ("", [])


def test_main_prints_title_and_links(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["web_info_extractor", "https://example.com/"])
    monkeypatch.setattr(
        "web_info_extractor.WebInfoExtractor.extract",
        lambda self, url: ("T", ["https://example.com/a", "https://example.com/b"]),
    )
    main()
    out = capsys.readouterr().out
    assert "T" in out
    assert "链接数: 2" in out
    assert "https://example.com/a" in out
    assert "https://example.com/b" in out


def test_main_rejects_missing_url(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["web_info_extractor"])
    try:
        main()
    except SystemExit as exc:
        assert exc.code == 2
    else:
        raise AssertionError("expected SystemExit")
    assert "用法" in capsys.readouterr().err


def test_main_module_entry(monkeypatch):
    monkeypatch.setattr("sys.argv", ["web_info_extractor", "https://example.com/"])
    monkeypatch.setattr(
        "web_info_extractor.WebInfoExtractor.extract",
        lambda self, url: ("T", []),
    )
    runpy.run_module("web_info_extractor", run_name="__main__")
