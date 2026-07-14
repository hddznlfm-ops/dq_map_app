#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
京津冀农药残留水体采样方案 - PPT生成脚本
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# 颜色
CP = RGBColor(0x1A,0x52,0x76)  # 深蓝
CS = RGBColor(0x2E,0x86,0xC1)  # 中蓝
CA = RGBColor(0x27,0xAE,0x60)  # 绿
CW = RGBColor(0xE7,0x4C,0x3C)  # 红
CO = RGBColor(0xE6,0x7E,0x22)  # 橙
LB = RGBColor(0xEB,0xF5,0xFB)  # 浅蓝
WH = RGBColor(0xFF,0xFF,0xFF)
DK = RGBColor(0x2C,0x3E,0x50)
GY = RGBColor(0x7F,0x8C,0x8D)
LG = RGBColor(0xEC,0xF0,0xF1)
LBL = RGBColor(0xAE,0xD6,0xF1)
DBL = RGBColor(0x85,0xC1,0xE9)
TBL = RGBColor(0xD6,0xEA,0xF8)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

def bg(sl, c=WH):
    f = sl.background.fill; f.solid(); f.fore_color.rgb = c

def rect(sl, l, t, w, h, c):
    s = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, l, t, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = c; s.line.fill.background()
    return s

def tb(sl, l, t, w, h, txt, sz=18, c=DK, b=False, a=PP_ALIGN.LEFT):
    bx = sl.shapes.add_textbox(l, t, w, h)
    bx.text_frame.word_wrap = True
    p = bx.text_frame.paragraphs[0]; p.text = txt
    p.font.size = Pt(sz); p.font.color.rgb = c; p.font.bold = b
    p.font.name = "微软雅黑"; p.alignment = a
    return bx

def bul(sl, l, t, w, h, items, sz=16, c=DK):
    bx = sl.shapes.add_textbox(l, t, w, h)
    tf = bx.text_frame; tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.text = item; p.font.size = Pt(sz); p.font.color.rgb = c
        p.font.name = "微软雅黑"; p.space_after = Pt(sz*0.6)

def hdr(sl, title, sub=""):
    rect(sl, Inches(0),Inches(0),Inches(13.333),Inches(1.2),CP)
    tb(sl, Inches(0.6),Inches(0.15),Inches(12),Inches(0.7),title,32,WH,True)
    if sub: tb(sl, Inches(0.6),Inches(0.75),Inches(12),Inches(0.4),sub,16,LBL)
    rect(sl, Inches(0),Inches(1.2),Inches(13.333),Inches(0.05),CS)

def ftr(sl, n):
    rect(sl, Inches(0),Inches(7.2),Inches(13.333),Inches(0.3),LG)
    tb(sl, Inches(0.5),Inches(7.2),Inches(8),Inches(0.3),
       "京津冀农药残留水体采样方案 | 农药基准与毒理学研究",10,GY)
    tb(sl, Inches(11),Inches(7.2),Inches(2),Inches(0.3),n,10,GY,False,PP_ALIGN.RIGHT)

def card(sl, l, t, w, h, title, content, tc=CP, bgc=LB):
    rect(sl, l, t, w, h, bgc)
    rect(sl, l, t, Inches(0.08), h, tc)
    tb(sl, l+Inches(0.25), t+Inches(0.1), w-Inches(0.4), Inches(0.4), title, 16, tc, True)
    tb(sl, l+Inches(0.25), t+Inches(0.5), w-Inches(0.4), h-Inches(0.6), content, 13, DK)

def mktbl(sl, l, t, w, h, data, cws):
    tbl = sl.shapes.add_table(len(data), len(data[0]), l, t, w, h).table
    for i, cw in enumerate(cws): tbl.columns[i].width = cw
    for ri, row in enumerate(data):
        for ci, txt in enumerate(row):
            cell = tbl.cell(ri, ci); cell.text = txt
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(10); p.font.name = "微软雅黑"
                p.alignment = PP_ALIGN.CENTER
                if ri==0: p.font.bold = True; p.font.color.rgb = WH
            if ri==0: cell.fill.solid(); cell.fill.fore_color.rgb = CP
            elif ri%2==0: cell.fill.solid(); cell.fill.fore_color.rgb = TBL

# ============ Slide 1: 封面 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
rect(sl, Inches(0),Inches(0),Inches(13.333),Inches(3.5),CP)
rect(sl, Inches(0),Inches(3.5),Inches(13.333),Inches(0.08),CS)
tb(sl, Inches(0.8),Inches(0.8),Inches(11),Inches(1.0),
   "京津冀地区农药残留水体采样方案",40,WH,True)
tb(sl, Inches(0.8),Inches(1.9),Inches(11),Inches(0.6),
   "——基于农药基准与毒理学研究方向的采样规划",22,LBL)
