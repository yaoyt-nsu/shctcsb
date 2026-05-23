import base64
from pathlib import Path

import streamlit as st

from utils.ui_theme import apply_global_theme


def image_as_data_uri(path: str) -> str:
    image_path = Path(path)
    if not image_path.exists():
        return ""
    encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


st.set_page_config(
    page_title="SHCT Command Center",
    page_icon="⚡",
    layout="wide",
)

apply_global_theme()

home_preview = image_as_data_uri("exports/home_preview.png")

st.markdown(
    f"""
    <section class="command-hero">
      <div class="hero-grid"></div>
      <div class="hero-copy-block">
        <div class="hero-kicker">SHCT · NSU · AI OPERATIONS</div>
        <div class="hero-title">学院行政智能中枢</div>
        <div class="hero-copy">
          面向学院日常事务的高效率工具矩阵：材料处理、数据核对、课表查询、预算台账、微信归档与视觉资产统一接入。
          把重复劳动压缩成一次点击，把复杂流程沉淀为稳定入口。
        </div>
        <div class="hero-actions">
          <a class="hero-link primary-link" href="https://shct-nsu.streamlit.app/" target="_blank">进入线上版</a>
          <span class="hero-link ghost-link">Local Port 8501</span>
        </div>
      </div>
      <div class="hero-visual" aria-label="首页预览">
        <div class="visual-topline">
          <span></span><span></span><span></span>
          <strong>COMMAND VIEW</strong>
        </div>
        <img src="{home_preview}" alt="SHCT Command Center preview" />
        <div class="signal-row">
          <div><strong>9</strong><span>Tools Online</span></div>
          <div><strong>8501</strong><span>Main Console</span></div>
          <div><strong>8502</strong><span>Archive Node</span></div>
        </div>
      </div>
    </section>

    <section class="status-band">
      <div class="status-item"><span>MODE</span><strong>Campus Ops</strong></div>
      <div class="status-item"><span>STACK</span><strong>Python · Streamlit</strong></div>
      <div class="status-item"><span>CLOUD</span><strong>shct-nsu.streamlit.app</strong></div>
      <div class="status-item"><span>PRINCIPLE</span><strong>把时间还给教育现场</strong></div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-heading">
      <div>
        <div class="section-label">MISSION MODULES</div>
        <h2>九个工具，一个学院级工作流入口</h2>
      </div>
      <p>每个模块都对应真实行政、教学或知识管理场景，能本地处理的优先本地处理，能沉淀流程的尽量沉淀为按钮。</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tools = [
    {
        "title": "报告评分",
        "desc": "辅助检查材料结构、表达和完成度，适合初稿打磨与批量评阅前的预处理。",
        "tag": "材料质量",
        "created": "2025_12_12",
        "page": "pages/1_1、📝_报告评分.py",
        "code": "M01",
        "accent": "cyan",
    },
    {
        "title": "文件比对",
        "desc": "快速发现文件、名单与提交材料之间的差异，减少人工逐行核对。",
        "tag": "核对校验",
        "created": "2025_12_12",
        "page": "pages/2_2、🔍_文件比对.py",
        "code": "M02",
        "accent": "amber",
    },
    {
        "title": "名单核对",
        "desc": "处理名单、报名表、汇总表之间的匹配、遗漏和交叉确认。",
        "tag": "名单治理",
        "created": "2025_12_12",
        "page": "pages/3_3、✅_名单核对.py",
        "code": "M03",
        "accent": "green",
    },
    {
        "title": "Word 收割机",
        "desc": "从 Word 材料中提取、整理和汇总内容，适合行政材料批处理。",
        "tag": "文档处理",
        "created": "2025_12_17",
        "page": "pages/4_4、🌾_word收割机.py",
        "code": "M04",
        "accent": "magenta",
    },
    {
        "title": "万能合并机",
        "desc": "把分散文件合成便于归档、转交和复核的结果，降低整理成本。",
        "tag": "文件整理",
        "created": "2025_12_18",
        "page": "pages/5_5、🧰_万能合并机.py",
        "code": "M05",
        "accent": "cyan",
    },
    {
        "title": "课表查询",
        "desc": "查询课表缓存数据，支持日常协调、教室和教学安排确认。",
        "tag": "教学协调",
        "created": "2026_04_30",
        "page": "pages/6_6、📚_课表查询.py",
        "code": "M06",
        "accent": "green",
    },
    {
        "title": "微信归档",
        "desc": "把微信文章和网页内容沉淀为可复用资料，减少信息流失。",
        "tag": "知识归档",
        "created": "2026_05_04",
        "page": "pages/7_7、📥_wechat归档.py",
        "code": "M07",
        "accent": "amber",
    },
    {
        "title": "预算速记台账",
        "desc": "记录支出、查看分类预算和导出流水，服务学院预算过程管理。",
        "tag": "预算管理",
        "created": "2026_05_16",
        "page": "pages/8_8、💰_预算速记台账.py",
        "code": "M08",
        "accent": "magenta",
    },
    {
        "title": "配色方案预览",
        "desc": "查看沉淀的配色组合，为 PPT、通知和页面视觉提供参考。",
        "tag": "视觉资产",
        "created": "2026_05_17",
        "page": "pages/9_9、🎨_配色方案预览.py",
        "code": "M09",
        "accent": "cyan",
    },
]

for row_start in range(0, len(tools), 3):
    cols = st.columns(3)
    for col, tool in zip(cols, tools[row_start:row_start + 3]):
        with col:
            st.markdown(
                f"""
                <div class="tool-card {tool["accent"]}">
                  <div class="tool-head">
                    <div class="tool-code">{tool["code"]}</div>
                    <div class="tool-date">{tool["created"]}</div>
                  </div>
                  <div class="tool-title">{tool["title"]}</div>
                  <div class="tool-meta">{tool["desc"]}</div>
                  <div class="tool-footer">
                    <span class="tool-tag">{tool["tag"]}</span>
                    <span class="tool-pulse">READY</span>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.page_link(tool["page"], label=f"进入 {tool['title']}")

st.markdown(
    """
    <section class="quote-strip">
      <div>“不是把人变成机器，而是把机器调到人该省力的位置。”</div>
      <span>SHCT Command Center</span>
    </section>
    """,
    unsafe_allow_html=True,
)
