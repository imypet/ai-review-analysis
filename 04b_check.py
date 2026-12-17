"""看看没被打标签的差评在说什么"""
import pandas as pd
import re
from collections import Counter

df = pd.read_csv("reviews_tagged.csv")
neg_no_theme = df[(df["is_negative"]) & (df["theme_count"] == 0)]
print(f"未命中差评: {len(neg_no_theme)} 条 / 全部差评 {df['is_negative'].sum()} 条\n")

print("=" * 60)
print("随机 40 条未命中差评")
print("=" * 60)
for i, t in enumerate(neg_no_theme["content"].sample(40, random_state=7), 1):
    print(f"{i:2d}. {str(t)[:160].replace(chr(10), ' ')}")

STOP = set("""the a an and or but to of in for on with is are was were be been being it this that
these those my me i you your we they he she him her them not no so if at as by from have has had
do does did can could would should will just too very really app apps get got make made use used
using one two all any more most other some such only own same than then there their out up down
about into over after before again also even still back where when what which who how why""".split())

words = Counter()
for t in neg_no_theme["text_lower"].dropna():
    for w in re.findall(r"[a-z']{3,}", t):
        if w not in STOP:
            words[w] += 1

print("\n" + "=" * 60)
print("未命中差评里的高频词 TOP 60")
print("=" * 60)
for w, c in words.most_common(60):
    print(f"{w:20s} {c}")