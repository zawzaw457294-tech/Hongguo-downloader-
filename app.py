import os
from urllib.parse import urlparse
from flask import Flask, request, jsonify, render_template
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
ALLOWED_HOSTS = {"novelquickapp.com", "www.novelquickapp.com"}

def valid_share_url(url):
    try:
        p = urlparse(url)
        return p.scheme == "https" and p.hostname in ALLOWED_HOSTS
    except Exception:
        return False

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/inspect")
def inspect():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()
    if not valid_share_url(url):
        return jsonify(ok=False, error="လက်ရှိတွင် novelquickapp.com Share Link ကိုသာ စမ်းသပ်နိုင်ပါသည်။"), 400
    try:
        r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        title = (soup.title.string.strip() if soup.title and soup.title.string else "Hongguo Short Drama")
        # Deliberately do not scrape protected player endpoints or extract hidden stream tokens.
        desc = soup.find("meta", attrs={"name": "description"})
        description = desc.get("content", "").strip() if desc else ""
        og_image = soup.find("meta", property="og:image")
        cover = og_image.get("content", "") if og_image else ""
        return jsonify(
            ok=True, title=title, description=description, cover=cover,
            source=url,
            message="Share page ကို ဖတ်ရှုနိုင်ပါသည်။ Episode/MP4 ရရှိမှုကို သီးခြားအတည်ပြုရန် လိုအပ်ပါသည်။",
            downloadable=False,
            limitation="Login၊ token၊ paywall သို့မဟုတ် DRM ကာကွယ်ထားသော stream များကို ကျော်ဖြတ်ခြင်း မပြုလုပ်ပါ။"
        )
    except requests.RequestException:
        return jsonify(ok=False, error="Share page ကို ယခုအချိန်တွင် မဖတ်နိုင်ပါ။ Link ကို ပြန်စစ်ပြီး ထပ်စမ်းပါ။"), 502

@app.get("/health")
def health():
    return jsonify(ok=True, service="Hongguo Downloader starter")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
