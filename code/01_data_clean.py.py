### 二手房数据分析
print("============================== 二手房数据分析 ==============================")
# 导包
import numpy as np
import pandas as pd
print("============================ Pandas 核心操作 ============================")

# 阶段一：数据加载与概览
print("============================= 数据加载与概览 =============================")
# 任务 1:加载与观察
print("------------------------------ 加载与观察 ------------------------------")
df = pd.read_csv("Data_02_Pandas_Practice_RawData.csv",low_memory = False)
# print(df.head())
# df.info()
# print(df.describe())

# 数据有多少行、多少列？
print(df.shape)

# 哪些是数值型字段、哪些是文本型字段？
df_number = df.select_dtypes(include = "number")
# print(df_number.columns.tolist())
df_object = df.select_dtypes(exclude = "number")
# print(df_object.columns.tolist())

# city 字段有哪些取值？数据真实覆盖了哪些城市？（请核对文件名带来的误导）
# print(df["city"].value_counts().sort_index().to_dict())
# print(df.groupby("city")["city"].count().sort_index().to_dict())
print("*"*100)



# 阶段二：数据清洗
print("=============================== 数据清洗 ===============================")
# 任务 2:缺失值处理
print("------------------------------ 缺失值处理 ------------------------------")
# 统计每一列的缺失值数量，找出所有存在缺失的字段。
# print(df.isnull().sum())


# 设计并实现处理方案，建议：
# neighborhood（板块）缺失 → 删除这些行；
# df = df.dropna(subset = "neighborhood")                           ### 推荐指数：⭐⭐⭐⭐⭐
# df = df[df["neighborhood"].notna()]                               ### 推荐指数：⭐⭐⭐
df.dropna(subset = "neighborhood",axis = 0,inplace = True)          ### 推荐指数：⭐
print(df.shape)
# print(df.isnull().sum().to_dict())


# bathroom_num（卫）缺失 → 用众数填充；
# decoration（装修）缺失 → 用众数填充；
"""                                                                 ### 推荐指数：⭐⭐⭐
df["bathroom_num"] = df["bathroom_num"].fillna(df["bathroom_num"].mode()[0])
df["decoration"] = df["decoration"].fillna(df["decoration"].mode()[0])
"""
"""                                                                 ### 推荐指数：⭐⭐
df.fillna({
    "bathroom_num":df["bathroom_num"].mode()[0],
    "decoration":df["decoration"].mode()[0]
},inplace = True)
"""
df = df.fillna({                                                    ### 推荐指数：⭐⭐⭐⭐⭐
    "bathroom_num":df["bathroom_num"].mode()[0],
    "decoration":df["decoration"].mode()[0]
})
# print(df.isnull().sum())


# build_year（建成年份）缺失 → 用中位数填充；
df["build_year"] = df["build_year"].fillna(df["build_year"].median())
# print(df.isnull().sum())


# orientation（朝向）缺失 → 统一归为"未知"类别；【待后续处理】
df["orientation"] = df["orientation"].fillna("未知")
# print(df.isnull().sum())


# subway_info（地铁信息）缺失量极大 → 思考它是否还适合用于分析，用则保留不用则删。
# p1_desc / p2_desc（房源信息）缺失量极大 → 同上
df = df.drop(columns = ["subway_info","p1_desc","p2_desc"])
print(df.shape)
# print(df.isnull().sum())
print("*"*100)



# 任务 3:数值异常值处理
print("----------------------------- 数值异常值处理 -----------------------------")
# 检查并处理以下异常（先定位，再决定删除或修正）：
# # build_year：是否存在未来年份（如 > 2025）或过早年份（如 < 1950）？
df_build_year_abnormal = df["build_year"][(df["build_year"] > 2025) | (df["build_year"] < 1950)]
print(df_build_year_abnormal.count())
# print((df['build_year'] > 2025).sum())
# print((df['build_year'] < 1950).sum())
# print(df_build_year_abnormal.value_counts().to_dict())
# print(df_build_year_abnormal.value_counts().shape[0])
df = df[df["build_year"].between(1950,2025)]
print(((df["build_year"] > 2025) | (df["build_year"] < 1950)).sum())
print(df.shape)