tb(sl, Inches(0.8),Inches(2.7),Inches(11),Inches(0.5),
   "研究方向：农药水质基准 · 水生毒理学 · 生态风险评估",16,DBL)
tb(sl, Inches(0.8),Inches(4.2),Inches(5),Inches(0.4),
   "采样时间：2026年7-8月（夏季灌溉高峰期）",16,DK,True)
tb(sl, Inches(0.8),Inches(4.7),Inches(5),Inches(0.4),
   "覆盖区域：北京市 · 天津市 · 河北省（京津冀地区）",16,DK)
tb(sl, Inches(0.8),Inches(5.2),Inches(5),Inches(0.4),
   "水系分布：北运河 · 大清河 · 永定河 · 北京市公园水体",16,DK)
rect(sl, Inches(9.5),Inches(4.0),Inches(3.5),Inches(3.0),LB)
tb(sl, Inches(9.7),Inches(4.2),Inches(3.1),Inches(0.4),"核心提示",16,CW,True)
tb(sl, Inches(9.7),Inches(4.7),Inches(3.1),Inches(2.2),
   "农药残留检出概率：\n灌溉区 > 河流干流 > 水库\n\n建议优先关注灌溉回水区\n及农业面源汇入点",13,DK)

# ============ Slide 2: 目录 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "目  录", "CONTENTS")
bul(sl, Inches(1.5),Inches(1.8),Inches(10),Inches(5.0),[
    "一、研究背景与科学问题",
    "二、采样策略与点位筛选原则",
    "三、推荐采样点位（重点优先）",
    "四、备选采样点位（补充参考）",
    "五、采样容器与样品保存要求",
    "六、采样体积与瓶子数量核算",
    "七、现场采样操作规程",
    "八、质量保证与质量控制（QA/QC）",
    "九、预期成果与后续研究建议",
],20); ftr(sl,"2 / 15")

# ============ Slide 3: 研究背景 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "一、研究背景与科学问题", "Research Background & Scientific Questions")
card(sl, Inches(0.5),Inches(1.6),Inches(6.0),Inches(2.5),
     "研究大方向",
     "农药水质基准（Water Quality Criteria, WQC）与水生毒理学研究\n\n"
     "基于ECOTOX数据库已有阿特拉津等农药的毒性数据积累\n"
     "需结合京津冀本地水体实际污染特征开展针对性采样\n"
     "为推导区域化农药水质基准提供现场数据支撑")
card(sl, Inches(0.5),Inches(4.3),Inches(6.0),Inches(2.5),
     "核心科学问题",
     "1. 京津冀典型灌溉区水体中农药残留的种类与浓度水平如何？\n"
     "2. 农药残留时空分布特征与灌溉活动的关系？\n"
     "3. 实测浓度与ECOTOX毒性数据的比对及生态风险评估？\n"
     "4. 现有水质基准对京津冀区域的适用性评价？")
card(sl, Inches(6.8),Inches(1.6),Inches(6.0),Inches(2.5),
     "为什么优先选择灌溉区？",
     "农药使用特征：\n"
     "灌溉区是农药施用的主要区域，面源输入显著\n"
     "夏季（7-8月）为灌溉高峰期，也是农药施用旺季\n"
     "灌溉回水携带农药残留汇入河流，形成污染脉冲\n\n"
     "检出概率预估：\n"
     "灌溉区排水渠/回水区：检出率 > 80%\n"
     "受纳河流（下游段）：检出率 50-70%\n"
     "水库/水源地：检出率 < 20%")
card(sl, Inches(6.8),Inches(4.3),Inches(6.0),Inches(2.5),
     "已有研究基础",
     "ECOTOX水生毒性数据库已爬取阿特拉津数据\n"
     "已完成数据清洗、翻译与交互式可视化看板\n"
     "熟悉农药毒性终点指标（LC50, EC50, NOEC等）\n"
     "具备农药对鱼类、甲壳类、藻类等毒性数据基础\n\n"
     "本次采样将填补：京津冀区域农药现场浓度数据的空白")
ftr(sl,"3 / 15")

# ============ Slide 4: 采样策略 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "二、采样策略与点位筛选原则", "Sampling Strategy & Site Selection Criteria")
card(sl, Inches(0.5),Inches(1.6),Inches(4.0),Inches(2.8),
     "原则一：农业面源优先",
     "优先选择：\n"
     "流经农田灌溉区的河段\n"
     "灌溉退水/回水汇入点\n"
     "农业排灌站附近\n"
     "大型灌区下游控制断面\n\n"
     "代表水系：大清河、永定河中下游")
