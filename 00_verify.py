"""验证所有 appId 是否有效"""
from google_play_scraper import app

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

ok, bad = [], []

for name, (pkg, cat) in APPS.items():
    try:
        info = app(pkg, lang="en", country="us")
        score = info.get("score") or 0
        installs = info.get("installs") or "?"
        print(f"OK   {name:20s} | {score:.2f} | {installs:>15s} | {info['title'][:40]}")
        ok.append(name)
    except Exception as e:
        print(f"BAD  {name:20s} | 无效: {pkg}")
        bad.append((name, pkg))

print(f"\n有效 {len(ok)} 个，无效 {len(bad)} 个")
if bad:
    print("\n需要重新搜的：")
    for n, p in bad:
        print(f"  {n}: {p}")