# area_sqm：是否存在过大（如 > 1000㎡）或过小（如 < 10㎡）的值？
# df_area_sqm_abnormal = df["area_sqm"][(df["area_sqm"] > 1000) | (df["area_sqm"] < 10)]
# print(df_area_sqm_abnormal.count())
print(((df["area_sqm"] > 1000) | (df["area_sqm"] < 10)).sum())
df = df[df["area_sqm"].between(10,1000)]
print(((df["area_sqm"] > 1000) | (df["area_sqm"] < 10)).sum())
print(df.shape)


# total_price(w)、unit_price：是否存在明显偏离的极端值？
# df_total_price_abnormal = df["total_price(w)"][(df["total_price(w)"] > 1000) | (df["total_price(w)"] < 10)]
# print(df_total_price_abnormal.count())
print(((df["total_price(w)"] > 1000) | (df["total_price(w)"] < 10)).sum())
df = df[df["total_price(w)"].between(10,1000)]
print(((df["total_price(w)"] > 1000) | (df["total_price(w)"] < 10)).sum())
print(df.shape)

# df_unit_price_abnormal = df["unit_price"][(df["unit_price"] > 200000) | (df["unit_price"] < 2000)]
# print(df_unit_price_abnormal.count())
print(((df["unit_price"] > 200000) | (df["unit_price"] < 2000)).sum())
df = df[df["unit_price"].between(2000,200000)]
print(((df["unit_price"] > 200000) | (df["unit_price"] < 2000)).sum())
print(df.shape)


# floor_total：是否存在 0 层？
print((df["floor_total"] <= 0).sum())
df = df[df["floor_total"] > 0]
print((df["floor_total"] <= 0).sum())
print(df.shape)


# room_num / hall_num / bathroom_num：是否存在不合理的大数值？
"""
print(df["room_num"].nunique())
print(df["room_num"].unique().tolist())
print(df["room_num"].value_counts())
"""
print(((df["room_num"] <= 0) | (df["room_num"] >= 10)).sum())
"""
print(df["hall_num"].nunique())
print(df["hall_num"].unique().tolist())
print(df["hall_num"].value_counts())
"""
print(((df["hall_num"] <= 0) | (df["hall_num"] >= 6)).sum())
"""
print(df["bathroom_num"].nunique())
print(df["bathroom_num"].unique().tolist())
print(df["bathroom_num"].value_counts())
"""
print(((df["bathroom_num"] <= 0) | (df["bathroom_num"] >= 8)).sum())

# df = df[~((df["room_num"] <= 0) | (df["room_num"] >= 10)).sum()]
# df = df[~((df["hall_num"] <= 0) | (df["room_num"] >= 10)).sum()]
# df = df[~((df["bathroom_num"] <= 0) | (df["room_num"] >= 10)).sum()]
df = df[~(
            ((df["room_num"] <= 0) | (df["room_num"] >= 10)) |
            ((df["hall_num"] <= 0) | (df["hall_num"] >= 6))  |
            ((df["bathroom_num"] <= 0) | (df["bathroom_num"] >= 8))
        )
    ]

print(((df["room_num"] <= 0) | (df["room_num"] >= 10)).sum())
print(((df["hall_num"] <= 0) | (df["hall_num"] >= 10)).sum())
print(((df["bathroom_num"] <= 0) | (df["bathroom_num"] >= 10)).sum())

print(f"bathroom_num:{df["bathroom_num"].dtype}")
df["bathroom_num"] = df["bathroom_num"].astype(int)
print(f"bathroom_num:{df["bathroom_num"].dtype}")
print(df.shape)
print("*"*100)