card(sl, Inches(4.7),Inches(1.6),Inches(4.0),Inches(2.8),
     "原则二：梯度布点",
     "沿污染梯度设置断面：\n"
     "上游对照点（水库/源头）\n"
     "农业区入口断面\n"
     "农业区出口/汇入断面\n"
     "下游稀释断面\n\n"
     "便于分析农药的衰减与迁移规律")
card(sl, Inches(8.9),Inches(1.6),Inches(4.0),Inches(2.8),
     "原则三：兼顾对比",
     "设置对照点位：\n"
     "密云水库/怀柔水库（水源对照）\n"
     "城市公园水体（城市面源对照）\n"
     "入省界断面（背景值）\n"
     "出省界断面（累积效应）\n\n"
     "形成源头-农业区-城市-下游完整梯度")
card(sl, Inches(0.5),Inches(4.7),Inches(6.0),Inches(2.2),
     "不建议重点采样的点位",
     "密云水库、怀柔水库库区：作为水源保护地，农药检出概率极低\n"
     "北京市公园水体（GY系列）：城市景观水，农药直接输入少\n"
     "永定河上游（官厅水库以上）：山区来水，农业活动少\n"
     "海河干流（天津市区段）：以城市径流为主，农药非主要污染物",
     CW)
card(sl, Inches(6.8),Inches(4.7),Inches(6.0),Inches(2.2),
     "推荐重点关注的农药类型",
     "基于华北地区种植结构，重点关注：\n"
     "除草剂：阿特拉津（Atrazine）、乙草胺、丁草胺、2,4-D\n"
     "杀虫剂：毒死蜱、吡虫啉、高效氯氟氰菊酯\n"
     "杀菌剂：多菌灵、戊唑醇、嘧菌酯\n\n"
     "建议检测：有机磷类 + 三嗪类 + 拟除虫菊酯类 + 新烟碱类",
     CA)
ftr(sl,"4 / 15")

# ============ Slide 5: 推荐点位 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "三、推荐采样点位（重点优先）", "Priority Sampling Sites - Tier 1")
card(sl, Inches(0.3),Inches(1.5),Inches(4.2),Inches(5.3),
     "大清河水系（最高优先）-- 农业灌溉核心区",
     "推荐点位（按优先级排序）：\n\n"
     "1. DQ5 猪龙河特大桥 ***\n"
     "   流经保定农田灌区，农业面源典型\n\n"
     "2. DQ4 思乡桥国控 ***\n"
     "   唐河下游农业汇入区\n\n"
     "3. DQ3 唐河特大桥 ***\n"
     "   灌溉回水主要受纳水体\n\n"
     "4. DQ6 烧车淀 ***\n"
     "   白洋淀入淀口，农业汇水区\n\n"
     "5. DQ7 圈头国控 **\n"
     "   白洋淀淀区，农业面源累积\n\n"
     "6. DQ8 采蒲台国控 **\n"
     "   白洋淀出淀口，汇水区出口\n\n"
     "7. DQ1 新盖房水文站 **\n"
     "   大清河上游来水对照\n\n"
     "8. DQ2 安州国控 **\n"
     "   府河入淀口，保定市农业排水",
     CW)
card(sl, Inches(4.7),Inches(1.5),Inches(4.2),Inches(5.3),
     "北运河水系（高优先）-- 京津冀农业密集区",
     "推荐点位（按优先级排序）：\n\n"
     "1. BY5 马头小学 ***\n"
     "   北运河农业区典型断面\n\n"
     "2. BY6 安运码头 ***\n"
     "   灌溉回水汇入点\n\n"
     "3. BY7 徐官屯闸省控 ***\n"
     "   农业排水控制断面\n\n"
     "4. BY4 新八里桥国控 **\n"
     "   通州农业区下游\n\n"
     "5. BY3 沙窝村省控 **\n"
     "   农业区汇入前断面\n\n"
     "6. BY13 辛庄桥 **\n"
     "   温榆河农业段\n\n"
     "7. BY21 大套桥国控 **\n"
     "   潮白河下游农业区\n\n"
     "8. BY22 七里海水库出库 *\n"
     "   湿地净化后出流对比",
     CO)
card(sl, Inches(9.1),Inches(1.5),Inches(4.0),Inches(5.3),
     "永定河水系（中高优先）-- 上游农业+下游城市",
     "推荐点位（按优先级排序）：\n\n"
     "1. YD7 甄营村 ***\n"
     "   永定河泛区农业典型\n\n"
     "2. YD8 屈家店 ***\n"
     "   永定新河农业排水控制\n\n"
     "3. YD5 南大荒桥国控 **\n"
     "   永定河平原农业段\n\n"
     "4. YD6 大兴永定河桥国控 **\n"
     "   大兴农业区下游\n\n"
     "5. YD9 塘汉公路桥国控 **\n"
     "   永定新河入海前\n\n"
     "6. YD3 官厅水库出库 *\n"
     "   上游对照（水库出流）\n\n"
     "7. YD20 三家店水闸 *\n"
     "   山区/平原过渡对照\n\n"
     "8. YD21/22 永定河入海口 *\n"
     "   河口对照（可选）",
     CS)
