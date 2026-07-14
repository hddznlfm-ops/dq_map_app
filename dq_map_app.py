# -*- coding: utf-8 -*-
"""
大清河水系采样点位交互地图
- 蓝色标记：DQ01-DQ15 原有15个点位
- 红色标记：8个新采样点
"""
import streamlit as st
import folium
from folium import plugins
from streamlit_folium import st_folium
import pandas as pd

st.set_page_config(
    page_title="大清河水系采样点位地图",
    page_icon="🗺️",
    layout="wide"
)

# ===== 自定义CSS =====
st.markdown("""
<style>
    .main-header {
        font-size: 2rem; font-weight: 700; color: #1a5276;
        padding: 0.8rem 0; border-bottom: 3px solid #2e86c1; margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.3rem; font-weight: 600; color: #2c3e50;
        padding: 0.5rem 0;
    }
    .legend-box {
        background: white; padding: 0.8rem 1rem; border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1); margin-bottom: 1rem;
    }
    .dq-badge {
        display: inline-block; width: 12px; height: 12px;
        background: #2e86c1; border-radius: 50%; margin-right: 6px;
    }
    .new-badge {
        display: inline-block; width: 12px; height: 12px;
        background: #e74c3c; border-radius: 50%; margin-right: 6px;
    }
    .info-card {
        background: linear-gradient(135deg, #eaf2f8, #d4e6f1);
        border-radius: 10px; padding: 1rem; margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# ===== 点位数据 =====
dq_points = [
    ("DQ1", "新盖房水文站", 39.083, 116.117, "大清河上游来水对照断面"),
    ("DQ2", "安州国控", 38.883, 115.817, "府河入淀口，保定市农业排水"),
    ("DQ3", "唐河特大桥", 38.750, 115.583, "灌溉回水主要受纳水体"),
    ("DQ4", "思乡桥国控", 38.700, 115.650, "唐河下游农业汇入区"),
    ("DQ5", "猪龙河特大桥", 38.583, 115.750, "流经保定农田灌区，农业面源典型"),
    ("DQ6", "烧车淀", 38.867, 116.000, "白洋淀入淀口，农业汇水区"),
    ("DQ7", "圈头国控", 38.850, 115.967, "白洋淀淀区，农业面源累积"),
    ("DQ8", "采蒲台国控", 38.817, 116.033, "白洋淀出淀口，汇水区出口"),
    ("DQ9", "赵王新河大桥", 38.783, 116.250, "白洋淀出流，农业汇水"),
    ("DQ10", "台头国控", 38.983, 116.783, "大清河下游农业区"),
    ("DQ11", "第六埠", 39.017, 116.917, "大清河-子牙河交汇"),
    ("DQ12", "万家码头国控", 38.750, 117.167, "独流减河农业排水"),
    ("DQ13", "大清河交汇", 38.933, 116.850, "多股来水汇合区"),
    ("DQ14", "曹庄子泵站国控", 39.050, 117.083, "大清河下游控制断面"),
    ("DQ15", "生产圈闸", 39.083, 117.133, "大清河入海前控制断面"),
]

new_points = [
    ("S1", "府河望亭断面", 38.817, 115.700, "入淀前农业控制断面"),
    ("S2", "孝义河入淀口断面", 38.833, 115.883, "孝义河入白洋淀口"),
    ("S3", "端村灌区引水渠", 38.783, 115.917, "淀西灌溉取水口"),
    ("S4", "潴龙河安国市区段", 38.417, 115.317, "上游农业源断面"),
    ("S5", "南拒马河定兴城区段", 39.267, 115.783, "北支农业控制断面"),
    ("S6", "雄县鄚州镇农田退水沟", 38.850, 116.117, "淀东退水点位"),
    ("S7", "漕河入淀口断面", 38.867, 115.867, "漕河入白洋淀口"),
    ("S8", "枣林庄枢纽出淀断面", 38.850, 116.067, "白洋淀出流控制断面"),
]

# ===== 创建DataFrame =====
dq_df = pd.DataFrame(dq_points, columns=["编号", "名称", "纬度", "经度", "说明"])
new_df = pd.DataFrame(new_points, columns=["编号", "名称", "纬度", "经度", "说明"])

# ===== 页面标题 =====
st.markdown('<div class="main-header">🗺️ 大清河水系水环境监测点位分布图</div>', unsafe_allow_html=True)

# ===== 图例说明 =====
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    st.markdown(f"""
    <div class="legend-box">
        <div style="font-weight:600;margin-bottom:8px;">📌 图例</div>
        <div><span class="dq-badge"></span> DQ点位（15个）</div>
        <div style="margin-top:4px;"><span class="new-badge"></span> 新采样点（8个）</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="legend-box">
        <div style="font-weight:600;margin-bottom:8px;">📊 统计</div>
        <div>🔵 DQ原有点位：<b>15</b> 个</div>
        <div style="margin-top:4px;">🔴 新增采样点：<b>8</b> 个</div>
        <div style="margin-top:4px;">📍 合计：<b>23</b> 个</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="legend-box">
        <div style="font-weight:600;margin-bottom:8px;">💡 说明</div>
        <div style="font-size:0.9rem;">
        DQ点位为大清河水系原有国控/省控监测断面；<br>
        新采样点（S1-S8）为本次新增的农业面源专项监测断面。
        </div>
    </div>
    """, unsafe_allow_html=True)

# ===== 创建地图 =====
# 地图中心设为白洋淀区域
center_lat = 38.85
center_lng = 116.10

m = folium.Map(
    location=[center_lat, center_lng],
    zoom_start=10,
    tiles="OpenStreetMap",
    control_scale=True,
)

# 添加全屏控件
plugins.Fullscreen().add_to(m)

# 添加比例尺
folium.plugins.MeasureControl(
    position='bottomleft',
    primary_length_unit='kilometers',
    secondary_length_unit='meters'
).add_to(m)

# ---- 添加DQ点位（蓝色标记）----
for _, row in dq_df.iterrows():
    popup_html = f"""
    <div style="min-width:200px;">
        <div style="font-size:16px;font-weight:700;color:#1a5276;">
            🟦 {row['编号']} {row['名称']}
        </div>
        <hr style="margin:4px 0;">
        <div><b>类型：</b>DQ原有监测点位</div>
        <div><b>说明：</b>{row['说明']}</div>
        <div><b>坐标：</b>{row['纬度']:.4f}N, {row['经度']:.4f}E</div>
    </div>
    """
    
    folium.Marker(
        location=[row['纬度'], row['经度']],
        popup=folium.Popup(popup_html, max_width=300),
        tooltip=f"🔵 {row['编号']} {row['名称']}",
        icon=folium.Icon(
            color="blue",
            icon="water",
            prefix="fa",
            icon_color="white",
        ),
    ).add_to(m)

# ---- 添加新采样点（红色标记）----
for _, row in new_df.iterrows():
    popup_html = f"""
    <div style="min-width:200px;">
        <div style="font-size:16px;font-weight:700;color:#c0392b;">
            🔴 {row['编号']} {row['名称']}
        </div>
        <hr style="margin:4px 0;">
        <div><b>类型：</b>新增农业面源监测断面</div>
        <div><b>说明：</b>{row['说明']}</div>
        <div><b>坐标：</b>{row['纬度']:.4f}N, {row['经度']:.4f}E</div>
    </div>
    """
    
    folium.Marker(
        location=[row['纬度'], row['经度']],
        popup=folium.Popup(popup_html, max_width=300),
        tooltip=f"🔴 {row['编号']} {row['名称']}",
        icon=folium.Icon(
            color="red",
            icon="flask",
            prefix="fa",
            icon_color="white",
        ),
    ).add_to(m)

# ---- 添加白洋淀区域标注 ----
folium.Marker(
    location=[38.86, 115.98],
    popup="🌊 白洋淀湿地",
    tooltip="白洋淀",
    icon=folium.Icon(
        color="green",
        icon="leaf",
        prefix="fa",
        icon_color="white",
    ),
).add_to(m)

# ---- 添加大清河流域范围（多边形示意）----
# 大清河流域边界（基于地形和水系分布的大致范围）
daging_basin_boundary = [
    # 西北部 - 太行山山区（涞源、阜平一带）
    [39.35, 114.60],   # 涞源西北山区
    [39.30, 114.80],   # 易县西部
    [39.25, 115.00],   # 紫荆关附近
    # 北部 - 拒马河流域
    [39.35, 115.30],   # 涞水北部
    [39.35, 115.60],   # 定兴北部
    [39.30, 115.90],   # 固安西部
    # 东北部 - 永定河/大清河分界
    [39.25, 116.20],   # 霸州西北
    [39.20, 116.50],   # 霸州附近
    # 东部 - 天津西部
    [39.15, 116.80],   # 胜芳附近
    [39.10, 117.00],   # 独流减河
    [39.05, 117.20],   # 天津西南
    [38.95, 117.30],   # 独流减河入海口附近
    # 东南部
    [38.80, 117.30],   # 大港油田北
    [38.70, 117.20],   # 独流减河南
    # 南部 - 滹沱河/子牙河分界
    [38.60, 117.00],   # 沧州西北
    [38.50, 116.80],   # 献县附近
    [38.40, 116.50],   # 武强北
    [38.35, 116.20],   # 安平北
    [38.35, 115.90],   # 深泽北
    [38.40, 115.60],   # 安国南
    [38.45, 115.30],   # 定州南
    # 西南部 - 太行山东麓
    [38.55, 115.00],   # 曲阳附近
    [38.70, 114.80],   # 阜平东
    [38.85, 114.60],   # 阜平西
    [39.00, 114.50],   # 太行山脊
    [39.15, 114.50],   # 涞源南
    [39.35, 114.60],   # 回到起点
]

folium.Polygon(
    daging_basin_boundary,
    color="#e74c3c",
    weight=2,
    fill=True,
    fill_color="#f9e79f",
    fill_opacity=0.15,
    popup="大清河流域范围（示意）",
    tooltip="大清河流域",
    dash_array="8, 4",
).add_to(m)

# ---- 添加河流线（示意大清河水系）----
# 大清河主干流示意线
daging_river = [
    [38.85, 115.95],  # 白洋淀
    [38.85, 116.05],  # 枣林庄
    [38.83, 116.15],  # 赵王新河
    [38.88, 116.30],
    [38.93, 116.50],
    [38.97, 116.70],
    [39.00, 116.85],  # 大清河交汇
    [39.03, 116.95],
    [39.05, 117.08],  # 曹庄子
    [39.08, 117.13],  # 生产圈
]

folium.PolyLine(
    daging_river,
    color="#2e86c1",
    weight=2.5,
    opacity=0.6,
    popup="大清河主干流（示意）",
    dash_array="5, 5",
).add_to(m)

# 府河示意线
fuhe_river = [
    [38.82, 115.70],  # 望亭
    [38.84, 115.78],
    [38.86, 115.85],
    [38.87, 115.90],
    [38.87, 115.95],  # 入淀
]
folium.PolyLine(
    fuhe_river,
    color="#27ae60",
    weight=2,
    opacity=0.5,
    popup="府河（示意）",
    dash_array="3, 5",
).add_to(m)

# 孝义河示意线
xiaoyi_river = [
    [38.80, 115.75],
    [38.82, 115.82],
    [38.83, 115.88],  # 入淀
]
folium.PolyLine(
    xiaoyi_river,
    color="#27ae60",
    weight=2,
    opacity=0.5,
    popup="孝义河（示意）",
    dash_array="3, 5",
).add_to(m)

# 潴龙河示意线
zhulong_river = [
    [38.42, 115.32],  # 安国
    [38.48, 115.40],
    [38.53, 115.50],
    [38.57, 115.60],
    [38.60, 115.70],
    [38.62, 115.78],
]
folium.PolyLine(
    zhulong_river,
    color="#e67e22",
    weight=2,
    opacity=0.5,
    popup="潴龙河（示意）",
    dash_array="3, 5",
).add_to(m)

# 南拒马河示意线
nanjuma_river = [
    [39.27, 115.78],  # 定兴
    [39.22, 115.85],
    [39.17, 115.90],
    [39.12, 115.95],
    [39.08, 116.00],
]
folium.PolyLine(
    nanjuma_river,
    color="#8e44ad",
    weight=2,
    opacity=0.5,
    popup="南拒马河（示意）",
    dash_array="3, 5",
).add_to(m)

# 漕河示意线
caohe_river = [
    [38.92, 115.75],
    [38.90, 115.80],
    [38.88, 115.85],
    [38.87, 115.87],  # 入淀
]
folium.PolyLine(
    caohe_river,
    color="#1abc9c",
    weight=2,
    opacity=0.5,
    popup="漕河（示意）",
    dash_array="3, 5",
).add_to(m)

# ---- 添加图例（直接在地图上）----
legend_html = """
<div style="
    position: fixed; bottom: 30px; right: 20px; z-index: 1000;
    background: white; padding: 12px 16px; border-radius: 8px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.15);
    font-size: 13px; min-width: 160px;
    border: 1px solid #ddd;