# 任务 4:重复值处理
print("----------------------------- 重复值处理 -----------------------------")
# 检查 house_id 是否存在重复，若有则去重，并说明去重前后数据量变化。
print(df["house_id"].duplicated().sum())
df = df.drop_duplicates(subset = "house_id",keep = "first")
print(df["house_id"].duplicated().sum())
print(df.shape)
print("*"*100)



# 任务 5:分类字段规整
print("----------------------------- 分类字段规整 -----------------------------")
# 检查 orientation、floor_level、decoration 中是否混入"未知"或空值，统一处理方式并说明。
print(df["orientation"].nunique())
print(df["orientation"].unique().tolist())
print((df["orientation"] == "未知").sum())
print(df["orientation"].isna().sum())
df = df[df["orientation"] != "未知"]
print((df["orientation"] == "未知").sum())

print(df["floor_level"].nunique())
print(df["floor_level"].unique().tolist())
print((df["floor_level"] == "未知").sum())
print(df["floor_level"].isna().sum())
df = df[df["floor_level"] != "未知"]
print((df["floor_level"] == "未知").sum())

print(df["decoration"].nunique())
print(df["decoration"].unique().tolist())
print((df["decoration"] == "未知").sum())
print(df["decoration"].isna().sum())
print(df.shape)
print("*"*100)



# 任务 6:标签解析
print("----------------------------- 标签解析 -----------------------------")
# tags 字段是 JSON 数组字符串（形如 ["满五年","近地铁"]），请解析成 Python 列表，方便后续统计"近地铁""满五年"等标签。
print(df["tags"].dtype)
import json
def parse_tags(x):
    try:
        return json.loads(x)
    except:
        return list()
"""
### 1、先填充空值，再解析
    # fillna('[]')会先把所有空值（NaN）替换成字符串 "'[]'"（空的 JSON 数组格式）.
    # 空值直接传给'json.loads'一定会报错，先填充成标准的空数组字符串，解析后就是空列表，属于"第二层容错",
      和函数里的'try-except'形成双重保险，几乎不会出现解析失败的情况。
### 2、不覆盖原列，新建列保存结果
    # 不直接修改原来的"tags"列，新建"tag_list"列存解析后的列表；原始数据完整保留，后续出问题可以随时回溯核对。
"""
df["tags_list"] = df["tags"].fillna("[]").apply(parse_tags)
# print(df["tags_list"].head())
print(df["tags_list"].dtype)
print(df.shape)
print("*"*100)



# 阶段三：数据转换
print("============================= 数据转换 =============================")
# 任务 7:派生字段
print("----------------------------- 派生字段 -----------------------------")
# 新增「楼龄」字段：楼龄 = 当前年份 - build_year（当前年份可用 2025，或写成可调整的变量）。
# （可选）将面积分箱，例如 <70、70-90、90-120、120-150、>150。
current_year = 2026
df["building_age"] = current_year - df["build_year"]
df["building_age"] = df["building_age"].astype(int)
print(df["building_age"].dtype)
print(df["building_age"].head().tolist())
print(df.shape)

bins = [0,70,90,120,150,np.inf]       # 此处的“float("inf")”是无f穷大的意思，但在此场合用不上只是展示
labels = ["70m²以下","70~90m²","90~120m²","120~150m²","150m²以上"]
df["area_sqm_level"] = pd.cut(x = df["area_sqm"],bins = bins,labels = labels,right = False)     # right:左闭右开
# df.info()
print(df["area_sqm_level"].dtype)
print(df[["area_sqm","area_sqm_level"]].head())
print(df.shape)
print("*"*100)



# 任务 8:城市房价概览
print("----------------------------- 城市房价概览 -----------------------------")
# 按 city 分组，统计各城市的：房源数、平均单价、平均总价、平均面积，并按房源数降序排序。
# print(df.columns.tolist())
df_city_groupby = df.groupby("city").agg(
    房源数 = ("house_id","count"),
    平均单价 = ("unit_price","mean"),
    平均总价 = ("total_price(w)","mean"),
    平均面积 = ("area_sqm","mean")
).round(2).sort_values(by = "房源数",ascending = False)
# df_city_groupby = df_city_groupby.sort_values(by = "房源数",ascending = False)
print(df_city_groupby)
print("*"*100)



