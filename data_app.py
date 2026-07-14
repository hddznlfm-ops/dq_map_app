# -*- coding: utf-8 -*-
"""
第二步：ECOTOX 水生毒性数据交互看板（轻量化版）
直接读取已翻译好的中文CSV数据
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ===== 页面配置 =====
st.set_page_config(
    page_title="ECOTOX 水生毒性数据看板",
    page_icon="🐟",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== 自定义CSS美化 =====
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem; font-weight: 700; color: #1a5276;
        padding: 1rem 0; border-bottom: 3px solid #2e86c1; margin-bottom: 1.5rem;
    }
    .sub-header {
        font-size: 1.4rem; font-weight: 600; color: #2c3e50;
        padding: 0.8rem 0 0.5rem 0;
    }
    .stat-card {
        background: linear-gradient(135deg, #eaf2f8, #d4e6f1);
        border-radius: 10px; padding: 1.2rem; text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08); margin-bottom: 0.8rem;
    }
    .stat-number { font-size: 2rem; font-weight: 700; color: #1a5276; }
    .stat-label { font-size: 0.85rem; color: #5d6d7e; margin-top: 0.3rem; }
</style>
""", unsafe_allow_html=True)

# ===== 数据加载 =====
@st.cache_data
def load_data():
    df = pd.read_csv("ecotox_chinese_clean.csv", encoding="utf-8-sig")
    return df

with st.spinner("正在加载数据..."):
    df = load_data()

# ===== 侧边栏 - 筛选区域 =====
st.sidebar.markdown('<div style="font-size:1.3rem;font-weight:700;color:#1a5276;padding:0.5rem 0;">🔍 数据筛选</div>', unsafe_allow_html=True)
st.sidebar.markdown("---")

# 1. 物种分组
group_options = ["全部"] + sorted(df["物种分组"].dropna().unique().tolist())
selected_group = st.sidebar.selectbox("🏷️ 物种分组", group_options, index=0)

# 2. 效应类型
effect_options = ["全部"] + sorted(df["效应类型"].dropna().unique().tolist())
selected_effect = st.sidebar.selectbox("⚡ 效应类型", effect_options, index=0)

# 3. 终点指标
endpoint_options = ["全部"] + sorted(df["终点指标"].dropna().unique().tolist())
selected_endpoint = st.sidebar.selectbox("🎯 终点指标", endpoint_options, index=0)

# 4. 暴露类型
exposure_options = ["全部"] + sorted(df["暴露类型"].dropna().unique().tolist())
selected_exposure = st.sidebar.selectbox("💧 暴露类型", exposure_options, index=0)

# 5. 介质类型
media_options = ["全部"] + sorted(df["介质类型"].dropna().unique().tolist())
selected_media = st.sidebar.selectbox("🌊 介质类型", media_options, index=0)

# 6. 测试地点
location_options = ["全部"] + sorted(df["测试地点"].dropna().unique().tolist())
selected_location = st.sidebar.selectbox("📍 测试地点", location_options, index=0)

# 7. 出版年份
years = df["出版年份"].dropna().astype(int)
year_min, year_max = int(years.min()), int(years.max())
selected_years = st.sidebar.slider("📅 出版年份范围", year_min, year_max, (year_min, year_max))

# 8. 浓度范围
conc_data = pd.to_numeric(df["浓度1均值"], errors="coerce").dropna()
conc_range = st.sidebar.slider(
    "🧪 浓度1均值范围（log10）", -6.0, 8.0, (-6.0, 8.0),
    help="浓度值以log10刻度显示"
)
selected_conc_min = 10 ** conc_range[0]
selected_conc_max = 10 ** conc_range[1]

st.sidebar.markdown("---")
st.sidebar.caption("💡 选择筛选条件后，下方数据自动更新")

# ===== 应用筛选 =====
filtered = df.copy()
if selected_group != "全部":
    filtered = filtered[filtered["物种分组"] == selected_group]
if selected_effect != "全部":
    filtered = filtered[filtered["效应类型"] == selected_effect]
if selected_endpoint != "全部":
    filtered = filtered[filtered["终点指标"] == selected_endpoint]
if selected_exposure != "全部":
    filtered = filtered[filtered["暴露类型"] == selected_exposure]
if selected_media != "全部":
    filtered = filtered[filtered["介质类型"] == selected_media]
if selected_location != "全部":
    filtered = filtered[filtered["测试地点"] == selected_location]
filtered = filtered[
    (filtered["出版年份"].fillna(0).astype(int) >= selected_years[0]) &
    (filtered["出版年份"].fillna(0).astype(int) <= selected_years[1])
]
conc_vals = pd.to_numeric(filtered["浓度1均值"], errors="coerce")
filtered = filtered[
    (conc_vals >= selected_conc_min) & (conc_vals <= selected_conc_max)
]

# ===== 主页面 =====
st.markdown('<div class="main-header">🐟 ECOTOX 水生毒性数据交互看板</div>', unsafe_allow_html=True)

