# -*- coding: utf-8 -*-
"""
第一步：离线清洗与翻译 ECOTOX 数据
读取原始 Excel，将列名和关键字段翻译为中文，保存为干净的 CSV
"""
import pandas as pd
import numpy as np

print("=" * 60)
print("📂 正在读取原始数据...")
print("=" * 60)

df = pd.read_excel("ECOTOX-Aquatic-Export_20260710_101625.xlsx")
print(f"✅ 读取成功！共 {len(df)} 行，{len(df.columns)} 列")

# ===== 1. 列名翻译 =====
print("\n📝 正在翻译列名...")

COLUMN_CN = {
    "CAS Number": "CAS号",
    "Chemical Name": "化学物质名称",
    "Chemical Grade": "化学纯度等级",
    "Chemical Analysis": "化学分析类型",
    "Chemical Purity Mean Op": "平均纯度运算符",
    "Chemical Purity Mean(%)": "平均纯度",
    "Chemical Purity Min Op": "最小纯度运算符",
    "Chemical Purity Min(%)": "最小纯度",
    "Chemical Purity Max Op": "最大纯度运算符",
    "Chemical Purity Max(%)": "最大纯度",
    "Species Scientific Name": "物种拉丁名",
    "Species Common Name": "物种常用名",
    "Species Group": "物种分组",
    "Organism Lifestage": "生命阶段",
    "Organism Age Mean Op": "平均年龄运算符",
    "Organism Age Mean": "平均年龄",
    "Organism Age Min Op": "最小年龄运算符",
    "Organism Age Min": "最小年龄",
    "Organism Age Max Op": "最大年龄运算符",
    "Organism Age Max": "最大年龄",
    "Age Units": "年龄单位",
    "Exposure Type": "暴露类型",
    "Media Type": "介质类型",
    "Test Location": "测试地点",
    "Number of Doses": "剂量数量",
    "Conc 1 Type (Standardized)": "浓度1类型",
    "Conc 1 Mean Op (Standardized)": "浓度1均值运算符",
    "Conc 1 Mean (Standardized)": "浓度1均值",
    "Conc 1 Min Op (Standardized)": "浓度1最小值运算符",
    "Conc Min 1 (Standardized)": "浓度1最小值",
    "Conc 1 Max Op (Standardized)": "浓度1最大值运算符",
    "Conc 1 Max (Standardized)": "浓度1最大值",
    "Conc 1 Units (Standardized)": "浓度1单位",
    "Conc 2 Type (Standardized)": "浓度2类型",
    "Conc 2 Mean Op (Standardized)": "浓度2均值运算符",
    "Conc 2 Mean (Standardized)": "浓度2均值",
    "Conc 2 Min Op (Standardized)": "浓度2最小值运算符",
    "Conc Min 2 (Standardized)": "浓度2最小值",
    "Conc 2 Max Op (Standardized)": "浓度2最大值运算符",
    "Conc 2 Max (Standardized)": "浓度2最大值",
    "Conc 2 Units (Standardized)": "浓度2单位",
    "Conc 3 Type (Standardized)": "浓度3类型",
    "Conc 3 Mean Op (Standardized)": "浓度3均值运算符",
    "Conc 3 Mean (Standardized)": "浓度3均值",
    "Conc 3 Min Op (Standardized)": "浓度3最小值运算符",
    "Conc Min 3 (Standardized)": "浓度3最小值",
    "Conc 3 Max Op (Standardized)": "浓度3最大值运算符",
    "Conc 3 Max (Standardized)": "浓度3最大值",
    "Conc 3 Units (Standardized)": "浓度3单位",
    "Effect": "效应类型",
    "Effect Measurement": "效应测量指标",
    "Endpoint": "终点指标",
    "Response Site": "响应部位",
    "Observed Duration Mean Op (Days)": "观察时长均值运算符",
    "Observed Duration Mean (Days)": "观察时长均值",
    "Observed Duration Min Op (Days)": "观察时长最小值运算符",
    "Observed Duration Min (Days)": "观察时长最小值",
    "Observed Duration Max Op (Days)": "观察时长最大值运算符",
    "Observed Duration Max (Days)": "观察时长最大值",
    "Observed Duration Units (Days)": "观察时长单位",
    "BCF 1 Value Op": "BCF1值运算符",
    "BCF 1 Value": "BCF1值",
    "BCF 1 Min Op": "BCF1最小值运算符",
    "BCF 1 Min": "BCF1最小值",
    "BCF 1 Max Op": "BCF1最大值运算符",
    "BCF 1 Max": "BCF1最大值",
    "BCF 1 Unit": "BCF1单位",
    "BCF 2 Value Op": "BCF2值运算符",
    "BCF 2 Value": "BCF2值",
    "BCF 2 Min Op": "BCF2最小值运算符",
    "BCF 2 Min": "BCF2最小值",
    "BCF 2 Max Op": "BCF2最大值运算符",
    "BCF 2 Max": "BCF2最大值",
    "BCF 2 Unit": "BCF2单位",
    "BCF 3 Value Op": "BCF3值运算符",
    "BCF 3 Value": "BCF3值",
    "BCF 3 Min Op": "BCF3最小值运算符",
    "BCF 3 Min": "BCF3最小值",
    "BCF 3 Max Op": "BCF3最大值运算符",
    "BCF 3 Max": "BCF3最大值",
    "BCF 3 Unit": "BCF3单位",
    "Author": "作者",
    "Reference Number": "参考文献编号",
    "Title": "文献标题",
    "Source": "来源",
    "Publication Year": "出版年份",
    "Citation": "引用信息"
}