# 阶段四：数据分析
print("============================= 数据分析 =============================")
# 任务 9:整体分布
print("----------------------------- 整体分布 -----------------------------")
# 对 unit_price、total_price(w)、area_sqm 计算描述性统计（均值 / 中位数 / 标准差 / 四分位数），观察分布形态。
print(df[["unit_price","total_price(w)","area_sqm"]].describe().round(2))
print("*"*100)



# 任务 10:户型分析
print("----------------------------- 户型分析 -----------------------------")
# 按 room_num 分组，统计各户型的套数、平均单价、平均面积、平均总价，回答：哪种户型最主流？哪种户型单价最高？
# print(df["room_num"].nunique())
# print(df["room_num"].unique().tolist())
# print(df["room_num"].value_counts())
df_room_num_groupby = df.groupby("room_num").agg(
    户型套数 = ("house_id","count"),
    平均单价 = ("unit_price","mean"),
    平均面积 = ("area_sqm","mean"),
    平均总价 = ("total_price(w)","mean")
).round(2)
print(df_room_num_groupby)
"""
由上可知：主流户型是2室（16万套左右）和3室（13.5万套左右）；
        且1居室平均面积最小（50.37m²）但单价并不低（约3.21万左右）,而总价也不是很高（约160万左右），说明小户型单位面积更贵、总价更低。
"""
print("*"*100)



# 任务 11：地铁影响
print("----------------------------- 地铁影响 -----------------------------")
# 利用 tags 中的"近地铁"标签，对比"近地铁"与"非地铁"房源的单价、总价差异。
print(df.shape)
print(df[["tags","tags_list"]].dtypes)
# “列表推导式” 写法
# df["is_metro"] = [1 if "近地铁" in i else 0 for i in df["tags_list"]]
# “lambda + apply”
# df["is_metro"] = df["tags_list"].apply(lambda x: 1 if "近地铁" in x else 0)

# 自定义 def + apply
def is_metro(x):
    return 1 if "近地铁" in x else 0           # 三元表达式："值1 if 条件 else 值2"
    # if "近地铁" in x:
    #     return 1
    # else:
    #     return 0
df["is_metro"] = df["tags_list"].apply(is_metro)
df_is_metro_groupby = df.groupby("is_metro").agg(
    房源套数 = ("house_id","count"),
    房源单价 = ("unit_price","mean"),
    房源总价 = ("total_price(w)","mean")
).round(2)
df_is_metro_groupby.index = np.where(df_is_metro_groupby.index == 0,"非地铁房源","近地铁房源")
print(df_is_metro_groupby)
print("is_metro:",df["is_metro"].dtype)
"""
由上可知：近地铁的房源无论是数量还是单价、总价，都远远高于无地铁（非地铁房源），说明交通交通便利极大的影响着房屋走向。
"""
print(df.shape)
print("*"*100)



# 任务 12:装修影响
print("----------------------------- 装修影响 -----------------------------")
# 按 decoration 分组，对比不同装修程度的平均单价。
# df_decoration_groupby = df.groupby("decoration")["unit_price"].mean()
df_decoration_groupby = df.groupby("decoration").agg(
    房源套数 = ("house_id","count"),
    平均单价 = ("unit_price","mean")
).round(2).sort_values(by = "平均单价",ascending = False)
print(df_decoration_groupby)
"""
由上可知：对我等普通人来说，除两极端的豪装和毛胚，装修越好，房源越多；且只能看到的就是装修越好，平均单价越高
"""



# 保存清洗后的数据
df.to_csv("Data_02_Pandas_Practice_CleanData.csv",index = False,encoding = "utf-8")


