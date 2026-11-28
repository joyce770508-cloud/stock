import time
from bs4 import BeautifulSoup
import requests

# 1. 要抓的股票代號（可自行增減，用逗號隔開）
stock = ["4771", "2330","2890","2454"]

# 2. 填入你的 Telegram 機器人 Token 與 Chat ID
token = "8563159517:AAEGLjW8KMuaVDlwqkNNmADSGQc_udMIx6c"
chat_id = "9108724053"

headers = {"User-Agent": "Mozilla/5.0"}

for i in range(len(stock)):
  stockid = stock[i]
  url = f"https://tw.stock.yahoo.com/quote/{stockid}.TW"

  r = requests.get(url, headers=headers, timeout=10)
  soup = BeautifulSoup(r.text, "html.parser")

  # 定位股價元素（保留投影片使用的 class 清單，並加上防呆避免抓不到時當機）
  price_tag = soup.find(
      "span",
      class_=[
          "Fz(32px) Fw(b) Lh(1) Mend(16px) D(f) Ai(c) C($c-trend-down)",
          "Fz(32px) Fw(b) Lh(1) Mend(16px) D(f) Ai(c)",
          "Fz(32px) Fw(b) Lh(1) Mend(16px) D(f) Ai(c) C($c-trend-up)",
      ],
  )

  if price_tag:
    price = price_tag.get_text(strip=True)
    message = f"股票 {stockid} 即時股價為 {price}"
  else:
    message = f"股票 {stockid} 暫時抓不到股價"

  tg_url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={message}"
  requests.get(tg_url, timeout=10)

  # 每次暫停 3 秒
  time.sleep(3)
