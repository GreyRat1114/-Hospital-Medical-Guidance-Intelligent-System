# basic_news_scraper.py
import requests
from bs4 import BeautifulSoup
import time
import json
from datetime import datetime

# 目标网址（以新浪新闻为例）
TARGET_URL = "https://health.sina.com.cn/news/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def get_html(url):
    """获取网页HTML内容"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        # 显式指定编码为UTF-8
        response.encoding = 'utf-8'
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"请求失败: {e}")
        return None


def parse_news(html):
    """解析HTML，提取新闻信息"""
    if not html:
        return []

    soup = BeautifulSoup(html, "html.parser")
    news_list = []

    # 使用更广泛的选择器查找新闻
    # 尝试多种可能的新闻链接选择器
    selectors = [
        'a[href*="news"]',  # 包含news的链接
        'a[href*=".shtml"]',  # 新闻页面通常以.shtml结尾
        '.news-item a',  # 新闻项链接
        'h2 a',  # 标题链接
        'h3 a',  # 标题链接
        '.title a'  # 标题链接
    ]

    links = []
    for selector in selectors:
        links.extend(soup.select(selector))

    # 去重
    unique_links = []
    seen_urls = set()
    for link in links:
        href = link.get('href')
        if href and href not in seen_urls:
            unique_links.append(link)
            seen_urls.add(href)

    for link in unique_links[:20]:  # 限制数量避免过多请求
        try:
            title = link.get_text(strip=True)
            url = link['href']

            # 更宽松的过滤条件
            if title and len(title) > 5:  # 降低标题长度要求
                # 补全URL
                if url.startswith('/'):
                    url = "https://news.sina.com.cn" + url
                elif not url.startswith('http'):
                    continue  # 跳过无效链接

                news_item = {
                    "标题": title,
                    "链接": url,
                    "爬取时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                news_list.append(news_item)

            time.sleep(0.1)  # 简单延时
        except Exception as e:
            continue

    return news_list


def save_news(news_list):
    """保存新闻数据"""
    if not news_list:
        print("无新闻数据可保存")
        return

    # 保存为JSON文件
    filename = f"news_20251212_143534.json"
    try:
        # 显式指定UTF-8编码
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(news_list, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"保存失败: {e}")


def pa_news():
    print("开始爬取新闻...")

    # 获取页面内容
    html = get_html(TARGET_URL)
    if not html:
        print("页面获取失败")
        return

    # 解析新闻
    news_list = parse_news(html)
    print(f"共获取5条新闻")

    # 即时显示内容
    for i, news in enumerate(news_list[:5], 1):
        print(f"{i}. {news['标题']}")
        print(f"   链接: {news['链接']}")

    # 保存数据
    save_news(news_list)

    print("当日新闻展示完成!")


