from flask import Flask, render_template, request, jsonify
import re
import yt_dlp

app = Flask(__name__)

def normalize_profile_url(url):
    url = (url or "").strip()
    if not url:
        raise ValueError("请输入 TikTok 用户主页链接")
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    match = re.search(r"(https?://(?:www\\.)?tiktok\\.com/@[^/?#]+)", url, re.I)
    if not match:
        raise ValueError("请输入类似 https://www.tiktok.com/@username 的主页链接")
    return match.group(1)

def extract_latest_two(profile_url):
    opts = {
        "quiet": True,
        "no_warnings": True,
        "extract_flat": "in_playlist",
        "playlistend": 2,
        "skip_download": True,
        "ignoreerrors": True,
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(profile_url, download=False)
    entries = (info or {}).get("entries") or []
    videos = []
    username = (info or {}).get("uploader_id") or profile_url.rsplit("@", 1)[-1]
    for entry in entries:
        if not entry:
            continue
        vid = entry.get("id")
        link = entry.get("webpage_url") or entry.get("url")
        if vid:
            link = f"https://www.tiktok.com/@{username}/video/{vid}"
        if link:
            videos.append({"title": entry.get("title") or "TikTok 视频", "url": link})
    return videos[:2]

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/extract")
def api_extract():
    try:
        profile = normalize_profile_url((request.get_json(silent=True) or {}).get("url"))
        videos = extract_latest_two(profile)
        if not videos:
            return jsonify(error="未找到可访问的视频。主页可能是私密账号、受登录/地区限制，或 TikTok 页面结构已变化。"), 422
        return jsonify(profile=profile, videos=videos)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    except Exception as exc:
        return jsonify(error="抓取失败：" + str(exc)[:220] + "。可尝试更新 yt-dlp 或稍后重试。"), 502

if __name__ == "__main__":
    # Render sets PORT automatically
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
