import streamlit as st

from utils.ui_theme import apply_global_theme


st.set_page_config(
    page_title="行政 AI 工作台",
    page_icon="🐾",
    layout="wide",
)

apply_global_theme()

st.markdown(
    """
    <section class="admin-hero">
      <div class="hero-kicker">YAOYAO'S ADMIN SPACE</div>
      <div class="hero-title">行政 AI 工作台</div>
      <div class="hero-copy">
        面向学院日常事务的轻量工具箱：材料处理、数据核对、课表查询、预算台账和微信归档集中在一个稳定入口。
      </div>
      <div class="hero-side">
        <div class="hero-side-title">今日原则</div>
        <div class="hero-side-line">深思熟虑想不通，三思而后全不行。</div>
      </div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="section-label">CORE TOOLS</div>', unsafe_allow_html=True)

tools = [
    {
        "title": "报告评分",
        "desc": "辅助检查材料结构、表达和完成度，适合初稿打磨与批量评阅前的预处理。",
        "tag": "材料质量",
        "created": "2025_12_12",
        "page": "pages/1_1、📝_报告评分.py",
    },
    {
        "title": "文件比对",
        "desc": "快速发现两个文件之间的差异，减少人工逐行核对的时间。",
        "tag": "核对校验",
        "created": "2025_12_12",
        "page": "pages/2_2、🔍_文件比对.py",
    },
    {
        "title": "名单核对",
        "desc": "处理名单、报名表、汇总表之间的匹配与遗漏问题。",
        "tag": "名单治理",
        "created": "2025_12_12",
        "page": "pages/3_3、✅_名单核对.py",
    },
    {
        "title": "Word 收割机",
        "desc": "从 Word 材料中提取、整理和汇总内容，适合行政材料批处理。",
        "tag": "文档处理",
        "created": "2025_12_17",
        "page": "pages/4_4、🌾_word收割机.py",
    },
    {
        "title": "万能合并机",
        "desc": "把分散文件合成更便于归档、转交和复核的结果。",
        "tag": "文件整理",
        "created": "2025_12_18",
        "page": "pages/5_5、🧰_万能合并机.py",
    },
    {
        "title": "课表查询",
        "desc": "查询课表缓存数据，支持日常协调、教室和教学安排确认。",
        "tag": "教学协调",
        "created": "2026_04_30",
        "page": "pages/6_6、📚_课表查询.py",
    },
    {
        "title": "微信归档",
        "desc": "把微信文章和网页内容沉淀为可复用资料，减少信息流失。",
        "tag": "知识归档",
        "created": "2026_05_04",
        "page": "pages/7_7、📥_wechat归档.py",
    },
    {
        "title": "预算速记台账",
        "desc": "记录支出、查看分类预算和导出流水，服务学院预算过程管理。",
        "tag": "预算管理",
        "created": "2026_05_16",
        "page": "pages/8_8、💰_预算速记台账.py",
    },
    {
        "title": "配色方案预览",
        "desc": "查看沉淀的配色组合，为 PPT、通知和页面视觉提供参考。",
        "tag": "视觉资产",
        "created": "2026_05_17",
        "page": "pages/9_9、🎨_配色方案预览.py",
    },
]

for row_start in range(0, len(tools), 3):
    cols = st.columns(3)
    for col, tool in zip(cols, tools[row_start:row_start + 3]):
        with col:
            st.markdown(
                f"""
                <div class="tool-card">
                  <div class="tool-head">
                    <div class="tool-title">{tool["title"]}</div>
                    <div class="tool-date">{tool["created"]}</div>
                  </div>
                  <div class="tool-meta">{tool["desc"]}</div>
                  <div class="tool-tag">{tool["tag"]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.page_link(tool["page"], label=f"进入 {tool['title']}")

st.markdown(
    '<div class="quote-strip">“前方没有胜利，挺住意味一切。”</div>',
    unsafe_allow_html=True,
)
