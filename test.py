"""应用级画像"""
import pandas as pd
from ast import literal_eval

df = pd.read_csv("reviews_tagged.csv")
df["themes"] = df["themes"].apply(literal_eval)

neg_df = df[df["is_negative"]]
exploded = df.explode("themes").dropna(subset=["themes"])
neg = exploded[exploded["is_negative"]]

stats = (df.groupby(["app", "category"])
         .agg(n=("score", "size"), avg=("score", "mean"), neg=("is_negative", "mean"))
         .reset_index())
stats["neg_pct"] = (stats["neg"] * 100).round(1)
stats["avg"] = stats["avg"].round(2)
stats = stats.sort_values("avg")

print("=== 全部 32 个应用，按平均分升序 ===")
print(stats[["app", "category", "n", "avg", "neg_pct"]].to_string(index=False))

print("\n\n=== 差评最多的 6 个应用的病根 ===")
worst = stats.head(6)["app"].tolist()
for app in worst:
    sub = neg[neg["app"] == app]["themes"].value_counts().head(4)
    total = len(neg_df[neg_df["app"] == app])
    row = stats[stats["app"] == app].iloc[0]
    print(f"\n【{app}】{row['category']} | 均分 {row['avg']} | 负评 {row['neg_pct']}% | 差评 {total} 条")
    for t, c in sub.items():
        print(f"    {t:26s} {c:5d} 条  ({c/total*100:.1f}%)")