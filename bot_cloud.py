from flask import Flask
import threading
import time
import random
import datetime
import os
app = Flask(__name__)
bot_status = {"pair": "EURUSD", "status": "RUNNING", "last_signal": "WAITING", "last_update": str(datetime.datetime.now())}
def bot_loop():
    while True:
        price = 1.0800 + random.uniform(-0.002, 0.002)
        signal = "BUY" if price > 1.0800 else "SELL"
        bot_status["last_signal"] = f"{signal} @ {price:.5f}"
        bot_status["last_update"] = str(datetime.datetime.now())
        print(f"EURUSD: {price:.5f} - {signal}", flush=True)
        time.sleep(60)
@app.route('/')
def home():
    return f"<h1>EURUSD Bot is LIVE</h1><p>Status: {bot_status['status']}</p><p>Last Signal: {bot_status['last_signal']}</p><p>Last Update: {bot_status['last_update']}</p>"
@app.route('/status')
def status():
    return bot_status
if __name__ == '__main__':
    t = threading.Thread(target=bot_loop, daemon=True)
    t.start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