ftr(sl,"5 / 15")

# ============ Slide 6: 备选点位 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "四、备选采样点位（补充参考）", "Supplementary Sampling Sites - Tier 2")
card(sl, Inches(0.3),Inches(1.5),Inches(4.2),Inches(2.5),
     "对照/背景点位（必采）",
     "1. BY14/BY15 密云水库出口 *\n"
     "   水源地背景值（潮河/白河出口）\n\n"
     "2. BY18/BY19 怀柔水库 *\n"
     "   水源地背景值\n\n"
     "3. YD1 谷家营国控 *\n"
     "   永定河上游背景\n\n"
     "4. YD10-YD13 入省界断面 *\n"
     "   上游来水背景值")
card(sl, Inches(4.7),Inches(1.5),Inches(4.2),Inches(2.5),
     "城市公园水体（选择性采样）",
     "1. GY-01 颐和园（昆明湖）*\n"
     "   城市景观水体对照\n\n"
     "2. GY-03 玉渊潭公园 *\n"
     "   城市公园水体\n\n"
     "3. GY-20 奥森公园 *\n"
     "   人工湿地净化系统\n\n"
     "4. GY-14 温榆河公园 *\n"
     "   近自然城市水体\n\n"
     "注：城市公园水体农药检出概率低，\n"
     "建议每个水系选1-2个作为城市对照",
     CA)
card(sl, Inches(9.1),Inches(1.5),Inches(4.0),Inches(2.5),
     "大清河/白洋淀补充点位",
     "1. DQ9 赵王新河大桥 **\n"
     "   白洋淀出流，农业汇水\n\n"
     "2. DQ10 台头国控 **\n"
     "   大清河下游农业区\n\n"
     "3. DQ11 第六埠 **\n"
     "   大清河-子牙河交汇\n\n"
     "4. DQ12 万家码头国控 **\n"
     "   独流减河农业排水\n\n"
     "5. DQ13 大清河交汇 **\n"
     "   多股来水汇合区",
     CS)
rect(sl, Inches(0.3),Inches(4.3),Inches(12.7),Inches(2.7),LB)
tb(sl, Inches(0.5),Inches(4.4),Inches(12),Inches(0.4),
   "推荐采样点位汇总",18,CP,True)
mktbl(sl, Inches(0.5),Inches(4.9),Inches(12.3),Inches(1.9),[
    ["优先级","水系","推荐点数","重点点位编号","说明"],
    ["最高优先","大清河水系","8个","DQ3-DQ8, DQ1, DQ2","白洋淀流域农业核心区"],
    ["高优先","北运河水系","8个","BY3-BY7, BY13, BY21, BY22","京津冀农业密集区"],
    ["中高优先","永定河水系","8个","YD5-YD9, YD3, YD20, YD21","泛区农业+城市段"],
    ["对照","水库/上游","6个","BY14, BY15, BY18, YD1, YD10, YD11","背景值对照"],
    ["补充","城市公园","4个","GY-01, GY-03, GY-20, GY-14","城市水体对照"],
    ["合计","---","34个","---","建议至少完成30个点位"],
],[Inches(1.5),Inches(1.5),Inches(1.5),Inches(5.0),Inches(2.8)])
ftr(sl,"6 / 15")

# ============ Slide 7: 采样容器 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "五、采样容器与样品保存要求", "Sampling Containers & Preservation Requirements")
card(sl, Inches(0.3),Inches(1.5),Inches(6.3),Inches(2.5),
     "采样容器选择（农药检测）",
     "【首选】棕色玻璃瓶（1L 或 2.5L）\n"
     "  有机磷、有机氯、三嗪类、拟除虫菊酯类农药\n"
     "  玻璃对有机物吸附性最小，棕色避光防光解\n\n"
     "【备选】聚四氟乙烯（PTFE）/ 聚醚醚酮（PEEK）瓶\n"
     "  仅用于部分特定农药（需验证无吸附）\n\n"
     "【禁止】普通塑料瓶（HDPE/PET/PP）\n"
     "  塑料对有机磷、菊酯类农药有显著吸附\n"
     "  塑料增塑剂可能干扰检测")