# 重命名列
df = df.rename(columns=COLUMN_CN)
print(f"✅ 已翻译 {len(COLUMN_CN)} 个列名")

# ===== 2. 翻译关键字段的值 =====
print("\n📝 正在翻译数据字段...")

# 2.1 物种分组翻译
GROUP_MAP = {
    "Algae": "藻类",
    "Algae; Standard Test Species": "藻类(标准测试物种)",
    "Crustaceans": "甲壳类",
    "Crustaceans; Standard Test Species": "甲壳类(标准测试物种)",
    "Crustaceans; Standard Test Species; U.S. Invasive Species": "甲壳类(标准测试物种/入侵物种)",
    "Crustaceans; U.S. Invasive Species": "甲壳类(美国入侵物种)",
    "Fish": "鱼类",
    "Fish; Standard Test Species": "鱼类(标准测试物种)",
    "Fish; Standard Test Species; U.S. Threatened and Endangered Species": "鱼类(标准测试物种/濒危物种)",
    "Fish; U.S. Invasive Species": "鱼类(美国入侵物种)",
    "Fish; U.S. Threatened and Endangered Species": "鱼类(美国濒危物种)",
    "Other Invertebrates": "其他无脊椎动物",
    "Other Invertebrates; Standard Test Species": "其他无脊椎动物(标准测试物种)"
}
if "物种分组" in df.columns:
    df["物种分组"] = df["物种分组"].map(GROUP_MAP).fillna(df["物种分组"])
    print("  ✅ 物种分组 已翻译")

# 2.2 效应类型翻译
EFFECT_MAP = {
    "Accumulation": "蓄积",
    "Avoidance": "回避行为",
    "Behavior": "行为",
    "Biochemistry": "生物化学",
    "Cell(s)": "细胞效应",
    "Development": "发育",
    "Ecosystem process": "生态系统过程",
    "Enzyme(s)": "酶活性",
    "Feeding behavior": "摄食行为",
    "Genetics": "遗传",
    "Growth": "生长",
    "Histology": "组织学",
    "Hormone(s)": "激素",
    "Immunological": "免疫",
    "Injury": "损伤",
    "Intoxication": "中毒",
    "Morphology": "形态",
    "Mortality": "死亡率",
    "Multiple": "多重效应",
    "Physiology": "生理",
    "Population": "种群",
    "Reproduction": "繁殖",
    "Unspecified": "未指定"
}
if "效应类型" in df.columns:
    df["效应类型"] = df["效应类型"].map(EFFECT_MAP).fillna(df["效应类型"])
    print("  ✅ 效应类型 已翻译")

