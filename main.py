import os
import requests
import google.generativeai as genai
from duckduckgo_search import DDGS

# Environment Variables
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": text, "parse_mode": "Markdown"}
    requests.post(url, json=payload)

def run_automatic_briefing():
    try:
        ddg = DDGS()
        news_results = ddg.text("Top Trending Crypto and Stock Market updates today", max_results=6)
        news_text = "\n".join([item['body'] for item in news_results])

        prompt = f"""
        तुम एक एक्सपर्ट फाइनेंशियल और ट्रेडिंग एडवाइजर AI हो। नीचे दिए गए डेटा का एनालिसिस करके रिपोर्ट तैयार करो:

        1. 📊 **मार्केट का मूड:** (Bullish / Neutral / Bearish)
        2. 📰 **टॉप 3 काम की खबरें:** (बहुत छोटी समरी)
        3. 💡 **शेयर / क्रिप्टो सजेशन्स (Actionable Signals):**
           - **Coin/Stock Name:** [नाम]
           - **Action:** [BUY / WATCHLIST / AVOID]
           - **Reason (वजह):** (न्यूज़ या मार्केट ट्रेंड का लॉजिक)

        ⚠️ *नोट: उत्तर हमेशा स्पष्ट, शॉर्ट और बुलेट पॉइंट्स में होना चाहिए।*

        डेटा: {news_text}
        """
        
        response = model.generate_content(prompt)
        final_report = f"🤖 **ऑटोमैटिक मार्केट ब्रीफ + सिग्नल रिपोर्ट**\n\n{response.text}"
        send_telegram_message(final_report)
    except Exception as e:
        send_telegram_message(f"❌ Error occurred: {str(e)}")

if __name__ == "__main__":
    run_automatic_briefing()
    