card(sl, Inches(6.8),Inches(1.5),Inches(6.2),Inches(2.5),
     "样品保存条件",
     "【采样后立即处理】\n"
     "  水样采集后立即置于4度冷藏箱（蓝冰）\n"
     "  避光保存（用铝箔包裹瓶身或使用棕色瓶）\n\n"
     "【现场添加保存剂】\n"
     "  有机磷农药：加HCl调pH<2，或加HgCl2抑菌\n"
     "  三嗪类农药：4度冷藏即可，无需酸化\n"
     "  拟除虫菊酯类：加0.1%抗坏血酸防降解\n\n"
     "【运输要求】\n"
     "  全程冷链（4度+/-2度），48h内送达实验室\n"
     "  填写样品交接单，确保链式custody")
rect(sl, Inches(0.3),Inches(4.3),Inches(12.7),Inches(2.8),LB)
tb(sl, Inches(0.5),Inches(4.4),Inches(12),Inches(0.4),
   "采样瓶规格与数量核算",18,CP,True)
mktbl(sl, Inches(0.5),Inches(4.9),Inches(12.3),Inches(2.0),[
    ["检测项目","容器材质","规格","每点位瓶数","30点位总需","保存方式"],
    ["有机磷农药","棕色玻璃瓶","1L","2瓶","60瓶","4度, pH<2, 避光"],
    ["有机氯农药","棕色玻璃瓶","1L","1瓶","30瓶","4度, 避光"],
    ["三嗪类(阿特拉津等)","棕色玻璃瓶","1L","1瓶","30瓶","4度, 避光"],
    ["拟除虫菊酯类","棕色玻璃瓶","1L","1瓶","30瓶","4度, 加抗坏血酸"],
    ["新烟碱类","棕色玻璃瓶","1L","1瓶","30瓶","4度, 避光"],
    ["理化参数","HDPE塑料瓶","500mL","1瓶","30瓶","4度, 现场测定"],
    ["QA/QC样品","棕色玻璃瓶","1L","2瓶/10点位","6瓶","同水样保存"],
    ["合计","---","---","8-9瓶/点位","约216-250瓶","---"],
],[Inches(2.0),Inches(1.5),Inches(1.0),Inches(1.3),Inches(1.3),Inches(2.5)])
ftr(sl,"7 / 15")

# ============ Slide 8: 采样体积核算 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "六、采样体积与瓶子数量详细核算", "Detailed Volume & Container Quantity Calculation")
card(sl, Inches(0.3),Inches(1.5),Inches(6.3),Inches(5.3),
     "单点位采样量详细核算",
     "【每点位标准采样方案】\n\n"
     "1. 有机磷农药分析 -- 2瓶 x 1L 棕色玻璃瓶\n"
     "   1瓶用于检测，1瓶备份/复测，需2L水样\n\n"
     "2. 有机氯农药分析 -- 1瓶 x 1L 棕色玻璃瓶\n"
     "   1L水样（液液萃取需500mL x 2次）\n\n"
     "3. 三嗪类（阿特拉津等）-- 1瓶 x 1L 棕色玻璃瓶\n"
     "   1L水样（SPE富集后检测）\n\n"
     "4. 拟除虫菊酯类 -- 1瓶 x 1L 棕色玻璃瓶\n"
     "   1L水样（正己烷萃取）\n\n"
     "5. 新烟碱类杀虫剂 -- 1瓶 x 1L 棕色玻璃瓶\n"
     "   1L水样（亲水性，需专用SPE柱）\n\n"
     "6. 理化参数 -- 1瓶 x 500mL HDPE瓶\n"
     "   pH、DO、电导率、TOC、浊度等\n\n"
     "7. QA/QC样品 -- 每10个点位加1组\n"
     "   1个野外空白 + 1个平行样 = 2瓶\n\n"
     "【单点位合计】8瓶（1L x 7 + 500mL x 1）\n"
     "【30点位总计】约216-250瓶，总水样量约220L")
card(sl, Inches(6.8),Inches(1.5),Inches(6.2),Inches(2.5),
     "采样物资清单",
     "【玻璃器皿】\n"
     "  1L棕色玻璃瓶（带PTFE内衬盖）：220-250个\n"
     "  500mL HDPE瓶：30个\n"
     "  铝箔（包裹瓶身避光）：1卷\n\n"
     "【现场设备】\n"
     "  便携式多参数水质仪（pH/DO/电导率/温度）\n"
     "  便携式浊度计\n"
     "  冷藏箱（大号，配足量蓝冰）：3-4个\n\n"
     "【采样工具】\n"
     "  有机玻璃采水器（5L）：2个\n"
     "  不锈钢水勺（长柄）：1个\n"
     "  聚乙烯手套、口罩：若干\n"
     "  标签纸、油性记号笔、采样记录表",
     CA)