">
    <div style="font-weight:700;margin-bottom:8px;color:#1a5276;">📍 图例</div>
    <div><span style="display:inline-block;width:10px;height:10px;background:#2e86c1;border-radius:50%;margin-right:6px;"></span> DQ监测点位</div>
    <div style="margin-top:4px;"><span style="display:inline-block;width:10px;height:10px;background:#e74c3c;border-radius:50%;margin-right:6px;"></span> 新增采样点</div>
    <div style="margin-top:4px;"><span style="display:inline-block;width:10px;height:10px;background:#27ae60;border-radius:50%;margin-right:6px;"></span> 白洋淀</div>
    <div style="margin-top:4px;"><span style="display:inline-block;width:20px;height:10px;background:#f9e79f;border:1.5px dashed #e74c3c;border-radius:2px;margin-right:6px;vertical-align:middle;"></span> 大清河流域范围</div>
    <hr style="margin:6px 0;">
    <div style="font-size:11px;color:#7f8c8d;">点击标记查看详情</div>
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))

# ===== 显示地图 =====
st.markdown('<div class="sub-header">🗺️ 交互式点位分布地图</div>', unsafe_allow_html=True)
st.caption("💡 点击地图上的标记查看点位详细信息 | 滚轮缩放 | 拖拽移动")

