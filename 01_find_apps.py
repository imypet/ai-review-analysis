"""用关键词搜索，确认每个应用的 package name 和基本信息"""
from google_play_scraper import search
import pandas as pd

KEYWORDS = [
    "chatgpt", "claude ai", "google gemini", "perplexity ai", "microsoft copilot",
    "ai photo editor", "remini", "photoroom", "picsart", "canva",
    "grammarly", "quillbot", "jasper ai", "copy ai",
    "deepl translate", "google translate", "papago translate",
    "character ai", "replika", "talkie ai", "polybuzz",
    "capcut", "gauth", "question ai", "filmora", "meitu",
]

rows = []
for kw in KEYWORDS:
    try:
        hits = search(kw, lang="en", country="us", n_hits=3)
        for h in hits:
            rows.append({
                "keyword": kw,
                "appId": h["appId"],
                "title": h["title"],
                "developer": h.get("developer"),
                "score": h.get("score"),
                "installs": h.get("installs"),
            })
        print(f"✓ {kw}: {len(hits)} hits")
    except Exception as e:
        print(f"✗ {kw}: {e}")

df = pd.DataFrame(rows).drop_duplicates(subset="appId")
df.to_csv("apps_found.csv", index=False, encoding="utf-8-sig")
print(f"\n共找到 {len(df)} 个应用，已存 apps_found.csv")