# 2.3 终点指标翻译
ENDPOINT_MAP = {
    "NOEC": "无观察效应浓度(NOEC)",
    "LOEC": "最低观察效应浓度(LOEC)",
    "EC50": "半数效应浓度(EC50)",
    "LC50": "半数致死浓度(LC50)",
    "NOEL": "无观察效应水平(NOEL)",
    "EC10": "10%效应浓度(EC10)",
    "LOEL": "最低观察效应水平(LOEL)",
    "BCF": "生物富集因子(BCF)",
    "NR-ZERO": "无响应-零",
    "IC50": "半数抑制浓度(IC50)",
    "EC25": "25%效应浓度(EC25)",
    "EC100": "100%效应浓度(EC100)",
    "LC10": "10%致死浓度(LC10)",
    "NR-LETH": "无响应-致死",
    "MATC": "最大允许毒性浓度(MATC)",
    "EC90": "90%效应浓度(EC90)",
    "IC10": "10%抑制浓度(IC10)",
    "LC90": "90%致死浓度(LC90)",
    "LC01": "1%致死浓度(LC01)",
    "BAF": "生物蓄积因子(BAF)",
    "BCFD": "生物富集因子-干重(BCFD)",
    "EC0": "0%效应浓度(EC0)",
    "EC01": "0.1%效应浓度(EC01)",
    "EC05": "0.5%效应浓度(EC05)",
    "EC20": "20%效应浓度(EC20)",
    "IC25": "25%抑制浓度(IC25)",
    "LC100": "100%致死浓度(LC100)",
    "LC25": "25%致死浓度(LC25)",
    "LD50": "半数致死剂量(LD50)",
    "LOAEC": "最低观察不良效应浓度(LOAEC)",
    "NOAEC": "无观察不良效应浓度(NOAEC)",
    "NR": "无响应",
    "NR-INF": "无响应-无限",
    "TL50": "半数耐受极限(TL50)",
    "TLm": "半数耐受极限(TLm)"
}
if "终点指标" in df.columns:
    df["终点指标"] = df["终点指标"].map(ENDPOINT_MAP).fillna(df["终点指标"])
    print("  ✅ 终点指标 已翻译")

# 2.4 暴露类型翻译
EXPOSURE_MAP = {
    "Static": "静态暴露",
    "Flow-through": "流水式暴露",
    "Renewal": "换水式暴露",
    "Aquatic, unspecified": "水生暴露(未指定)",
    "Direct application": "直接施用",
    "Food": "食物暴露",
    "In Vitro": "体外暴露",
    "Intraperitoneal": "腹腔注射",
    "Leaching ": "淋溶暴露",
    "Lentic ": "静水暴露",
    "Lotic ": "流水暴露",
    "Pulse": "脉冲暴露",
    "Tidal": "潮汐暴露"
}
if "暴露类型" in df.columns:
    df["暴露类型"] = df["暴露类型"].map(EXPOSURE_MAP).fillna(df["暴露类型"])
    print("  ✅ 暴露类型 已翻译")

# 2.5 介质类型翻译
MEDIA_MAP = {
    "Fresh water": "淡水",
    "Salt water": "盐水",
    "Culture": "培养液",
    "Not coded": "未编码"
}
if "介质类型" in df.columns:
    df["介质类型"] = df["介质类型"].map(MEDIA_MAP).fillna(df["介质类型"])
    print("  ✅ 介质类型 已翻译")

# 2.6 测试地点翻译
LOCATION_MAP = {
    "Lab": "实验室",
    "Field natural": "野外(自然)",
    "Field artificial": "野外(人工)",
    "Field undeterminable": "野外(未确定)",
    "Not reported": "未报告"
}
if "测试地点" in df.columns:
    df["测试地点"] = df["测试地点"].map(LOCATION_MAP).fillna(df["测试地点"])
    print("  ✅ 测试地点 已翻译")

# 2.7 化学分析类型翻译
ANALYSIS_MAP = {
    "Measured": "实测",
    "Unmeasured": "未测量",
    "Not reported": "未报告"
}
if "化学分析类型" in df.columns:
    df["化学分析类型"] = df["化学分析类型"].map(ANALYSIS_MAP).fillna(df["化学分析类型"])
    print("  ✅ 化学分析类型 已翻译")

