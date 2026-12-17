"""给评论打主题标签 v2"""
import pandas as pd
import re

df = pd.read_csv("reviews_clean.csv")

THEMES = {
    "Paywall & Free Limits": r"\b(paywall|pay ?wall|not free|isn'?t free|wasn'?t free|all (is )?paid|everything (is )?paid|everything.{0,25}(payment|paid|pay)|needs? (money|to pay)|have to pay|must pay|requires? (payment|money|subscription)|free version|too expensive|overpriced|pricey|costs? (too )?much|renting|locked behind|pay to (use|unlock|see)|why (do i|should i) pay)\b",
    "Billing & Refund": r"\b(refund|refunded|charged|charge me|billing|bill|took my money|stole|scam|rip.?off|auto.?renew|renewed|cancel.{0,20}(subscription|plan|it)|can'?t cancel|hidden (fee|charge)|unauthorized|double.?charge)\b",
    "Content Restrictions": r"\b(censor\w*|restrict\w*|ban\b|banned|blocked|filter\w*|nsfw|policy|policies|guidelines|minor|age (restriction|verification)|won'?t let me|not allowed|against (the )?rules|wiped my|deleted my (bot|character|chat)|too strict|sanitiz\w*)\b",
    "Update & Regression": r"\b(new update|latest update|after (the )?update|update (ruined|broke|made|killed)|used to (be|work|love|enjoy|like)|was (so much )?better|fell off|getting worse|got worse|worse and worse|ruined|not the same|changed for the worse|old version|previous version|revert|bring (it|the old) back|bring back|went downhill)\b",
    "Crashes & Bugs": r"\b(crash\w*|freeze|freezes|frozen|bug\b|bugs|buggy|glitch\w*|won'?t (open|load|work|let me)|stuck|error\w*|broken|doesn'?t work|not working|force close|keeps (closing|stopping|crashing|logging)|shuts down|black screen|network error|connection (error|issue)|keeps saying)\b",
    "Accuracy & Quality": r"\b(wrong|inaccurate|incorrect|hallucinat\w*|bad answer|dumb|stupid|nonsense|misunderstood|doesn'?t understand|doesn'?t follow|ignores? (me|my|the)|off topic|braindead|made no sense|doesn'?t make sense|terrible (answer|translation|result)|poor quality|bad quality|low quality|inferior)\b",
    "UI & Usability": r"\b(ui\b|interface|layout|navigation|confusing|hard to (use|find|navigate)|not intuitive|where is|can'?t find|difficult to|cumbersome|clunky|awkward|buttons?|menu|redesign\w*)\b",
    "Ads": r"\b(ads?\b|advert\w*|commercial\w*|promo\w*|sponsored|too many ads?|ad every|anuncios|iklan|reklam|werbung|pubblicit\w*)\b",
    "Login & Account": r"\b(log ?in|loggin|sign ?in|sign ?up|account|password|verification|verify|otp|locked out|can'?t log|won'?t let me in|session|sign me out)\b",
    "Memory & Context": r"\b(memory|memories|forget\w*|forgot|remember|doesn'?t remember|context|lost my chat|out of context)\b",
    "Feature Request": r"\b(please add|wish|would be nice|need a|needs a|missing|should have|add support|can you add|hope you add|please make|would love|it would be (nice|great|better))\b",
    "Privacy & Data": r"\b(privacy|data|collect\w*|tracking|track\b|permission\w*|personal info|sell my|selling (my|your)|private chats?)\b",
    "Speed & Performance": r"\b(slow|lag|laggy|delay\w*|takes forever|too long|performance|loading forever|freezes? for)\b",
    "Generic Dissatisfaction": r"\b(terrible|awful|horrible|worst|hate|trash|garbage|sucks|sucked|waste\w*|disappoint\w*|pathetic|bad app|very bad|too bad|so bad|deleted (it|this)|uninstall\w*|not worth|do not (download|install)|don'?t (download|install)|wicked app)\b",
}

def classify(text):
    if not isinstance(text, str):
        return []
    return [k for k, p in THEMES.items() if re.search(p, text)]

df["themes"] = df["text_lower"].apply(classify)
df["theme_count"] = df["themes"].apply(len)

exploded = df.explode("themes").dropna(subset=["themes"])
exploded.to_csv("reviews_tagged_exploded.csv", index=False, encoding="utf-8-sig")
df.to_csv("reviews_tagged.csv", index=False, encoding="utf-8-sig")

neg_df = df[df["is_negative"]]
neg = exploded[exploded["is_negative"]]
neg_total = len(neg_df)

print("=== 差评主题分布 ===")
vc = neg["themes"].value_counts()
pct = (vc / neg_total * 100).round(1)
print(pd.DataFrame({"count": vc, "pct_of_neg": pct}).to_string())

print("\n=== 各品类差评主题占比（%）===")
cross = neg.groupby(["category", "themes"]).size().unstack(fill_value=0)
neg_by_cat = neg_df.groupby("category").size()
print((cross.div(neg_by_cat, axis=0) * 100).round(1).to_string())

print(f"\n=== 命中率 ===")
print(f"全部评论有标签: {len(df[df['theme_count']>0])}/{len(df)} = {len(df[df['theme_count']>0])/len(df)*100:.1f}%")
print(f"差评有标签:     {len(neg_df[neg_df['theme_count']>0])}/{neg_total} = {len(neg_df[neg_df['theme_count']>0])/neg_total*100:.1f}%")

print(f"\n=== 未命中的差评还剩 {len(neg_df[neg_df['theme_count']==0])} 条 ===")