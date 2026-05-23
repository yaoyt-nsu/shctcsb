<p align="center">
  <img src="exports/readme_banner.svg" alt="SHCT Command Center Banner" width="100%" />
</p>

<h1 align="center">SHCT Command Center</h1>

<p align="center">
  <strong>学院行政、教学协同、材料处理与知识归档的 AI 工具中枢</strong><br/>
  把重复劳动压缩成一次点击，把复杂流程沉淀为稳定入口。
</p>

<p align="center">
  <a href="https://shct-nsu.streamlit.app/">
    <img src="https://static.streamlit.io/badges/streamlit_badge_svg.svg" alt="Streamlit App" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-39DFF7?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-Command%20Center-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Mission-9%20Modules%20Online-54F0A3?style=for-the-badge" alt="Mission" />
</p>

---

## 🚀 Command Deck

| System | Status | Mission |
|---|---:|---|
| **Cloud Console** | `ONLINE` | <https://shct-nsu.streamlit.app/> |
| **Main Local Port** | `8501` | 主工具箱：材料、名单、课表、预算、配色 |
| **Archive Node** | `8502` | 微信文章与资料归档，本地优先运行 |
| **Mission Modules** | `9 / 9` | 九个学院工作流模块集中调度 |
| **Core Stack** | `Python + Streamlit` | 轻量、直观、可持续扩展 |
| **Design Style** | `Cyber Ops` | 深色控制台、霓虹信号、任务矩阵 |

<p align="center">
  <a href="https://shct-nsu.streamlit.app/">
    <img src="exports/home_preview.png" alt="SHCT Command Center Preview" width="92%" />
  </a>
</p>

## ✦ 为什么它不是普通工具箱

| 能力层 | 它解决什么 | 最终效果 |
|---|---|---|
| **材料处理层** | 报告、Word、PDF、汇总材料反复拆、看、合 | 把人工预处理变成可复用按钮 |
| **数据核验层** | 名单、文件、提交记录、预算流水来回对 | 快速定位缺项、错项、重复项 |
| **教学协同层** | 课表、教师、节次、系部信息反复查 | 用缓存和检索减少翻表时间 |
| **知识归档层** | 微信文章、竞赛通知、课题资料容易散 | 沉淀为本地 Markdown 和图片资产 |
| **视觉资产层** | PPT、通知、页面配色缺少稳定参考 | 让材料视觉从能看进化到有质感 |

## 🧠 Mission Modules

| Code | Module | 场景 | 能力标签 |
|---:|---|---|---|
| `M01` | **报告评分** | 课程报告、实验报告、项目材料预处理 | `材料质量` `批量评阅` |
| `M02` | **文件比对** | 作业提交、材料收集、文件夹核验 | `缺交流水` `错名识别` |
| `M03` | **名单核对** | 报名表、汇总表、花名册交叉校验 | `名单治理` `差异定位` |
| `M04` | **Word 收割机** | 登记表、审批表、政审表批量提取 | `文档处理` `结构化汇总` |
| `M05` | **万能合并机** | 多文档、多表格归并和整包交付 | `文件整理` `归档交付` |
| `M06` | **课表查询** | 教师、系部、星期、节次快速检索 | `教学协调` `缓存检索` |
| `M07` | **微信归档** | 公众号文章、竞赛通知、课题资料沉淀 | `知识归档` `本地资产` |
| `M08` | **预算速记台账** | 学院年度预算记录、报销状态和导出 | `预算管理` `流水分析` |
| `M09` | **配色方案预览** | PPT、通知、汇报材料和页面视觉参考 | `视觉资产` `配色系统` |

## ⚡ Tech Matrix

| Component | Role | Path |
|---|---|---|
| Streamlit Console | 主控制台入口 | `hello.py` |
| Mission Pages | 九个任务页面 | `pages/` |
| Theme Engine | 深色科技感视觉系统 | `utils/ui_theme.py` |
| Config Layer | 工具配置与常量 | `config/` |
| Local Data | 课表缓存、配色数据、业务缓存 | `data/` |
| Export Bay | 预览图、报告、导出成果 | `exports/` |
| Archive App | 微信归档独立本地窗口 | `wechat_app.py` |
| Test Bay | 自动化测试 | `tests/` |

```text
SHCT Command Center
├─ Cloud Console      https://shct-nsu.streamlit.app/
├─ Local Console      http://localhost:8501
├─ Archive Node       http://localhost:8502
└─ Mission Modules    M01 → M09
```

## 🛰️ Quick Launch

### Cloud

```text
https://shct-nsu.streamlit.app/
```

### Local

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
streamlit run hello.py
```

### Windows 双击启动

```text
启动主工具箱.bat
启动微信归档窗口.bat
```

## 🔐 Data Boundary

| 数据类型 | 推荐运行方式 | 原因 |
|---|---|---|
| 公开演示、轻量页面 | Streamlit Cloud | 快速访问、无需安装 |
| 学院内部表格、预算流水 | 本地运行 | 数据不出本机，更容易管控 |
| 微信文章抓取、图片归档 | 本地运行 | 依赖本地浏览器和文件系统 |
| 密钥、账号、token | 不进仓库 | 避免泄露和误提交 |

## 🧭 Philosophy

教育现场真正缺的不是更多表格，而是更少的重复劳动。  
SHCT Command Center 的目标很直接：让机器接住繁琐，让人保留判断；让流程变短，让协作变稳；让每一次材料、数据和信息处理，都留下下一次复用的路径。

## License

MIT License