# 2.8 生命阶段翻译（基础词汇）
LIFESTAGE_WORDS = {
    "Adult": "成体",
    "Juvenile": "幼体",
    "Larva": "幼虫",
    "Embryo": "胚胎",
    "Nymph": "若虫",
    "Fry": "鱼苗",
    "Spawn": "产卵期",
    "Egg": "卵",
    "Fingerling": "幼鱼",
    "Alevin": "仔鱼",
    "Parr": "幼鲑",
    "Smolt": "降海鲑",
    "Not reported": "未报告",
    "Multiple": "多个阶段",
    "Early life stage": "早期生命阶段"
}

def translate_lifestage(text):
    """翻译生命阶段文本"""
    if pd.isna(text):
        return text
    # 按分号分割，逐词翻译
    parts = str(text).split("; ")
    translated = []
    for part in parts:
        part = part.strip()
        if part in LIFESTAGE_WORDS:
            translated.append(LIFESTAGE_WORDS[part])
        else:
            translated.append(part)
    return "; ".join(translated)

if "生命阶段" in df.columns:
    df["生命阶段"] = df["生命阶段"].apply(translate_lifestage)
    print("  ✅ 生命阶段 已翻译")

# 2.9 物种常用名翻译（基础词汇）
SPECIES_WORDS = {
    "Haptophyte": "定鞭金藻",
    "Green Algae": "绿藻",
    "Diatom": "硅藻",
    "Algae": "藻类",
    "Pennate Diatom": "羽纹硅藻",
    "Cyanobacteria": "蓝细菌",
    "Blue-Green Algae": "蓝绿藻",
    "Green Flagellate": "绿色鞭毛藻",
    "Chrysophyte": "金藻",
    "Bearded Stonewort": "有须轮藻",
    "Flagellate Euglenoid": "鞭毛裸藻",
    "Diatom Division": "硅藻门",
    "Diatom Class": "硅藻纲",
    "Blue-green Algae": "蓝绿藻",
    "Green Algae Division": "绿藻门",
    "Red Algae": "红藻",
    "Microalgae": "微藻",
    "Cryptomonad": "隐藻",
    "Prasinophyte": "绿枝藻",
    "Marine Microalga": "海洋微藻",
    "Fish": "鱼类",
    "Crustacean": "甲壳类",
    "Daphnid": "水蚤",
    "Amphipod": "端足类",
    "Copepod": "桡足类",
    "Ostracod": "介形类",
    "Decapod": "十足类",
    "Mysid": "糠虾",
    "Isopod": "等足类",
    "Rotifer": "轮虫",
    "Annelid": "环节动物",
    "Mollusk": "软体动物",
    "Snail": "蜗牛",
    "Clam": "蛤",
    "Mussel": "贻贝",
    "Oyster": "牡蛎",
    "Insect": "昆虫",
    "Midge": "摇蚊",
    "Mosquito": "蚊子",
    "Mayfly": "蜉蝣",
    "Caddisfly": "石蛾",
    "Stonefly": "石蝇",
    "Dragonfly": "蜻蜓",
    "Damselfly": "豆娘",
    "Amphibian": "两栖动物",
    "Frog": "青蛙",
    "Toad": "蟾蜍",
    "Salamander": "蝾螈",
    "Tadpole": "蝌蚪",
    "Plant": "植物",
    "Vascular Plant": "维管植物",
    "Macrophyte": "大型植物",
    "Duckweed": "浮萍",
    "Not reported": "未报告"
}

def translate_species(text):
    """翻译物种常用名"""
    if pd.isna(text):
        return text
    text = str(text).strip()
    if text in SPECIES_WORDS:
        return SPECIES_WORDS[text]
    return text

if "物种常用名" in df.columns:
    df["物种常用名"] = df["物种常用名"].apply(translate_species)
    print("  ✅ 物种常用名 已翻译")

# ===== 3. 保存为CSV =====
print("\n" + "=" * 60)
print("💾 正在保存为中文CSV文件...")
print("=" * 60)

output_file = "ecotox_chinese_clean.csv"
df.to_csv(output_file, index=False, encoding="utf-8-sig")
print(f"✅ 保存成功！文件: {output_file}")
print(f"📊 共 {len(df)} 行，{len(df.columns)} 列")
print("\n🎉 数据清洗与翻译完成！")
