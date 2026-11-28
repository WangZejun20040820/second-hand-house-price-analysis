### 二手房数据分析
print("========================= 二手房数据分析 ==========================")
# 导包
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("======================== Matplotlib ➕ Seaborn 数据可视化 ========================")

# 阶段五：数据可视化
print("============================= 数据可视化 =============================")
# 每题都要写出代码并截图。记得先设置中文字体，避免中文乱码：
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'FangSong', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False
# 数据读写
df = pd.read_csv("Data_02_Pandas_Practice_CleanData.csv", low_memory=False)
# 修改数据类型和之前数据保持一致
df["tags_list"] = df["tags_list"].astype("object")
df["area_sqm_level"] = pd.cut(x=df["area_sqm"],
                              bins=[0, 70, 90, 120, 150, float("inf")],
                              labels=["70m²以下", "70~90m²", "90~120m²", "120~150m²", "150m²以上"],
                              right=False)
# 预览
# print(df.head())
# df.info()



# 任务 13：各城市房源数量 柱状图（横向，按数量排序）。
print("------------------------- 各城市房源数量-柱状图 -------------------------")
ser_1 = df["city"].value_counts().sort_values()
ser_1.plot(kind="barh", figsize=(15, 8), color='#4C8CBF', width=0.65, alpha=0.9, zorder=3)
# 文字标注，给 “x” 向右一点点偏移量
max_val_1 = ser_1.max()
for j, i in enumerate(ser_1.values):
    plt.text(i + max_val_1 * 0.01, j, f"{i}", ha="left", va="center", fontsize=10)  # 最大值的1%，

plt.title("各城市房源数量-柱状图", fontsize=15, fontweight="bold", pad=12)
plt.xlabel("房源数量", fontsize=12, labelpad=5)
plt.ylabel("城市", fontsize=12, labelpad=5)
plt.grid(axis="both", linestyle="--", color="grey", alpha=0.3, zorder=0)

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_1.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 14：各城市平均单价 柱状图（横向，按均价排序）。
print("------------------------- 各城市平均单价-柱状图 -------------------------")
ser_2 = df.groupby("city")["unit_price"].mean().round(2).sort_values()
ser_2.plot(kind="barh", figsize=(15, 8), color='#E8A33D', width=0.65, alpha=0.9, zorder=3)
max_val_2 = ser_2.max()
for j, i in enumerate(ser_2.values):
    plt.text(i + max_val_2 * 0.01, j, f"{i}", ha="left", va="center", fontsize=10)

plt.title("各城市平均单价-柱状图", fontsize=15, fontweight="bold", pad=12)
plt.xlabel("平均单价", fontsize=12, labelpad=5)
plt.ylabel("城市", fontsize=12, labelpad=5)
plt.grid(axis="both", linestyle="--", color="grey", alpha=0.3, zorder=0)

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_2.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 15：单价分布 直方图（可尝试对数坐标，或先剔除极端值）。
print("--------------------------- 单价分布-直方图 ---------------------------")
price_99 = df["unit_price"].quantile(0.99)
df_unit_price_main = df[df["unit_price"] <= price_99]
bins = 50

plt.figure(figsize=(20, 10), dpi=300)
ax = sns.histplot(data=df_unit_price_main, x="unit_price", bins=bins,
                  edgecolor="white", linewidth=0.5,
                  kde=True, stat="count", element="bars", alpha=0.9, zorder=3)  # log_scale = True

kde_line = ax.lines[0]
kde_line.set_color("green")
kde_line.set_linewidth(1)
kde_line.set_linestyle("-")
kde_line.set_zorder(5)

heights = [p.get_height() for p in ax.patches if p.get_height() > 0]
df_Q2_value = np.percentile(heights, 50).round(1)
# df_avg_value = sum(heights) / len(heights)    =>平均值
# print(df_Q2_value)
ax.axhline(y=df_Q2_value, color="crimson", linestyle="--", linewidth=2,
           label=f"中位数值：{df_Q2_value}", alpha=0.95, zorder=8)
ax.legend(loc="upper right", fontsize=18)

for p in ax.patches:
    height = p.get_height()
    if height > df_Q2_value:
        plt.text(p.get_x() + p.get_width() / 2, height + 200, f"{height}",
                 ha="center", va="center", fontsize=8)

colors = plt.cm.RdYlBu_r(np.linspace(0.1, 0.9, bins))
for i, p in enumerate(ax.patches):
    p.set_facecolor(colors[i])

plt.title("单价分布-直方图", fontsize=15, fontweight="bold", pad=12)
plt.xlabel("单价（元/m²）", fontsize=12, labelpad=5)
plt.ylabel("房源数量", fontsize=12, labelpad=5)
plt.xticks(np.linspace(df_unit_price_main["unit_price"].min(), df_unit_price_main["unit_price"].max(), 11))
plt.grid(axis="y", linestyle="-", color="grey", alpha=0.2, zorder=0)

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_3.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 16：面积 vs 总价 散点图（可限制面积范围）。
print("------------------------- 面积 vs 总价-散点图 -------------------------")
# 筛选面积 ≤300 的有效数据，排除极端大户型
df_areasqm_unitprice = df[df["area_sqm"] <= 300]
# 随机抽样 1万 条，避免点堆叠（固定随机种子，结果可复现）
df_scatter_sample = df_areasqm_unitprice.sample(n=10000, random_state=42)

