import yfinance as yf
import requests
from bs4 import BeautifulSoup
from datetime import datetime

def get_financial_data():
    # 1. 抓取雅虎财经数据 (纳指、VIX、10年美债)
    tickers = {
        'Nasdaq 100': '^NDX',
        'VIX': '^VIX',
        '10Y Treasury': '^TNX'
    }
    
    data_results = {}
    for name, ticker in tickers.items():
        obj = yf.Ticker(ticker)
        # 获取最新的收盘价或当前价
        todays_data = obj.history(period='1d')
        if not todays_data.empty:
            price = todays_data['Close'].iloc[-1]
            data_results[name] = round(price, 2)
        else:
            data_results[name] = "N/A"

    # 2. 爬取席勒市盈率 (Shiller PE)
    try:
        url = "https://www.multpl.com/shiller-pe"
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        # 抓取页面上最新的数字
        pe_value = soup.find('div', id='current-value').text.strip().split('\n')[0]
        data_results['Shiller PE'] = pe_value
    except Exception as e:
        data_results['Shiller PE'] = "暂无数据"

    # 3. 生成 HTML 网页
    update_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    html_content = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <title>每日金融核心数据监控</title>
        <style>
            body {{ font-family: 'Helvetica Neue', Arial, sans-serif; background: #0f172a; color: #f8fafc; padding: 40px; text-align: center; }}
            .container {{ max-width: 800px; margin: 0 auto; background: #1e293b; padding: 30px; border-radius: 16px; box-shadow: 0 10px 25px rgba(0,0,0,0.3); }}
            h1 {{ color: #38bdf8; margin-bottom: 5px; }}
            .time {{ color: #64748b; font-size: 0.9rem; margin-bottom: 30px; }}
            .grid {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; }}
            .card {{ background: #334155; padding: 20px; border-radius: 12px; border-top: 4px solid #38bdf8; }}
            .card-title {{ font-size: 1rem; color: #94a3b8; }}
            .card-value {{ font-size: 2rem; font-weight: bold; margin-top: 10px; color: #ffffff; }}
            .vix {{ border-top-color: #f43f5e; }}
            .pe {{ border-top-color: #eab308; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>金融大盘早报监控</h1>
            <div class="time">最后更新时间 (UTC): {update_time}</div>
            <div class="grid">
                <div class="card">
                    <div class="card-title">纳斯达克 100 指数 (NDX)</div>
                    <div class="card-value">{data_results.get('Nasdaq 100')}</div>
                </div>
                <div class="card pe">
                    <div class="card-title">标普500 席勒市盈率 (Shiller PE)</div>
                    <div class="card-value">{data_results.get('Shiller PE')}</div>
                </div>
                <div class="card vix">
                    <div class="card-title">恐慌指数 (VIX)</div>
                    <div class="card-value">{data_results.get('VIX')}</div>
                </div>
                <div class="card">
                    <div class="card-title">美国 10 年期国债收益率</div>
                    <div class="card-value">{data_results.get('10Y Treasury')}%</div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

if __name__ == "__main__":
    get_financial_data()