card(sl, Inches(6.8),Inches(4.3),Inches(6.2),Inches(2.5),
     "预算估算（参考）",
     "【耗材费用】\n"
     "  1L棕色玻璃瓶（含盖）：约15-25元/个 x 250 = 3750-6250元\n"
     "  HDPE瓶：约5元/个 x 30 = 150元\n"
     "  蓝冰、冷藏箱等：约500元\n\n"
     "【检测费用】\n"
     "  农药多残留检测（GC-MS/MS或LC-MS/MS）：\n"
     "  约800-1500元/样品 x 30 = 24000-45000元\n"
     "  理化参数：约200元/样品 x 30 = 6000元\n\n"
     "【总预算参考】约3.5-5.8万元（含耗材+检测）",
     CO)
ftr(sl,"8 / 15")

# ============ Slide 9: 现场操作规程 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "七、现场采样操作规程", "Field Sampling Standard Operating Procedures")
card(sl, Inches(0.3),Inches(1.5),Inches(4.2),Inches(2.5),
     "采样前准备",
     "1. 采样瓶预处理\n"
     "   棕色玻璃瓶：铬酸洗液浸泡 -> 自来水冲洗\n"
     "   -> 去离子水冲洗3次 -> 烘箱干燥\n"
     "   使用前用采样水荡洗2-3次\n\n"
     "2. 现场空白准备\n"
     "   实验室制备纯水装入采样瓶，带到现场\n"
     "   每批样品至少1个全程空白\n\n"
     "3. 采样路线规划\n"
     "   按水系分组，优化路线减少运输时间\n"
     "   建议每天完成8-10个点位")
card(sl, Inches(4.7),Inches(1.5),Inches(4.2),Inches(2.5),
     "现场采样步骤",
     "1. 采样位置选择\n"
     "   河道：主流线、水面下0.5m处\n"
     "   水库/湖泊：避开岸边，距岸>5m\n"
     "   灌溉渠：水流中心\n\n"
     "2. 采样操作\n"
     "   使用有机玻璃采水器采集\n"
     "   先采集农药样品（棕色玻璃瓶）\n"
     "   再采集理化样品（HDPE瓶）\n"
     "   采样瓶完全充满，不留顶空\n\n"
     "3. 现场记录\n"
     "   记录GPS坐标、采样时间、天气\n"
     "   现场测定pH、DO、水温、电导率\n"
     "   观察并记录周边环境（农田类型、作物等）")
card(sl, Inches(9.1),Inches(1.5),Inches(4.0),Inches(2.5),
     "样品保存与运输",
     "1. 现场保存\n"
     "   采样后立即放入4度冷藏箱\n"
     "   棕色瓶用铝箔包裹避光\n"
     "   添加相应保存剂\n\n"
     "2. 样品标识\n"
     "   每个瓶子贴防水标签\n"
     "   标注：点位编号+日期+检测项目\n"
     "   标签信息与采样记录表一致\n\n"
     "3. 运输要求\n"
     "   全程4度冷链运输\n"
     "   48h内送达实验室\n"
     "   填写样品交接单\n"
     "   确保链式custody完整")
card(sl, Inches(0.3),Inches(4.3),Inches(6.3),Inches(2.5),
     "安全注意事项",
     "1. 个人防护\n"
     "   佩戴聚乙烯手套、口罩、防护眼镜\n"
     "   避免皮肤直接接触水样\n\n"
     "2. 采样安全\n"
     "   河道采样注意水流，避免滑倒\n"
     "   桥梁采样注意交通安全\n"
     "   恶劣天气暂停野外作业\n\n"
     "3. 样品安全\n"
     "   样品箱上锁，防止意外倾倒\n"
     "   避免阳光直射\n"
     "   运输时固定好样品瓶",
     CO)
card(sl, Inches(6.8),Inches(4.3),Inches(6.2),Inches(2.5),
     "采样记录表示例",
     "【每个点位必填信息】\n\n"
     "点位编号：________  采样日期：________\n"
     "GPS坐标：N ________  E ________\n"
     "采样时间：________  天气：________\n"
     "水温：____度   pH：____   DO：____mg/L\n"
     "电导率：____uS/cm   浊度：____NTU\n"
     "流速：____m/s   水深：____m\n"
     "周边环境描述：________________\n"
     "采样人：________  复核人：________\n"
     "样品瓶数：____  保存方式：________",
     CA)
ftr(sl,"9 / 15")

# ============ Slide 10: QA/QC ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "八、质量保证与质量控制（QA/QC）", "Quality Assurance & Quality Control")
card(sl, Inches(0.3),Inches(1.5),Inches(4.2),Inches(2.5),
     "现场质量控制",
     "1. 野外空白（Field Blank）\n"
     "   每批样品（10个点位）至少1个\n"
     "   实验室纯水装入采样瓶，现场开盖\n"
     "   暴露于采样环境后密封，同法保存\n\n"
     "2. 运输空白（Trip Blank）\n"
     "   每批样品1个\n"
     "   纯水样随样品箱运输，不开盖\n"
     "   用于检测运输过程是否引入污染\n\n"
     "3. 现场平行样（Field Duplicate）\n"
     "   每10个点位至少1组（2瓶）\n"
     "   同一位置同时采集2份水样\n"
     "   评估采样操作的精密度")
