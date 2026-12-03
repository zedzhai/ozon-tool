"""
Ozon 商品信息抓取工具 — Day 1
目标：先跑通「请求 → 解析 → 输出」这条最小链路。

用法：
    python main.py --demo           # 用测试页面验证环境是否通
    python main.py <ozon_url>       # 抓取真实商品页（下一步）
"""

import sys

import requests

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
}

DEMO_URL = "https://httpbin.org/get"


def fetch(url: str) -> requests.Response:
    """发一个最普通的 GET 请求，先确认网络和代理是通的。"""
    resp = requests.get(url, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    return resp


def run_demo() -> None:
    resp = fetch(DEMO_URL)
    data = resp.json()
    print("状态码   :", resp.status_code)
    print("目标地址 :", data.get("url"))
    print("出口 IP  :", data.get("origin"))


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] == "--demo":
        run_demo()
        print("\n环境 OK。下一步: python main.py <ozon商品链接>")
        return

    url = sys.argv[1]
    print(f"开始抓取: {url}")
    resp = fetch(url)
    print("状态码   :", resp.status_code)
    print("页面大小 :", len(resp.text), "字符")
    print("前 300 字符预览:")
    print(resp.text[:300])


if __name__ == "__main__":
    main()