# 化学物质信息
chem_name = df["化学物质名称"].iloc[0]
cas = df["CAS号"].iloc[0]
st.markdown(f"""
<div style="background:linear-gradient(135deg,#e8f8f5,#d1f2eb);padding:0.8rem 1.2rem;border-radius:8px;margin-bottom:1rem;">
    <span style="font-weight:600;color:#0e6655;">🧪 化学物质：</span>
    <span style="font-size:1.1rem;">{chem_name}</span>
    <span style="margin-left:2rem;font-weight:600;color:#0e6655;">🔬 CAS号：</span>
    <span>{cas}</span>
</div>
""", unsafe_allow_html=True)

# ===== 概览统计 =====
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    st.markdown(f'<div class="stat-card"><div class="stat-number">{len(filtered):,}</div><div class="stat-label">📊 总记录数</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="stat-card"><div class="stat-number">{filtered["物种拉丁名"].nunique()}</div><div class="stat-label">🐠 物种数量</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="stat-card"><div class="stat-number">{filtered["物种分组"].nunique()}</div><div class="stat-label">🏷️ 物种分组数</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="stat-card"><div class="stat-number">{filtered["效应类型"].nunique()}</div><div class="stat-label">⚡ 效应类型数</div></div>', unsafe_allow_html=True)
with c5:
    st.markdown(f'<div class="stat-card"><div class="stat-number">{filtered["参考文献编号"].nunique()}</div><div class="stat-label">📚 参考文献数</div></div>', unsafe_allow_html=True)

st.markdown("---")

# ===== 选项卡 =====
tab1, tab2, tab3, tab4 = st.tabs(["📋 数据表格", "📊 数据可视化", "📈 浓度分析", "📅 时间趋势"])

# ===== Tab 1: 数据表格 =====
with tab1:
    st.markdown('<div class="sub-header">📋 数据预览</div>', unsafe_allow_html=True)
    cols = ["物种拉丁名", "物种常用名", "物种分组", "生命阶段", "暴露类型",
            "介质类型", "测试地点", "效应类型", "效应测量指标", "终点指标",
            "浓度1均值", "浓度1单位", "观察时长均值", "出版年份"]
    cols = [c for c in cols if c in filtered.columns]
    display = filtered[cols].copy()
    display.insert(0, "序号", range(1, len(display) + 1))
    st.dataframe(display, use_container_width=True, height=500)

    csv = filtered.to_csv(index=False).encode("utf-8-sig")
    st.download_button("📥 下载筛选数据 (CSV)", csv, "ecotox_filtered.csv", "text/csv")