# 使用st_folium渲染地图
map_data = st_folium(
    m,
    width=None,
    height=600,
    returned_objects=["last_clicked"],
    key="dq_map"
)

st.markdown("---")

# ===== 点位列表 =====
tab1, tab2, tab3 = st.tabs(["📋 DQ原有点位（15个）", "📋 新增采样点（8个）", "📊 点位汇总"])

with tab1:
    st.markdown('<div class="sub-header">🔵 大清河水系原有监测点位（DQ01-DQ15）</div>', unsafe_allow_html=True)
    
    # 显示为卡片
    cols = st.columns(3)
    for i, (_, row) in enumerate(dq_df.iterrows()):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="info-card">
                <div style="font-weight:700;color:#1a5276;font-size:1.1rem;">
                    🟦 {row['编号']} {row['名称']}
                </div>
                <div style="font-size:0.85rem;color:#5d6d7e;margin-top:4px;">
                    {row['说明']}<br>
                    <span style="font-size:0.8rem;">{row['纬度']:.4f}N, {row['经度']:.4f}E</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.dataframe(dq_df, use_container_width=True, hide_index=True)

with tab2:
    st.markdown('<div class="sub-header">🔴 新增农业面源监测断面（S1-S8）</div>', unsafe_allow_html=True)
    
    cols = st.columns(2)
    for i, (_, row) in enumerate(new_df.iterrows()):
        with cols[i % 2]:
            st.markdown(f"""
            <div class="info-card" style="background:linear-gradient(135deg, #fdedec, #fadbd8);">
                <div style="font-weight:700;color:#c0392b;font-size:1.1rem;">
                    🔴 {row['编号']} {row['名称']}
                </div>
                <div style="font-size:0.85rem;color:#5d6d7e;margin-top:4px;">
                    {row['说明']}<br>
                    <span style="font-size:0.8rem;">{row['纬度']:.4f}N, {row['经度']:.4f}E</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.dataframe(new_df, use_container_width=True, hide_index=True)

with tab3:
    st.markdown('<div class="sub-header">📊 点位汇总信息</div>', unsafe_allow_html=True)
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("DQ原有点位", "15 个", delta="🔵")
    with c2:
        st.metric("新增采样点", "8 个", delta="🔴")
    with c3:
        st.metric("合计点位", "23 个", delta="📍")
    with c4:
        st.metric("覆盖水系", "大清河水系", delta="🌊")
    
    st.markdown("##### 新增采样点说明")
    st.markdown("""
    | 编号 | 名称 | 监测目的 |
    |:---:|:---|:---|
    | S1 | 府河望亭断面 | 入淀前农业控制断面，监测保定农业排水对白洋淀的影响 |
    | S2 | 孝义河入淀口断面 | 孝义河农业面源入淀控制断面 |
    | S3 | 端村灌区引水渠 | 淀西灌溉取水口，监测灌溉用水水质 |
    | S4 | 潴龙河安国市区段 | 上游农业源断面，监测农药源头输入 |
    | S5 | 南拒马河定兴城区段 | 北支农业控制断面，监测北支农业面源 |
    | S6 | 雄县鄚州镇农田退水沟 | 淀东退水点位，监测农田退水水质 |
    | S7 | 漕河入淀口断面 | 漕河农业面源入淀控制断面 |
    | S8 | 枣林庄枢纽出淀断面 | 白洋淀出流控制断面，监测淀区水质输出 |
    """)
    
    # 合并数据下载
    all_df = pd.concat([
        dq_df.assign(类型="DQ原有点位"),
        new_df.assign(类型="新增采样点")
    ], ignore_index=True)
    
    csv = all_df.to_csv(index=False, encoding="utf-8-sig")
    st.download_button(
        "📥 下载全部点位数据 (CSV)",
        csv,
        "大清河水系采样点位.csv",
        "text/csv",
    )

# ===== 底部 =====
st.markdown("---")
st.markdown(
    '<div style="text-align:center;color:#7f8c8d;padding:0.5rem 0;">'
    '🗺️ 大清河水系水环境监测点位分布图 | '
    '🔵 DQ点位15个 + 🔴 新增采样点8个 = 📍 共23个点位'
    '</div>',
    unsafe_allow_html=True
)
