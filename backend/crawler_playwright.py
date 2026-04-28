import asyncio
import json
import os
import re
from datetime import datetime
from playwright.async_api import async_playwright

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 要爬取的城市
CITIES = {
    "北京": "110000",
    "上海": "310000",
    "广州": "440100",
    "深圳": "440300",
    "成都": "510100",
    "杭州": "330100",
    "武汉": "420100",
    "南京": "320100",
    "西安": "610100",
    "郑州": "410100",
    "长沙": "430100",
    "天津": "120000",
    "重庆": "500000",
    "苏州": "320500",
}

async def fetch_traffic_data():
    """爬取真实交通数据"""
    results = []
    print(f"\n开始爬取 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    async with async_playwright() as p:
        # 启动浏览器
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        for city_name, city_code in CITIES.items():
            url = f"https://report.amap.com/detail.do?cityId={city_code}"
            print(f"\n正在爬取 {city_name}...")
            
            try:
                await page.goto(url, wait_until="networkidle", timeout=15000)
                await page.wait_for_timeout(5000)
                
                # 获取页面文本
                text = await page.inner_text("body")
                
                # 查找拥堵指数
                congestion = None
                patterns = [
                    r'拥堵指数[：:]\s*(\d+\.?\d*)',
                    r'实时拥堵指数[：:]\s*(\d+\.?\d*)',
                    r'(\d+\.?\d*)\s*级拥堵',
                ]
                
                for pattern in patterns:
                    match = re.search(pattern, text)
                    if match:
                        congestion = float(match.group(1))
                        break
                
                if congestion:
                    print(f"  ✅ 拥堵指数: {congestion}")
                    results.append({
                        "city": city_name,
                        "congestion": congestion,
                        "crawled_at": datetime.now().isoformat()
                    })
                else:
                    print(f"  ❌ 未找到数据")
                    
            except Exception as e:
                print(f"  ❌ 错误: {e}")
            
            await page.wait_for_timeout(2000)

        await browser.close()
    
    return results

async def main():
    data = await fetch_traffic_data()
    
    if data:
        filepath = os.path.join(DATA_DIR, "real_traffic.json")
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump({
                "timestamp": datetime.now().isoformat(),
                "data": data,
                "count": len(data)
            }, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 保存成功: {filepath}")
        print(f"📊 共 {len(data)} 个城市")
    else:
        print("\n❌ 没有获取到数据")

if __name__ == "__main__":
    asyncio.run(main())