plt.figure(figsize=(20, 12), dpi=150)
ax = sns.scatterplot(
    data=df_scatter_sample, x="area_sqm", y="total_price(w)", s=3, c='#2E86C1', edgecolor=None, alpha=0.9, zorder=3
)

# cbar = plt.colorbar(ax.collections[0],pad = 0.03,shrink = 0.97)
# cbar.set_label("城市分布相关颜色条")
sns.regplot(data=df_scatter_sample, x="area_sqm", y="total_price(w)",
            scatter=False, color='crimson',
            line_kws={'linestyle': '--', 'linewidth': 0.85})

plt.title("面积 vs 总价-散点图", fontsize=15, fontweight="bold", pad=12)
plt.xlabel("面积（m²）", fontsize=12, labelpad=5)
plt.ylabel("总价（万元）", fontsize=12, labelpad=5)
plt.grid(axis="y", linestyle="--", color="grey", alpha=0.3, zorder=0)

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_4.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 17：户型（室数）分布 柱状图。
print("------------------------ 户型（室数）分布-柱状图 ------------------------")
ser_3 = df["room_num"].value_counts().sort_index()
# print(ser_3)
ser_3.plot(kind="bar", figsize=(15, 7), color="#82B366", width=0.65, alpha=0.9, zorder=3)
for i, j in enumerate(ser_3.values):
    plt.text(i, j + 5, f"{j}", ha="center", va="bottom", color="black", fontsize=11)

plt.title("户型（室数）分布-柱状图", fontsize=15, fontweight="bold", pad=12)
plt.xlabel("户型室数", fontsize=12, labelpad=5)
plt.ylabel("户型房源数", fontsize=12, labelpad=5)
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", color="grey", alpha=0.3, zorder=0)

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_5.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 18：朝向分布 饼图。
print("--------------------------- 朝向分布-饼图 ---------------------------")
ser_4 = df["orientation"].value_counts().sort_index()
# print(ser_4)
labels = ser_4.index.tolist()
# print(labels)

# 由于数据量的数值差距过大，刚试了这样制作饼图视觉上根本无法辨认，故将极端的几个值合并
total_count = ser_4.sum()
# 设置临界值
threshold = 0.02
# 筛选主类别
ser_4_new = ser_4[ser_4 / total_count >= threshold]
# 计算其他类别的总量
ser_4_new_other = ser_4[ser_4 / total_count < threshold].sum()
if ser_4_new_other > 0:
    ser_4_new["其他"] = ser_4_new_other
labels_new = ser_4_new.index.tolist()
# print(ser_4_new)
# print(labels_new)

# 设置可控的随机颜色
np.random.seed(42)
cm = plt.cm.Set2
colors = cm(np.linspace(0.3, 0.8, ser_4_new.index.size))
np.random.shuffle(colors)

plt.figure(figsize=(15, 7), dpi=300)
patches, texts, autotexts = (
    plt.pie(ser_4_new, radius=1, explode=[0.05, 0, 0, 0], labels=labels_new, autopct="%.1f%%",
            pctdistance=0.8, labeldistance=1.1, rotatelabels=False,
            wedgeprops=dict(
            edgecolor="white", linewidth=0.24, width=0.35
        ),
            colors=colors,
            startangle=90, counterclock=False, shadow=True
    ))

# 通过饼图返回三元组自己手动设置所需参数
for texts in texts:
    texts.set_fontsize(15),
    texts.set_color("black")
for autotexts in autotexts:
    autotexts.set_fontsize(12),
    autotexts.set_fontweight("bold"),
    autotexts.set_color("white")
# 圆环中间添加房源总套数
total_house = ser_4_new.sum()
plt.text(
    0, 0, f"房源总套数\n\n{int(total_house)}",
    ha="center", va="center", fontsize=20, fontweight="bold", color="crimson"
)

plt.title("朝向分布-饼图", fontsize=20, fontweight="bold", pad=15)
plt.legend(title="朝向分布", title_fontsize=15, fontsize=12, loc="upper right",
           bbox_to_anchor=(0.85, 1))
plt.axis("equal")

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_6.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 19：装修程度分布 柱状图或饼图。
print("----------------------- 装修程度分布-柱状图&饼图 -----------------------")
ser_5 = df["decoration"].value_counts().sort_index()
# print(ser_5)
ser_5_new = ser_5[ser_5.index.isin(["简装", "精装"])]
ser_5_others = ser_5[~ser_5.index.isin(["简装", "精装"])].sum()
if ser_5_others > 0:
    ser_5_new["普.毛.豪"] = ser_5_others

fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(30, 12), dpi=300)
ser_5.plot(kind="bar", ax=axes[0], color="#9673A6", width=0.65, alpha=0.9, zorder=3)
for i, j in enumerate(ser_5.values):
    axes[0].text(
        i, j + ser_5.max() * 0.015, f"{j}", ha="center", va="center", fontsize=20
    )