card(sl, Inches(4.7),Inches(1.5),Inches(4.2),Inches(2.5),
     "实验室质量控制",
     "1. 方法空白（Method Blank）\n"
     "   每批样品1个\n"
     "   验证前处理过程无污染\n\n"
     "2. 加标回收（Matrix Spike）\n"
     "   每批样品1个\n"
     "   向样品中加入已知浓度标准品\n"
     "   回收率应在70-130%范围内\n\n"
     "3. 标准参考物质（SRM）\n"
     "   使用有证标准物质验证方法准确性\n\n"
     "4. 平行样分析\n"
     "   随机抽取10%样品进行重复分析\n"
     "   RPD < 20%（相对偏差百分比）")
card(sl, Inches(9.1),Inches(1.5),Inches(4.0),Inches(2.5),
     "数据质量目标",
     "【检测限（LOD）】\n"
     "  目标LOD < 0.1 ug/L（ppt级）\n"
     "  使用GC-MS/MS或LC-MS/MS\n\n"
     "【定量限（LOQ）】\n"
     "  目标LOQ < 0.5 ug/L\n\n"
     "【精密度】\n"
     "  平行样RPD < 20%\n\n"
     "【准确度】\n"
     "  加标回收率 70-130%\n"
     "  SRM测定值在认证范围内\n\n"
     "【数据完整性】\n"
     "  完整的链式custody记录\n"
     "  所有数据可追溯")
card(sl, Inches(0.3),Inches(4.3),Inches(6.3),Inches(2.5),
     "QA/QC样品数量汇总",
     "【30个点位所需QA/QC样品】\n\n"
     "野外空白：30/10 = 3个\n"
     "运输空白：1个（每批）\n"
     "现场平行样：30/10 = 3组（6瓶）\n"
     "方法空白：1个（每批）\n"
     "加标回收：1个（每批）\n"
     "标准参考物质：1个（每批）\n\n"
     "【QA/QC样品总计】约13个额外样品\n"
     "【总样品数】30（常规）+ 13（QA/QC）= 43个",
     CS)
card(sl, Inches(6.8),Inches(4.3),Inches(6.2),Inches(2.5),
     "数据记录与文档管理",
     "【现场记录】\n"
     "  采样记录表（纸质+电子版）\n"
     "  现场照片（点位环境+采样过程）\n"
     "  GPS轨迹记录\n\n"
     "【实验室记录】\n"
     "  样品接收确认单\n"
     "  前处理记录\n"
     "  仪器分析序列\n"
     "  原始数据文件\n\n"
     "【数据管理】\n"
     "  数据录入双人复核\n"
     "  异常值标注与说明\n"
     "  最终数据集归档",
     CA)
ftr(sl,"10 / 15")

# ============ Slide 11: 预期成果 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "九、预期成果与后续研究建议", "Expected Outcomes & Future Research Suggestions")
card(sl, Inches(0.3),Inches(1.5),Inches(6.3),Inches(2.5),
     "预期成果",
     "1. 京津冀灌溉区农药残留浓度数据集\n"
     "   覆盖3大水系、30个点位、5类农药\n"
     "   提供夏季灌溉高峰期农药浓度基线\n\n"
     "2. 农药残留空间分布特征图\n"
     "   识别农药污染热点区域\n"
     "   分析农药迁移与衰减规律\n\n"
     "3. 生态风险评估\n"
     "   基于实测浓度 vs ECOTOX毒性数据\n"
     "   计算风险商值（RQ）\n"
     "   识别高风险农药品种\n\n"
     "4. 区域化水质基准建议\n"
     "   结合本地物种毒性数据\n"
     "   提出京津冀农药水质基准值",
     CP)
card(sl, Inches(6.8),Inches(1.5),Inches(6.2),Inches(2.5),
     "后续研究建议",
     "1. 多季节采样\n"
     "   增加春季（播种期）和秋季（收获后）采样\n"
     "   分析农药残留的季节性变化规律\n\n"
     "2. 沉积物采样\n"
     "   农药在沉积物中富集，反映历史污染\n"
     "   与水体浓度结合进行质量平衡分析\n\n"
     "3. 生物样品采集\n"
     "   采集鱼类、底栖动物等生物样品\n"
     "   分析生物富集因子（BCF）\n"
     "   与ECOTOX数据库BCF数据对比\n\n"
     "4. 农药转化产物检测\n"
     "   关注农药降解产物的环境行为\n"
     "   某些转化产物毒性可能高于母体",
     CA)