# ===== Tab 2: 数据可视化 =====
with tab2:
    st.markdown('<div class="sub-header">📊 数据分布可视化</div>', unsafe_allow_html=True)

    r1c, r1c2 = st.columns(2)
    with r1c:
        # 物种分组分布
        gc = filtered["物种分组"].value_counts().reset_index()
        gc.columns = ["物种分组", "数量"]
        fig = px.bar(gc, x="物种分组", y="数量", title="🧬 各物种分组记录数",
                     color="数量", color_continuous_scale="Viridis", text="数量")
        fig.update_layout(height=380)
        fig.update_traces(textposition="outside")
        st.plotly_chart(fig, use_container_width=True)

    with r1c2:
        # 效应类型分布
        ec = filtered["效应类型"].value_counts().reset_index()
        ec.columns = ["效应类型", "数量"]
        fig = px.pie(ec, values="数量", names="效应类型", title="⚡ 效应类型分布",
                     color_discrete_sequence=px.colors.qualitative.Set3, hole=0.4)
        fig.update_layout(height=380)
        st.plotly_chart(fig, use_container_width=True)

    r2c, r2c2 = st.columns(2)
    with r2c:
        # 终点指标分布
        ep = filtered["终点指标"].value_counts().head(12).reset_index()
        ep.columns = ["终点指标", "数量"]
        fig = px.bar(ep, y="终点指标", x="数量", title="🎯 终点指标分布（Top 12）",
                     color="数量", color_continuous_scale="Plasma", text="数量", orientation="h")
        fig.update_layout(height=400)
        fig.update_traces(textposition="outside")
        st.plotly_chart(fig, use_container_width=True)

    with r2c2:
        # 暴露类型分布
        exc = filtered["暴露类型"].value_counts().reset_index()
        exc.columns = ["暴露类型", "数量"]
        fig = px.bar(exc, x="暴露类型", y="数量", title="💧 暴露类型分布",
                     color="数量", color_continuous_scale="Blues", text="数量")
        fig.update_layout(height=400)
        fig.update_traces(textposition="outside")
        st.plotly_chart(fig, use_container_width=True)

    r3c, r3c2 = st.columns(2)
    with r3c:
        mc = filtered["介质类型"].value_counts().reset_index()
        mc.columns = ["介质类型", "数量"]
        fig = px.pie(mc, values="数量", names="介质类型", title="🌊 介质类型分布",
                     color_discrete_sequence=px.colors.qualitative.Pastel)
        fig.update_layout(height=320)
        st.plotly_chart(fig, use_container_width=True)

    with r3c2:
        lc = filtered["测试地点"].value_counts().reset_index()
        lc.columns = ["测试地点", "数量"]
        fig = px.pie(lc, values="数量", names="测试地点", title="📍 测试地点分布",
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(height=320)
        st.plotly_chart(fig, use_container_width=True)

# ===== Tab 3: 浓度分析 =====
with tab3:
    st.markdown('<div class="sub-header">📈 浓度数据分析</div>', unsafe_allow_html=True)
    conc_df = filtered.copy()
    conc_df["浓度数值"] = pd.to_numeric(conc_df["浓度1均值"], errors="coerce")
    conc_df = conc_df.dropna(subset=["浓度数值"])

    if len(conc_df) > 0:
        cc1, cc2 = st.columns([3, 2])
        with cc1:
            conc_df["log10浓度"] = np.log10(conc_df["浓度数值"].replace(0, np.nan))
            conc_df = conc_df.dropna(subset=["log10浓度"])
            fig = px.histogram(conc_df, x="log10浓度", title="📊 浓度分布直方图（log10）",
                               nbins=50, color_discrete_sequence=["#2e86c1"],
                               labels={"log10浓度": "log10(浓度 mg/L)", "count": "记录数"})
            fig.update_layout(height=380)
            st.plotly_chart(fig, use_container_width=True)

        with cc2:
            s = conc_df["浓度数值"].describe()
            st.markdown("##### 📋 浓度统计")
            st.dataframe(pd.DataFrame({
                "统计量": ["记录数", "平均值", "标准差", "最小值", "25%分位", "中位数", "75%分位", "最大值"],
                "数值": [f"{s['count']:.0f}", f"{s['mean']:.4f}", f"{s['std']:.4f}",
                         f"{s['min']:.6f}", f"{s['25%']:.4f}", f"{s['50%']:.4f}",
                         f"{s['75%']:.4f}", f"{s['max']:.2f}"]
            }), use_container_width=True, hide_index=True)

        # 物种分组浓度箱线图
        st.markdown("##### 🧬 各物种分组浓度分布")
        top_groups = conc_df["物种分组"].value_counts().head(8).index
        gd = conc_df[conc_df["物种分组"].isin(top_groups)]
        fig = px.box(gd, x="物种分组", y="浓度数值", title="各物种分组浓度分布",
                     color="物种分组", log_y=True)
        fig.update_layout(height=420, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        # 终点指标浓度分布
        st.markdown("##### 🎯 不同终点指标的浓度分布")
        top_ep = conc_df["终点指标"].value_counts().head(10).index
        ed = conc_df[conc_df["终点指标"].isin(top_ep)]
        fig = px.box(ed, x="终点指标", y="浓度数值", title="不同终点指标的浓度分布",
                     color="终点指标", log_y=True)
        fig.update_layout(height=420, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("当前筛选条件下没有可用的浓度数据。")

# ===== Tab 4: 时间趋势 =====
with tab4:
    st.markdown('<div class="sub-header">📅 时间趋势分析</div>', unsafe_allow_html=True)
    yd = filtered.copy()
    yd["年份"] = pd.to_numeric(yd["出版年份"], errors="coerce")
    yd = yd.dropna(subset=["年份"]).astype({"年份": int})

    if len(yd) > 0:
        yc = yd.groupby("年份").size().reset_index(name="记录数")
        fig = px.line(yc, x="年份", y="记录数", title="📈 各年份研究记录数趋势",
                      markers=True, line_shape="spline")
        fig.update_traces(line_color="#2e86c1", line_width=3, marker_size=6)
        fig.update_layout(height=380)
        st.plotly_chart(fig, use_container_width=True)

        # 年份 vs 效应类型热力图
        st.markdown("##### 🔥 年份 vs 效应类型 热力图")
        ye = yd.groupby(["年份", "效应类型"]).size().reset_index(name="记录数")
        pivot = ye.pivot_table(index="年份", columns="效应类型", values="记录数", fill_value=0)
        fig = px.imshow(pivot.T, title="年份 vs 效应类型", color_continuous_scale="YlOrRd", aspect="auto")
        fig.update_layout(height=480)
        st.plotly_chart(fig, use_container_width=True)

        # 物种分组趋势
        st.markdown("##### 🧬 各物种分组研究趋势")
        yg = yd.groupby(["年份", "物种分组"]).size().reset_index(name="记录数")
        fig = px.area(yg, x="年份", y="记录数", color="物种分组",
                      title="各物种分组研究数量随时间变化",
                      line_group="物种分组")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("当前筛选条件下没有可用的年份数据。")

# ===== 底部 =====
st.markdown("---")
st.markdown(
    f'<div style="text-align:center;color:#7f8c8d;padding:1rem 0;">'
    f'📊 数据来源：ECOTOX 水生毒性数据库 | '
    f'🧪 {chem_name} | '
    f'📈 总记录数：{len(df):,} | '
    f'🐟 当前筛选：{len(filtered):,} 条'
    f'</div>',
    unsafe_allow_html=True
)
