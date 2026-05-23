"""生成《情绪地图与用户体验地图_深度调研报告》PDF"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.cidfonts import UnicodeCIDFont

# ── 字体注册 ──
FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont('SimHei', os.path.join(FONT_DIR, 'simhei.ttf')))
pdfmetrics.registerFont(TTFont('SimSun', os.path.join(FONT_DIR, 'simsun.ttc')))
pdfmetrics.registerFont(TTFont('SimKai', os.path.join(FONT_DIR, 'simkai.ttf')))
pdfmetrics.registerFont(TTFont('SourceHanSerif', os.path.join(FONT_DIR, 'Source Han Serif SC Heavy (TrueType).ttf')))
pdfmetrics.registerFont(TTFont('MSYH', os.path.join(FONT_DIR, 'msyh.ttc')))

# ── 配色方案 ──
COLOR_PRIMARY = HexColor('#1a365d')      # 深蓝 - 主标题
COLOR_SECONDARY = HexColor('#2c5282')    # 中蓝 - 二级标题
COLOR_TERTIARY = HexColor('#2b6cb0')     # 浅蓝 - 三级标题
COLOR_ACCENT = HexColor('#3182ce')       # 亮蓝 - 强调
COLOR_BODY = HexColor('#1a202c')         # 深灰 - 正文
COLOR_LIGHT = HexColor('#4a5568')        # 中灰 - 次要文字
COLOR_BG_LIGHT = HexColor('#ebf4ff')     # 浅蓝背景
COLOR_BG_TABLE_HEAD = HexColor('#2c5282')
COLOR_BG_TABLE_ALT = HexColor('#f7fafc')
COLOR_BORDER = HexColor('#cbd5e0')
COLOR_QUOTE_BG = HexColor('#fffbeb')     # 引用背景
COLOR_QUOTE_BORDER = HexColor('#d69e2e') # 引用边框

# ── 页面设置 ──
PAGE_W, PAGE_H = A4
LEFT_MARGIN = 25 * mm
RIGHT_MARGIN = 25 * mm
TOP_MARGIN = 25 * mm
BOTTOM_MARGIN = 25 * mm

# ── 段落样式 ──
styles = {}

styles['cover_title'] = ParagraphStyle(
    'CoverTitle', fontName='SourceHanSerif', fontSize=28,
    leading=40, alignment=TA_CENTER, textColor=COLOR_PRIMARY,
    spaceAfter=8 * mm
)
styles['cover_subtitle'] = ParagraphStyle(
    'CoverSubtitle', fontName='MSYH', fontSize=12,
    leading=18, alignment=TA_CENTER, textColor=COLOR_LIGHT,
    spaceAfter=4 * mm
)
styles['cover_meta'] = ParagraphStyle(
    'CoverMeta', fontName='MSYH', fontSize=10,
    leading=16, alignment=TA_CENTER, textColor=COLOR_LIGHT,
)
styles['h1'] = ParagraphStyle(
    'H1', fontName='SimHei', fontSize=18,
    leading=28, textColor=COLOR_PRIMARY,
    spaceBefore=12 * mm, spaceAfter=6 * mm,
    borderPadding=(0, 0, 2 * mm, 0),
)
styles['h2'] = ParagraphStyle(
    'H2', fontName='SimHei', fontSize=14,
    leading=22, textColor=COLOR_SECONDARY,
    spaceBefore=8 * mm, spaceAfter=4 * mm,
)
styles['h3'] = ParagraphStyle(
    'H3', fontName='SimHei', fontSize=12,
    leading=18, textColor=COLOR_TERTIARY,
    spaceBefore=5 * mm, spaceAfter=3 * mm,
)
styles['body'] = ParagraphStyle(
    'Body', fontName='SimSun', fontSize=10.5,
    leading=18, textColor=COLOR_BODY,
    alignment=TA_JUSTIFY, firstLineIndent=21,
    spaceAfter=2 * mm,
)
styles['body_no_indent'] = ParagraphStyle(
    'BodyNoIndent', fontName='SimSun', fontSize=10.5,
    leading=18, textColor=COLOR_BODY,
    alignment=TA_JUSTIFY, spaceAfter=2 * mm,
)
styles['quote'] = ParagraphStyle(
    'Quote', fontName='SimKai', fontSize=10,
    leading=17, textColor=COLOR_LIGHT,
    leftIndent=8 * mm, rightIndent=4 * mm,
    spaceBefore=3 * mm, spaceAfter=3 * mm,
    borderPadding=(3 * mm, 3 * mm, 3 * mm, 3 * mm),
    borderColor=COLOR_QUOTE_BORDER, borderWidth=0,
    backColor=COLOR_QUOTE_BG, borderRadius=2,
)
styles['bullet'] = ParagraphStyle(
    'Bullet', fontName='SimSun', fontSize=10.5,
    leading=17, textColor=COLOR_BODY,
    leftIndent=8 * mm, bulletIndent=3 * mm,
    spaceAfter=1.5 * mm,
)
styles['sub_bullet'] = ParagraphStyle(
    'SubBullet', fontName='SimSun', fontSize=10,
    leading=16, textColor=COLOR_BODY,
    leftIndent=14 * mm, bulletIndent=9 * mm,
    spaceAfter=1 * mm,
)
styles['table_head'] = ParagraphStyle(
    'TableHead', fontName='SimHei', fontSize=9.5,
    leading=14, textColor=white, alignment=TA_CENTER,
)
styles['table_cell'] = ParagraphStyle(
    'TableCell', fontName='SimSun', fontSize=9,
    leading=14, textColor=COLOR_BODY,
)
styles['table_cell_center'] = ParagraphStyle(
    'TableCellCenter', fontName='SimSun', fontSize=9,
    leading=14, textColor=COLOR_BODY, alignment=TA_CENTER,
)
styles['caption'] = ParagraphStyle(
    'Caption', fontName='SimKai', fontSize=9,
    leading=14, textColor=COLOR_LIGHT, alignment=TA_CENTER,
    spaceBefore=2 * mm, spaceAfter=4 * mm,
)
styles['toc_item'] = ParagraphStyle(
    'TOCItem', fontName='MSYH', fontSize=10.5,
    leading=20, textColor=COLOR_BODY, leftIndent=4 * mm,
    spaceAfter=1.5 * mm,
)
styles['footer'] = ParagraphStyle(
    'Footer', fontName='MSYH', fontSize=8,
    leading=12, textColor=COLOR_LIGHT, alignment=TA_CENTER,
)
styles['small'] = ParagraphStyle(
    'Small', fontName='SimSun', fontSize=9,
    leading=15, textColor=COLOR_LIGHT,
    spaceAfter=1.5 * mm,
)


# ── 辅助函数 ──
def h1(text):
    return Paragraph(text, styles['h1'])

def h2(text):
    return Paragraph(text, styles['h2'])

def h3(text):
    return Paragraph(text, styles['h3'])

def p(text):
    return Paragraph(text, styles['body'])

def pni(text):
    return Paragraph(text, styles['body_no_indent'])

def quote(text):
    return Paragraph(text, styles['quote'])

def bullet(text):
    return Paragraph(f'<bullet>&bull;</bullet>{text}', styles['bullet'])

def sub_bullet(text):
    return Paragraph(f'<bullet>&#8211;</bullet>{text}', styles['sub_bullet'])

def small(text):
    return Paragraph(text, styles['small'])

def spacer(h=3):
    return Spacer(1, h * mm)

def hr():
    return HRFlowable(width='100%', thickness=0.5, color=COLOR_BORDER, spaceAfter=4*mm, spaceBefore=2*mm)


def make_table(headers, rows, col_widths=None):
    """创建美观的表格"""
    avail_w = PAGE_W - LEFT_MARGIN - RIGHT_MARGIN
    if col_widths is None:
        n = len(headers)
        col_widths = [avail_w / n] * n

    data = [[Paragraph(h, styles['table_head']) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), styles['table_cell']) for c in row])

    t = Table(data, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ('BACKGROUND', (0, 0), (-1, 0), COLOR_BG_TABLE_HEAD),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'SimHei'),
        ('FONTSIZE', (0, 0), (-1, 0), 9.5),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, COLOR_BORDER),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]
    # 交替行背景
    for i in range(1, len(data)):
        if i % 2 == 0:
            style_cmds.append(('BACKGROUND', (0, i), (-1, i), COLOR_BG_TABLE_ALT))

    t.setStyle(TableStyle(style_cmds))
    return t


def make_4box(items):
    """创建四象限图（用表格模拟）"""
    avail_w = PAGE_W - LEFT_MARGIN - RIGHT_MARGIN
    half = avail_w / 2

    label_style = ParagraphStyle('BoxLabel', fontName='SimHei', fontSize=10, leading=14, textColor=COLOR_PRIMARY)
    text_style = ParagraphStyle('BoxText', fontName='SimSun', fontSize=9, leading=14, textColor=COLOR_BODY)

    data = [
        [Paragraph(f'<b>{items[0][0]}</b><br/>{items[0][1]}', text_style),
         Paragraph(f'<b>{items[1][0]}</b><br/>{items[1][1]}', text_style)],
        [Paragraph(f'<b>{items[2][0]}</b><br/>{items[2][1]}', text_style),
         Paragraph(f'<b>{items[3][0]}</b><br/>{items[3][1]}', text_style)],
    ]

    t = Table(data, colWidths=[half, half], rowHeights=[55*mm, 55*mm])
    t.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 1, COLOR_ACCENT),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('BACKGROUND', (0, 0), (0, 0), HexColor('#ebf8ff')),
        ('BACKGROUND', (1, 0), (1, 0), HexColor('#fefcbf')),
        ('BACKGROUND', (0, 1), (0, 1), HexColor('#c6f6d5')),
        ('BACKGROUND', (1, 1), (1, 1), HexColor('#fed7d7')),
    ]))
    return t


# ── 页眉页脚 ──
def header_footer(canvas, doc):
    canvas.saveState()
    # 页眉线
    canvas.setStrokeColor(COLOR_BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(LEFT_MARGIN, PAGE_H - 18*mm, PAGE_W - RIGHT_MARGIN, PAGE_H - 18*mm)
    # 页眉文字
    canvas.setFont('MSYH', 7.5)
    canvas.setFillColor(COLOR_LIGHT)
    canvas.drawString(LEFT_MARGIN, PAGE_H - 16*mm, '情绪地图与用户体验地图 · 深度调研报告')
    # 页脚
    canvas.line(LEFT_MARGIN, BOTTOM_MARGIN - 5*mm, PAGE_W - RIGHT_MARGIN, BOTTOM_MARGIN - 5*mm)
    canvas.drawCentredString(PAGE_W / 2, BOTTOM_MARGIN - 12*mm, f'— {doc.page} —')
    canvas.restoreState()

def first_page(canvas, doc):
    """封面不加页眉页脚"""
    pass


# ── 构建文档 ──
def build_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path, pagesize=A4,
        leftMargin=LEFT_MARGIN, rightMargin=RIGHT_MARGIN,
        topMargin=TOP_MARGIN, bottomMargin=BOTTOM_MARGIN,
    )

    story = []
    avail_w = PAGE_W - LEFT_MARGIN - RIGHT_MARGIN

    # ═══════════════ 封面 ═══════════════
    story.append(Spacer(1, 45 * mm))
    story.append(Paragraph('情绪地图与用户体验地图', styles['cover_title']))
    story.append(Paragraph('深度调研报告', ParagraphStyle(
        'CoverTitle2', fontName='SourceHanserif', fontSize=20,
        leading=30, alignment=TA_CENTER, textColor=COLOR_SECONDARY,
        spaceAfter=12 * mm
    )))
    story.append(HRFlowable(width='60%', thickness=1.5, color=COLOR_ACCENT, spaceAfter=8*mm, spaceBefore=4*mm))
    story.append(Paragraph('Empathy Map · Customer Journey Map · Service Blueprint · Experience Map', styles['cover_subtitle']))
    story.append(Spacer(1, 15 * mm))
    story.append(Paragraph('调研日期：2026 年 5 月 23 日', styles['cover_meta']))
    story.append(Paragraph('信息来源：Nielsen Norman Group · Wikipedia · Strategyzer · Stanford d.school', styles['cover_meta']))
    story.append(PageBreak())

    # ═══════════════ 目录 ═══════════════
    story.append(h1('目 录'))
    story.append(hr())
    toc_items = [
        '一、概念澄清：先搞清楚在说什么',
        '二、Empathy Map（同理心地图 / 共情地图）',
        '三、Customer Journey Map（用户体验地图 / 客户旅程地图）',
        '四、Service Blueprint（服务蓝图）',
        '五、Experience Map（体验地图）',
        '六、四种工具横向对比',
        '七、实战案例',
        '八、工具与模板资源',
        '九、常见误区与避坑指南',
        '十、如何选择适合你的工具',
        '十一、参考文献',
    ]
    for i, item in enumerate(toc_items):
        story.append(Paragraph(f'{item}', styles['toc_item']))
    story.append(PageBreak())

    # ═══════════════ 一、概念澄清 ═══════════════
    story.append(h1('一、概念澄清：先搞清楚在说什么'))
    story.append(hr())
    story.append(p('"情绪地图"这个词在中文语境下存在严重的混淆。它实际上对应了几个不同的英文工具，各有各的用途。先把它们理清楚：'))
    story.append(spacer(2))

    story.append(make_table(
        ['中文常用名', '英文原名', '核心问题'],
        [
            ['同理心地图 / 共情地图', 'Empathy Map', '用户在想什么、感受什么？'],
            ['用户体验地图 / 客户旅程地图', 'Customer Journey Map', '用户经历了什么？每一步感受如何？'],
            ['服务蓝图', 'Service Blueprint', '企业内部需要什么来支撑这个体验？'],
            ['体验地图', 'Experience Map', '一个普通人完成某件事的通用体验是什么？'],
        ],
        col_widths=[avail_w*0.28, avail_w*0.32, avail_w*0.40]
    ))
    story.append(spacer(3))

    story.append(quote('一句话区分：Empathy Map 是一张"人物特写"，Journey Map 是一部"体验纪录片"，Service Blueprint 是一份"后台施工图"，Experience Map 是一个"通用行为模型"。'))

    # ═══════════════ 二、Empathy Map ═══════════════
    story.append(h1('二、Empathy Map（同理心地图 / 共情地图）'))

    story.append(h2('2.1 定义'))
    story.append(quote('"An empathy map is a collaborative visualization used to articulate what we know about a particular type of user. It externalizes knowledge about users in order to 1) create a shared understanding of user needs, and 2) aid in decision making." —— Nielsen Norman Group'))
    story.append(p('翻译成人话：<b>同理心地图就是把团队对用户的所有了解，用一张图"倒出来"，让大家对"用户到底是什么样的人"形成共识。</b>'))
    story.append(p('它不是数据分析工具，而是"换位思考"的可视化。你不需要精确的数字，你需要的是——如果我是这个人，我会怎么想、怎么说、怎么做、怎么感受？'))

    story.append(h2('2.2 起源'))
    story.append(bullet('<b>发明者</b>：Dave Gray，XPLANE 公司创始人，约 2010 年提出'))
    story.append(bullet('<b>学术背景</b>：根植于 Design Thinking（设计思维）方法论，被 Stanford d.school 采纳为"共情阶段"的核心工具'))
    story.append(bullet('<b>后续演化</b>：Alex Osterwalder 在 Strategyzer 的 Business Model Canvas / Value Proposition Canvas 中将其整合为商业分析的基础工具'))
    story.append(bullet('<b>扩展版本</b>：从最初的四象限扩展为六象限，增加了 See（看到）和 Hear（听到）两个维度'))

    story.append(h2('2.3 核心结构：四象限模型'))
    story.append(p('经典四象限模型以用户为中心，分别从四个维度刻画用户画像：'))
    story.append(spacer(2))

    story.append(make_4box([
        ('SAYS（说）', '用户在访谈中直接说出的原话。\n例："我不太确定该怎么操作"'),
        ('THINKS（想）', '用户内心的想法，可能不愿直言。\n例："是不是我太笨了才不会用"'),
        ('DOES（做）', '用户的具体行为和可观察的动作。\n例：反复刷新页面、货比三家'),
        ('FEELS（感受）', '用户的情绪状态。\n例：困惑——太多矛盾的价格信息'),
    ]))
    story.append(Paragraph('Empathy Map 经典四象限模型', styles['caption']))

    story.append(p('四象限之间可能出现矛盾——用户说"我很满意"但行为上反复刷新页面。这种不一致恰恰是发现深层洞察的切入点。'))
    story.append(p('扩展版本在四象限基础上增加了 <b>See（看到）</b>——用户在环境中看到了什么，以及 <b>Hear（听到）</b>——用户从朋友、媒体那里听到了什么。更深层维度还包括 <b>Pains（痛点）</b>和 <b>Gains（收益/期望）</b>。'))

    story.append(h2('2.4 使用步骤'))
    steps = [
        ('<b>明确范围</b>', '确定映射单个用户还是聚合用户画像；明确目的是团队对齐还是分析访谈记录'),
        ('<b>收集数据</b>', '用户访谈（最核心）、田野观察、日记研究、定性问卷、客服记录'),
        ('<b>独立填充</b>', '团队成员各自阅读研究材料，针对四个象限分别写便利贴。先独立思考，再集体讨论——避免从众效应'),
        ('<b>汇聚归类</b>', '集体将相似便利贴聚类命名，讨论哪些主题跨象限重复出现、哪些仅限单一象限、存在哪些认知空白'),
        ('<b>挖掘洞察</b>', '重点关注象限间的矛盾（言行不一致）、空白象限（认知盲区）、跨象限模式（核心体验）'),
        ('<b>持续迭代</b>', '同理心地图不是一次性产物。随着新研究积累，回头更新地图，移除过时内容'),
    ]
    for i, (title, desc) in enumerate(steps, 1):
        story.append(Paragraph(f'<bullet>{i}.</bullet>{title}——{desc}', styles['bullet']))

    story.append(h2('2.5 与用户画像（Persona）的关系'))
    story.append(bullet('单个用户的同理心地图 → 来自一次访谈记录'))
    story.append(bullet('多个用户的同理心地图 → 聚合提炼共性 → 成为 <b>创建 Persona 的起点</b>'))
    story.append(bullet('但同理心地图 <b>不能替代 Persona</b>——它是以有组织、具同理心的方式可视化对某类用户的认知'))

    # ═══════════════ 三、Journey Map ═══════════════
    story.append(PageBreak())
    story.append(h1('三、Customer Journey Map（用户体验地图）'))

    story.append(h2('3.1 定义'))
    story.append(quote('"A journey map is a visualization of the process that a person goes through in order to accomplish a goal." —— Nielsen Norman Group'))
    story.append(p('翻译成人话：<b>用户体验地图就是把用户从"产生念头"到"完成目标"的全过程，按时间线画出来，标出每一步他做了什么、想了什么、感受如何。</b>'))
    story.append(p('它回答的核心问题是：<b>用户在什么阶段、遇到什么、感受如何、哪里痛了、哪里爽了？</b>'))

    story.append(h2('3.2 起源'))
    story.append(bullet('<b>先驱者</b>：Ron Zemke 和 Chip Bell 最早提出客户旅程的概念'))
    story.append(bullet('<b>发展</b>：从最初用于可视化无形服务（如酒店、航空），扩展到数字化产品的全链路体验分析'))
    story.append(bullet('<b>现状</b>：已成为服务设计（Service Design）和客户体验管理（CX）领域最广泛使用的工具之一'))

    story.append(h2('3.3 核心组成部分'))
    story.append(p('NNGroup 明确定义了旅程地图的五个必备要素：'))
    story.append(spacer(2))

    story.append(make_table(
        ['要素', '说明', '举例'],
        [
            ['Actor（行动者）', '经历这段旅程的人，即目标用户画像', '"小王，28岁，第一次网购生鲜"'],
            ['Scenario + Expectations', '用户要完成什么目标', '"想在30分钟内买到新鲜蔬菜送到家"'],
            ['Journey Phases（阶段）', '高阶的体验阶段划分', '发现 → 尝试 → 购买 → 使用 → 售后'],
            ['Actions / Mindsets / Emotions', '每个阶段的具体内容', '搜索比价、担心质量、下单后焦虑等待'],
            ['Opportunities（机会点）', '基于发现的改进方向', '"在配送环节提供实时温度监控"'],
        ],
        col_widths=[avail_w*0.24, avail_w*0.36, avail_w*0.40]
    ))

    story.append(h2('3.4 旅程地图的视觉结构'))
    story.append(p('标准布局从上到下包含：用户信息层 → 阶段行为层 → 情感曲线层 → 机会点层。'))
    story.append(p('<b>情感曲线是旅程地图的灵魂</b>——它用一条折线直观展示用户情绪的起伏，让"哪里痛"一目了然。'))

    # 情感曲线示意
    curve_data = [
        ['阶段', '浏览', '下单', '等待', '收货', '评价'],
        ['情感', '期待 ↗', '满意 →', '焦虑 ↗↗', '失望 ↘', '无奈 ↘'],
        ['行为', '比价选品', '填写地址', '反复查看物流', '开箱对比', '犹豫投诉'],
    ]
    story.append(make_table(
        curve_data[0],
        list(zip(curve_data[1], curve_data[2])),
        col_widths=[avail_w*0.14] + [avail_w*0.172]*5
    ))
    story.append(Paragraph('旅程地图各阶段内容示意', styles['caption']))

    story.append(h2('3.5 创建步骤'))

    phases = [
        ('研究阶段', ['用户访谈、问卷调查', '用户行为数据分析', '客服记录和用户反馈分析', '利益相关者访谈（业务方、运营、客服）']),
        ('定义阶段', ['创建用户画像（Persona）', '确定旅程范围和关键阶段', '明确要解决的核心问题']),
        ('可视化阶段', ['绘制情感曲线', '标注痛点和机会点', '整合各触点信息']),
        ('分析与行动阶段', ['识别关键改进点', '制定优化策略和优先级', '跨团队对齐共识']),
    ]
    for phase_name, items in phases:
        story.append(Paragraph(f'<b>{phase_name}</b>', styles['body_no_indent']))
        for item in items:
            story.append(sub_bullet(item))
        story.append(spacer(1))

    story.append(h2('3.6 "4Es" 框架'))
    story.append(p('一个实用的四阶段理解框架：'))
    story.append(spacer(2))
    story.append(make_table(
        ['阶段', '含义', '用户心理'],
        [
            ['Exploration（探索）', '决策前的信息搜集', '"有什么选择？哪个适合我？"'],
            ['Expectation（期望）', '决策后、体验前的预期', '"我选对了吗？应该会不错吧"'],
            ['Experience（体验）', '实际使用服务的过程', '"真的好用吗？和预期一样吗？"'],
            ['Evaluation（评价）', '体验后的总结和传播', '"值不值？要不要推荐给朋友？"'],
        ],
        col_widths=[avail_w*0.25, avail_w*0.30, avail_w*0.45]
    ))

    story.append(h2('3.7 核心价值'))
    story.append(bullet('<b>迫使团队建立统一认知</b>：打破部门壁垒，让所有人对"用户经历了什么"形成一致理解'))
    story.append(bullet('<b>用记忆深刻的方式传递用户洞察</b>：比数据报告更有感染力，更容易推动决策'))

    # ═══════════════ 四、Service Blueprint ═══════════════
    story.append(PageBreak())
    story.append(h1('四、Service Blueprint（服务蓝图）'))

    story.append(h2('4.1 定义'))
    story.append(quote('"A service blueprint is a diagram that visualizes the relationships between different service components — people, props (physical or digital evidence), and processes — that are directly tied to touchpoints in a specific customer journey." —— Nielsen Norman Group'))
    story.append(p('翻译成人话：<b>服务蓝图是用户体验地图的"第二部分"——它从企业内部视角出发，画出支撑用户体验所需的所有人、物和流程。</b>'))

    story.append(h2('4.2 核心结构'))
    story.append(spacer(2))
    bp_data = [
        ['层次', '内容', '说明'],
        ['Customer Actions', '客户行为', '客户为达成目标所执行的步骤、选择与互动'],
        ['Frontstage Actions', '前台行为', '直接在客户视野内发生的行为（人际或人机交互）'],
        ['Backstage Actions', '后台行为', '幕后支持前台运作的步骤与活动'],
        ['Processes', '内部流程', '支撑员工交付服务的内部步骤与交互'],
    ]
    story.append(make_table(
        bp_data[0], bp_data[1:],
        col_widths=[avail_w*0.25, avail_w*0.18, avail_w*0.57]
    ))
    story.append(spacer(2))

    story.append(p('三条关键分界线：'))
    story.append(bullet('<b>互动线（Line of Interaction）</b>：客户与组织之间的直接接触'))
    story.append(bullet('<b>可见线（Line of Visibility）</b>：区分客户能看见和看不见的部分'))
    story.append(bullet('<b>内部互动线（Line of Internal Interaction）</b>：区分直接服务客户的人和纯内部支持人员'))

    story.append(h2('4.3 与 Journey Map 的关系'))
    story.append(p('NNGroup 明确指出：<b>Service Blueprint 是 Journey Map 的"第二部分"</b>。'))
    story.append(spacer(2))
    story.append(make_table(
        ['维度', 'Journey Map', 'Service Blueprint'],
        [
            ['视角', '外部（客户视角）', '内部（组织运作视角）'],
            ['回答的问题', '用户经历了什么？', '企业内部需要什么来支撑这个体验？'],
            ['内容', '用户触点、体验阶段、情绪变化', '前台/后台流程、资源依赖、跨部门协作'],
            ['擅长发现', '用户痛点和机会点', '系统性问题的根源、跨部门依赖'],
        ],
        col_widths=[avail_w*0.18, avail_w*0.41, avail_w*0.41]
    ))

    # ═══════════════ 五、Experience Map ═══════════════
    story.append(h1('五、Experience Map（体验地图）'))

    story.append(h2('5.1 定义'))
    story.append(quote('"An experience map is a visualization of an entire end-to-end experience that a generic person goes through in order to accomplish a goal. It is agnostic of a specific business or product." —— Nielsen Norman Group'))
    story.append(p('<b>核心区别</b>：体验地图不绑定任何具体产品或服务，它研究的是"一个普通人完成某类事情的通用体验"。'))

    story.append(h2('5.2 与 Journey Map 的区别'))
    story.append(spacer(2))
    story.append(make_table(
        ['维度', 'Experience Map', 'Customer Journey Map'],
        [
            ['是否绑定产品/服务？', '否，产品无关', '是，针对特定产品/服务'],
            ['用户类型', '通用，不针对特定画像', '针对特定用户画像'],
            ['目的', '理解通用人类行为', '定位具体产品的痛点和亮点'],
            ['使用时机', 'Journey Map 之前，先建立通用理解', '产品设计的任何阶段'],
        ],
        col_widths=[avail_w*0.24, avail_w*0.38, avail_w*0.38]
    ))
    story.append(spacer(2))
    story.append(quote('举例：Experience Map 研究的是"一个人从想吃饭到吃完饭的全过程"，Journey Map 研究的是"一个用户在美团外卖上从打开 App 到收到外卖的全过程"。'))

    # ═══════════════ 六、横向对比 ═══════════════
    story.append(PageBreak())
    story.append(h1('六、四种工具横向对比'))
    story.append(hr())
    story.append(spacer(2))
    story.append(make_table(
        ['维度', 'Empathy Map', 'Journey Map', 'Service Blueprint', 'Experience Map'],
        [
            ['视角', '个体内心世界', '个体端到端体验', '组织内部运作', '通用人类行为'],
            ['时间维度', '快照（某一时刻）', '时间线（有先后）', '流程图（有先后）', '时间线（有先后）'],
            ['是否含后台', '不含', '不含', '包含', '不含'],
            ['是否绑定产品', '不绑定', '绑定', '绑定', '不绑定'],
            ['情感深度', '最深（内心独白）', '较深（情感曲线）', '较浅（关注流程）', '较深（通用情感）'],
            ['主要用途', '理解用户内心', '找痛点和亮点', '优化内部流程', '建立通用认知'],
        ],
        col_widths=[avail_w*0.14, avail_w*0.18, avail_w*0.22, avail_w*0.24, avail_w*0.22]
    ))
    story.append(spacer(4))
    story.append(p('<b>它们的关系不是"选一个用"，而是"组合使用"：</b>'))
    story.append(spacer(2))

    flow_data = [
        [Paragraph('<b>Experience Map</b><br/>通用理解', styles['table_cell_center']),
         Paragraph('↓', styles['table_cell_center']),
         Paragraph('<b>Empathy Map</b><br/>深入理解个体', styles['table_cell_center']),
         Paragraph('↓', styles['table_cell_center']),
         Paragraph('<b>Journey Map</b><br/>映射具体体验', styles['table_cell_center']),
         Paragraph('↓', styles['table_cell_center']),
         Paragraph('<b>Service Blueprint</b><br/>设计支撑体系', styles['table_cell_center'])],
    ]
    ft = Table(flow_data, colWidths=[avail_w*0.17]*7)
    ft.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, 0), HexColor('#ebf8ff')),
        ('BACKGROUND', (2, 0), (2, 0), HexColor('#fefcbf')),
        ('BACKGROUND', (4, 0), (4, 0), HexColor('#c6f6d5')),
        ('BACKGROUND', (6, 0), (6, 0), HexColor('#fed7d7')),
        ('BOX', (0, 0), (0, 0), 1, COLOR_ACCENT),
        ('BOX', (2, 0), (2, 0), 1, COLOR_ACCENT),
        ('BOX', (4, 0), (4, 0), 1, COLOR_ACCENT),
        ('BOX', (6, 0), (6, 0), 1, COLOR_ACCENT),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(ft)
    story.append(Paragraph('四种工具的组合使用路径', styles['caption']))

    # ═══════════════ 七、实战案例 ═══════════════
    story.append(h1('七、实战案例'))

    story.append(h2('案例一：电商平台生鲜配送体验优化'))
    story.append(p('<b>背景</b>：某生鲜电商发现用户复购率低，但用户满意度调查分数不低。'))
    story.append(h3('Empathy Map 洞察'))
    story.append(spacer(1))
    story.append(make_table(
        ['象限', '内容'],
        [
            ['Says（说）', '"挺好的，菜挺新鲜"'],
            ['Thinks（想）', '"但是每次送来的东西和图片差距好大"'],
            ['Does（做）', '收到货后拍照对比，犹豫要不要投诉'],
            ['Feels（感受）', '期待 → 失望 → 麻烦（不想花时间投诉）'],
        ],
        col_widths=[avail_w*0.22, avail_w*0.78]
    ))
    story.append(spacer(2))
    story.append(quote('关键发现：用户说"挺好的"但行为上在"拍照对比"——言行不一致揭示了被掩盖的真实不满。'))

    story.append(h3('Journey Map 洞察'))
    story.append(make_table(
        ['阶段', '浏览', '下单', '等待', '收货', '评价'],
        [
            ['情感', '期待 ↗', '满意 →', '焦虑 ↗↗', '失望 ↘', '无奈 ↘'],
            ['痛点', '—', '—', '无实时信息', '与描述不符', '投诉太麻烦'],
        ],
        col_widths=[avail_w*0.12, avail_w*0.176, avail_w*0.176, avail_w*0.176, avail_w*0.176, avail_w*0.176]
    ))
    story.append(h3('机会点'))
    story.append(bullet('<b>等待阶段</b>：提供配送员实时位置和商品实拍'))
    story.append(bullet('<b>收货阶段</b>：建立"实物与描述不符"的快速退款通道'))
    story.append(bullet('<b>评价阶段</b>：简化投诉流程，降低用户心理负担'))

    story.append(h2('案例二：高校教务系统选课体验'))
    story.append(p('<b>背景</b>：每学期选课期间，教务系统频繁崩溃，学生怨声载道。'))
    story.append(h3('Empathy Map（大三学生）'))
    story.append(make_table(
        ['象限', '内容'],
        [
            ['Says（说）', '"又崩了！每次都这样！"'],
            ['Thinks（想）', '"是不是有人用脚本抢课？太不公平了"'],
            ['Does（做）', '不断刷新页面、群里问"你们选上了吗"、提前写好课程代码准备粘贴'],
            ['Feels（感受）', '焦虑 → 愤怒 → 无奈 → 认命'],
        ],
        col_widths=[avail_w*0.22, avail_w*0.78]
    ))

    story.append(h3('Service Blueprint 洞察'))
    story.append(make_table(
        ['层次', '内容'],
        [
            ['前台（学生看到的）', '系统崩溃、页面无响应'],
            ['后台（学生看不到的）', '服务器容量不足、没有限流机制、缺少排队系统'],
            ['根因', 'IT 部门预算不足、选课需求预测从未做过'],
        ],
        col_widths=[avail_w*0.28, avail_w*0.72]
    ))
    story.append(spacer(2))
    story.append(quote('这个案例展示了从 Empathy Map（理解情绪）→ Journey Map（定位痛点阶段）→ Service Blueprint（找到系统根因）的完整分析链条。'))

    # ═══════════════ 八、工具与模板 ═══════════════
    story.append(h1('八、工具与模板资源'))
    story.append(hr())
    story.append(make_table(
        ['工具', '特点', '适合场景'],
        [
            ['Miro', '模板最丰富，协作体验好', '团队远程协作'],
            ['Figma', '设计感强，适合精美呈现', '需要对外展示'],
            ['UXPressia', '专注于旅程地图，有行业模板', '专业旅程地图制作'],
            ['Smaply', '专注服务设计，支持多层级', '服务蓝图制作'],
            ['Canva', '上手快，模板美观', '快速出图、非设计人员'],
            ['Excel / 表格', '无学习成本', '快速记录、内部讨论'],
        ],
        col_widths=[avail_w*0.20, avail_w*0.40, avail_w*0.40]
    ))
    story.append(spacer(3))
    story.append(p('<b>免费模板来源</b>：'))
    story.append(bullet('Miro 社区搜索 "empathy map" / "journey map"'))
    story.append(bullet('Canva 搜索 "customer journey"'))
    story.append(bullet('NNGroup 官网提供的模板说明'))
    story.append(bullet('Stanford d.school 的 "Bootcamp Bootleg" PDF（免费下载）'))

    # ═══════════════ 九、避坑指南 ═══════════════
    story.append(h1('九、常见误区与避坑指南'))

    story.append(h2('Empathy Map 常见错误'))
    errors_empathy = [
        ('<b>没有研究数据就硬画</b>', '团队凭想象填写四象限', '先做用户访谈或观察，再基于数据填写'),
        ('<b>过度纠结象限边界</b>', '"这个到底算 Thinks 还是 Feels？"', '分类是为了帮助理解，放哪里不重要，重要的是发现了什么'),
        ('<b>画完就扔</b>', '做完就存档', '它是活文档，随新研究持续更新'),
    ]
    story.append(make_table(
        ['错误', '表现', '正确做法'],
        errors_empathy,
        col_widths=[avail_w*0.24, avail_w*0.36, avail_w*0.40]
    ))

    story.append(h2('Journey Map 常见错误'))
    errors_journey = [
        ('<b>一张地图塞多个用户</b>', '新用户和老用户体验画在一起', '每张地图只聚焦一个用户画像'),
        ('<b>只有行为没有情感</b>', '只记录做了什么', '情感曲线是灵魂，没有情感的地图只是流程图'),
        ('<b>用内部视角代替用户视角</b>', '"我们的逻辑是这样的"', '基于真实用户数据，用户怎么走就怎么画'),
        ('<b>混淆工具边界</b>', '把 Journey Map 画成 Service Blueprint', 'Journey Map 只关注用户端，后台留给蓝图'),
    ]
    story.append(make_table(
        ['错误', '表现', '正确做法'],
        errors_journey,
        col_widths=[avail_w*0.24, avail_w*0.36, avail_w*0.40]
    ))

    # ═══════════════ 十、选择指南 ═══════════════
    story.append(h1('十、如何选择适合你的工具'))
    story.append(hr())
    story.append(p('根据你要解决的问题来选择：'))
    story.append(spacer(2))
    story.append(make_table(
        ['你想解决什么问题？', '选择什么工具？', '下一步'],
        [
            ['不了解用户在想什么', 'Empathy Map', '先做访谈/观察，再用四象限整理'],
            ['用户体验有断裂，不知道卡在哪', 'Journey Map', '按时间线画出全流程，标出情感曲线'],
            ['知道痛点，不知道后台哪里出了问题', 'Service Blueprint', '在 Journey Map 基础上画出前台/后台流程'],
            ['不了解这类人的通用行为模式', 'Experience Map', '不绑定产品，研究通用人类行为'],
        ],
        col_widths=[avail_w*0.30, avail_w*0.24, avail_w*0.46]
    ))
    story.append(spacer(3))
    story.append(h3('实际工作中的推荐组合'))
    story.append(bullet('<b>新项目启动</b>：先做 Experience Map 了解通用场景 → 再做 Empathy Map 深入理解目标用户'))
    story.append(bullet('<b>产品优化</b>：做 Journey Map 找到痛点 → 用 Service Blueprint 定位后台根因'))
    story.append(bullet('<b>团队对齐</b>：用 Empathy Map 快速建立共识 → 用 Journey Map 讲清完整故事'))
    story.append(bullet('<b>向上汇报</b>：Journey Map 的情感曲线最有说服力——它能让领导直观看到"用户在这里痛了"'))

    # ═══════════════ 十一、参考文献 ═══════════════
    story.append(h1('十一、参考文献'))
    story.append(hr())
    refs = [
        ('Nielsen Norman Group', 'Empathy Mapping: The First Step in Design Thinking', 'nngroup.com/articles/empathy-mapping/'),
        ('Nielsen Norman Group', 'Journey Mapping 101', 'nngroup.com/articles/journey-mapping-101/'),
        ('Nielsen Norman Group', 'Service Blueprints: Definition', 'nngroup.com/articles/service-blueprints-definition/'),
        ('Nielsen Norman Group', 'UX Mapping Methods Compared', 'nngroup.com/articles/ux-mapping-cheat-sheet/'),
        ('Wikipedia', 'Empathy Map', 'en.wikipedia.org/wiki/Empathy_map'),
        ('Wikipedia', 'Customer Journey', 'en.wikipedia.org/wiki/Customer_journey'),
        ('Strategyzer', 'What is an Empathy Map', 'strategyzer.com/library/what-is-an-empathy-map'),
        ('Stanford d.school', 'Design Thinking Resources', 'dschool.stanford.edu/resources'),
    ]
    for i, (source, title, url) in enumerate(refs, 1):
        story.append(Paragraph(
            f'<bullet>{i}.</bullet> <b>{source}</b> — "{title}"<br/><font color="#3182ce">{url}</font>',
            styles['bullet']
        ))

    story.append(spacer(8))
    story.append(hr())
    story.append(quote('一句话总结：Empathy Map 让你"走进用户的脑袋"，Journey Map 让你"走完用户的路"，Service Blueprint 让你"看清背后的齿轮"。三者组合使用，才是完整的用户体验分析体系。'))

    # ── 生成 ──
    doc.build(story, onFirstPage=first_page, onLaterPages=header_footer)
    print(f'PDF 生成完成：{output_path}')


if __name__ == '__main__':
    output = r'E:\ai_1\github\thebeginning\exports\情绪地图与用户体验地图_深度调研报告.pdf'
    build_pdf(output)