card(sl, Inches(0.3),Inches(4.3),Inches(6.3),Inches(2.5),
     "与ECOTOX数据库的衔接",
     "【已有数据】\n"
     "  ECOTOX数据库已爬取阿特拉津毒性数据\n"
     "  包含LC50, EC50, NOEC等终点指标\n"
     "  覆盖鱼类、甲壳类、藻类等营养级\n\n"
     "【本次采样补充】\n"
     "  提供京津冀区域实际环境浓度数据\n"
     "  验证实验室毒性数据与现场浓度的关联\n\n"
     "【后续整合】\n"
     "  构建'毒性数据-环境浓度-风险评估'\n"
     "  完整研究链条\n"
     "  发表SCI论文2-3篇",
     CS)
card(sl, Inches(6.8),Inches(4.3),Inches(6.2),Inches(2.5),
     "时间安排建议",
     "【第1周】采样准备\n"
     "  采购耗材、预处理采样瓶\n"
     "  联系检测实验室、确认检测方法\n\n"
     "【第2周】野外采样\n"
     "  每天8-10个点位，4天完成30个点位\n"
     "  样品冷链运输至实验室\n\n"
     "【第3-4周】样品检测\n"
     "  实验室前处理与仪器分析\n"
     "  QA/QC数据审核\n\n"
     "【第5-8周】数据分析与论文撰写\n"
     "  浓度数据分析与空间分布制图\n"
     "  生态风险评估计算\n"
     "  与ECOTOX数据对比分析\n"
     "  论文撰写与投稿",
     CO)
ftr(sl,"11 / 15")

# ============ Slide 12: 总结 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
hdr(sl, "总结与建议", "Summary & Recommendations")
rect(sl, Inches(0.5),Inches(1.6),Inches(12.3),Inches(5.3),LB)
tb(sl, Inches(0.8),Inches(1.8),Inches(11.7),Inches(0.5),
   "核心建议",22,CP,True)
tb(sl, Inches(0.8),Inches(2.4),Inches(11.7),Inches(4.2),
   "1. 采样重点：优先关注大清河水系（白洋淀流域）和北运河水系的农业灌溉回水区，"
   "这是京津冀农药残留检出概率最高的区域。\n\n"
   "2. 采样时间：2026年7-8月夏季灌溉高峰期，此时农药施用最集中，灌溉回水携带农药"
   "残留汇入河流，是捕捉农药污染信号的最佳窗口期。\n\n"
   "3. 采样容器：全部使用1L棕色玻璃瓶（带PTFE内衬盖），禁止使用任何塑料容器。"
   "30个点位约需216-250个1L棕色玻璃瓶。\n\n"
   "4. 样品保存：全程4度冷链避光运输，48h内送达实验室。有机磷样品需现场酸化至pH<2。\n\n"
   "5. 检测方案：采用GC-MS/MS或LC-MS/MS进行农药多残留分析，目标检测限<0.1 ug/L。\n\n"
   "6. 质量控制：每10个点位设置1个野外空白和1组平行样，确保数据质量。\n\n"
   "7. 预算估算：总预算约3.5-5.8万元（含耗材和检测费用）。\n\n"
   "8. 研究衔接：采样数据将与ECOTOX毒性数据库结合，开展生态风险评估和区域化水质基准研究。",
   16,DK)
ftr(sl,"12 / 15")

# ============ Slide 13: 致谢 ============
sl = prs.slides.add_slide(prs.slide_layouts[6]); bg(sl)
rect(sl, Inches(0),Inches(0),Inches(13.333),Inches(3.5),CP)
rect(sl, Inches(0),Inches(3.5),Inches(13.333),Inches(0.08),CS)
tb(sl, Inches(0.8),Inches(1.2),Inches(11),Inches(1.0),
   "感谢聆听",44,WH,True)
tb(sl, Inches(0.8),Inches(2.3),Inches(11),Inches(0.6),
   "欢迎讨论与建议",24,LBL)
tb(sl, Inches(0.8),Inches(4.2),Inches(11),Inches(0.5),
   "联系方式",20,CP,True)
tb(sl, Inches(0.8),Inches(4.8),Inches(11),Inches(1.5),
   "如有任何问题或建议，欢迎随时交流\n\n"
   "研究方向：农药水质基准 · 水生毒理学 · 生态风险评估\n"
   "数据来源：ECOTOX 水生毒性数据库 | 京津冀采样点位图",16,DK)

# ===== 保存 =====
output_path = "京津冀农药残留水体采样方案.pptx"
prs.save(output_path)
print(f"PPT已生成: {output_path}")
print(f"共 {len(prs.slides)} 页幻灯片")