axes[0].set_title("装修程度分布-柱状图", fontsize=30, fontweight="bold", pad=12)
axes[0].set_xlabel("装修程度", fontsize=24, labelpad=5)
axes[0].set_ylabel("房源套数", fontsize=24, labelpad=5)
axes[0].tick_params(axis="both", rotation=0, labelsize=18)
axes[0].grid(axis="y", linestyle="--", color="grey", alpha=0.3, zorder=0)

patches, texts, autotexts = (
    axes[1].pie(ser_5_new, autopct="%.1f%%", colors=np.random.rand(ser_5_new.shape[0], 3),
                labels=ser_5_new.index.tolist(), counterclock=False, startangle=90, pctdistance=0.7,
                wedgeprops=dict(edgecolor="white", linewidth=2, width=0.6))
)

for t in texts:
    t.set_fontsize(24)
for t in autotexts:
    t.set_color("white")
    t.set_fontsize(20)
    t.set_fontweight("bold")

total_house2 = ser_5_new.sum()
axes[1].text(
    0, 0, f"房源数\n\n{total_house2}", ha="center", va="center", fontsize=24, fontweight="bold", color="crimson"
)
axes[1].set_title("装修程度分布-饼图", fontsize=30, fontweight="bold", pad=12)
axes[1].legend(title="装修类别", title_fontsize=20, fontsize=18, loc="upper left",
               bbox_to_anchor=(-0.15, 1))
axes[1].axis("equal")

plt.savefig("./Data_02_Charts/Ploting_Task_7.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 20：建成年份分布 直方图。
print("------------------------- 建成年份分布-直方图 -------------------------")
plt.figure(figsize=(15, 7), dpi=300)
n, bins, patches = plt.hist(df["build_year"], bins=30, range=(1965, 2025), density=False, color="#A67C52",
                            edgecolor="black", linewidth=0.3, alpha=0.85, zorder=3,
                            rwidth=0.8, histtype="bar", orientation="vertical", align="mid")

for p in patches:
    h = p.get_height()
    if h > 0:
        plt.text(p.get_x() + p.get_width() / 2, h + 3, f"{int(h)}", ha="center", va="bottom",
                 fontsize=8, color="black")

plt.title("建成年份分布-直方图", fontsize=15, fontweight="bold", pad=12)
plt.xlabel("建成年份", fontsize=12, labelpad=5)
plt.ylabel("房源数", fontsize=12, labelpad=5),
plt.xticks(ticks=np.linspace(1965, 2025, 11))
plt.grid(axis="y", linestyle="--", linewidth=0.5, color="grey", alpha=0.3, zorder=0)
plt.tick_params(axis="both", direction="out")

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_8.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 21：各数值字段相关性 热力图。
print("------------------------ 各数值字段相关性-热力图 ------------------------")
df_corr = df.select_dtypes(include="number").corr()
mask = np.triu(np.ones_like(df_corr, dtype=bool), k=1)
df_corr[df_corr.abs() < 0.001] = 0

plt.figure(figsize=(25, 12), dpi=300)
sns.heatmap(df_corr, annot=True, cmap="RdBu_r", vmin=-1, vmax=1, mask=mask, square=False, fmt=".3f",
            linewidths=1.5, linecolor="white",
            annot_kws=dict(fontsize=15, fontweight="bold", color="black"),
            cbar_kws=dict(label="皮尔逊相关系数", shrink=0.8, pad=0.05))

plt.title("各数值字段相关性-热力图", fontsize=20, fontweight="bold", pad=12)

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_9.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()
print("*" * 100)



# 任务 22：近地铁 vs 非地铁 单价对比 箱线图。
print("--------------------- 近地铁vs非地铁 单价对比-箱线图 ---------------------")
plt.figure(figsize=(10, 8), dpi=300)
ax = sns.boxplot(data=df, x="is_metro", y="unit_price", hue="is_metro", palette=["#2E86C1", "#E74C3C"],
                 width=0.6, linewidth=0.85, linecolor="black", fliersize=0.01, legend=False)

# 在箱体上加中位数数字
medians = df.groupby("is_metro")["unit_price"].median().sort_index()
for i,j in enumerate(medians):
    ax.text(i, j, f"{int(j)}", ha="center", va="bottom", fontsize=10, fontweight="bold", color="white")

plt.title('近地铁vs非地铁 单价对比-箱线图', fontsize=15, fontweight="bold", pad=12)
plt.xlabel("房源类型", fontsize=12, labelpad=5)
plt.ylabel("单价（元/m²）", fontsize=12, labelpad=5)
plt.grid(axis="y", linestyle="--", color="grey", alpha=0.3, zorder=0)
ax.set_xticks(ticks = [0,1],labels = ["非地铁房源","近地铁房源"])

plt.tight_layout()
plt.savefig("./Data_02_Charts/Ploting_Task_10.png",
            dpi=300, bbox_inches="tight", facecolor="white")
plt.show()


