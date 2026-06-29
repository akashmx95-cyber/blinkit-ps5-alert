import requests, time, os
from bs4 import BeautifulSoup
from datetime import datetime
import telegram

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
PINCODE = "110053"

PRODUCTS = [
    {"name": "PS5 Standard", "url": "https://blinkit.com/prn/x/prid/763266"},
    {"name": "PS5 Digital", "url": "https://blinkit.com/prn/x/prid/779739"}
]

def is_in_stock(text):
    out = ["coming soon", "out of stock", "notify me", "unavailable"]
    t = text.lower()
    return not any(x in t for x in out)

def check_product(product):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(product["url"], headers=headers, timeout=15)
        if r.status_code == 200 and is_in_stock(r.text):
            bot = telegram.Bot(token=BOT_TOKEN)
            msg = f"🚨 **STOCK ALERT** 🚨\n\n✅ {product['name']} IN STOCK!\n📍 {PINCODE}\n⏰ {datetime.now().strftime('%d %b %I:%M %p')}\n🔗 {product['url']}"
            bot.send_message(CHAT_ID, msg, parse_mode='Markdown')
            print(f"Alert sent: {product['name']}")
    except:
        pass

print("Running Blinkit Monitor...")
for p in PRODUCTS:
    check_product(p)
