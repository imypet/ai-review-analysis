"""批量抓取 Google Play 评论"""
from google_play_scraper import reviews, Sort
import pandas as pd
import time
import random

# ⚠️ 把这里换成你从 apps_found.csv 里挑出来的真实 appId
APPS = {
    # ===== AI 翻译 (6) =====
    "DeepL":             ("com.deepl.mobiletranslator",                 "AI Translation"),
    "Google Translate":  ("com.google.android.apps.translate",          "AI Translation"),
    "Papago":            ("com.naver.labs.translator",                  "AI Translation"),
    "iTranslate":        ("at.nk.tools.iTranslate",                     "AI Translation"),
    "Instant Translate": ("com.spaceship.screen.textcopy",              "AI Translation"),
    "MS Translator":     ("com.microsoft.translator",                   "AI Translation"),

    # ===== AI 陪伴 (6) =====
    "Character.AI":      ("ai.character.app",                           "AI Companion"),
    "Chai":              ("com.Beauchamp.Messenger.external",           "AI Companion"),
    "Replika":           ("ai.replika.app",                             "AI Companion"),
    "Talkie":            ("com.weaver.app.prod",                        "AI Companion"),
    "Botify":            ("ai.botify.app",                              "AI Companion"),
    "Fantasia":          ("com.fantasia.ai",                            "AI Companion"),

    # ===== 中国出海 · 教育 (4) =====
    "Gauth":             ("com.education.android.h.intelligence",       "CN Education"),
    "Question.AI":       ("com.qianfan.aihomework",                     "CN Education"),
    "Solvely":           ("com.solvely.photo.math.solver.calculator.ai","CN Education"),
    "Quiz AI":           ("com.intsig.camexam",                         "CN Education"),

    # ===== 中国出海 · 内容工具 (5) =====
    "CapCut":            ("com.lemon.lvoverseas",                       "CN Content"),
    "Filmora":           ("com.wondershare.filmorago",                  "CN Content"),
    "Meitu":             ("com.mt.mtxx.mtxx",                           "CN Content"),
    "Wink":              ("com.meitu.wink",                             "CN Content"),
    "BeautyCam":         ("com.meitu.meiyancamera",                     "CN Content"),

    # ===== AI 助手 (5) =====
    "ChatGPT":           ("com.openai.chatgpt",                         "AI Assistant"),
    "Claude":            ("com.anthropic.claude",                       "AI Assistant"),
    "Gemini":            ("com.google.android.apps.bard",               "AI Assistant"),
    "Perplexity":        ("ai.perplexity.app.android",                  "AI Assistant"),
    "Copilot":           ("com.microsoft.office.officehubrow",          "AI Assistant"),

    # ===== AI 图像 (4) =====
    "Photoroom":         ("com.photoroom.app",                          "AI Image"),
    "Remini":            ("com.bigwinepot.nwdn.international",          "AI Image"),
    "PicsArt":           ("com.picsart.studio",                         "AI Image"),
    "Canva":             ("com.canva.editor",                           "AI Image"),

    # ===== AI 写作 (2) =====
    "Grammarly":         ("com.grammarly.android.keyboard",             "AI Writing"),
    "QuillBot":          ("com.quillbot.mobile",                        "AI Writing"),
}

COUNT_PER_APP = 1500

all_rows = []
failed = []

for name, (pkg, category) in APPS.items():
    try:
        result, _ = reviews(
            pkg,
            lang="en",
            country="us",
            sort=Sort.NEWEST,
            count=COUNT_PER_APP,
        )
        for r in result:
            all_rows.append({
                "app": name,
                "package": pkg,
                "category": category,
                "score": r["score"],
                "content": r["content"],
                "date": r["at"],
                "thumbs": r["thumbsUpCount"],
                "version": r.get("reviewCreatedVersion"),
            })
        print(f"✓ {name}: {len(result)} 条")
    except Exception as e:
        print(f"✗ {name}: {type(e).__name__} {e}")
        failed.append(name)

    time.sleep(random.uniform(1.0, 2.0))

df = pd.DataFrame(all_rows)
df["date"] = pd.to_datetime(df["date"])
df.to_csv("reviews_raw.csv", index=False, encoding="utf-8-sig")

print(f"\n总计 {len(df)} 条评论，覆盖 {df['app'].nunique()} 个应用")
print(f"失败: {failed if failed else '无'}")
print(df["category"].value_counts())