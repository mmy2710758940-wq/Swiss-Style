# -*- coding: utf-8 -*-
"""生成《设计史论知识库建设报告》所需的高清配图（PIL，无第三方绘图依赖）。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
S = 2  # 超采样倍率
FONT_PATH = "C:/Windows/Fonts/msyh.ttc"
FONT_BOLD = "C:/Windows/Fonts/simhei.ttf"

BG = "#071423"
PANEL = "#0b1d31"
LINE = "#28445b"
TEXT = "#e7f4ff"
MUTED = "#9cb9d0"
CYAN = "#35d9ff"
ICE = "#a6ecff"
BLUE = "#497cff"
VIOLET = "#9570ff"
MINT = "#32e3bc"
MAGENTA = "#e56ed8"
WARN = "#f4c768"
ROSE = "#ff7d96"


def f(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_PATH, size * S)


def canvas(w, h):
    im = Image.new("RGB", (w * S, h * S), BG)
    return im, ImageDraw.Draw(im)


def save(im, name):
    im = im.resize((im.width // S, im.height // S), Image.Resampling.LANCZOS)
    path = OUT / name
    im.save(path, quality=95)
    print(path, im.size)


def text(d, xy, s, size=18, color=TEXT, bold=False, anchor=None):
    d.text((xy[0] * S, xy[1] * S), s, font=f(size, bold), fill=color, anchor=anchor)


def rounded(d, box, r=14, fill=PANEL, outline=LINE, width=1):
    d.rounded_rectangle(
        (box[0] * S, box[1] * S, box[2] * S, box[3] * S),
        radius=r * S, fill=fill, outline=outline, width=width * S,
    )


def arrow(d, p1, p2, color=CYAN, width=2, head=9):
    x1, y1, x2, y2 = [v * S for v in (p1[0], p1[1], p2[0], p2[1])]
    d.line((x1, y1, x2, y2), fill=color, width=width * S)
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    for off in (2.55, -2.55):
        d.line((x2, y2, x2 + head * S * math.cos(a + off), y2 + head * S * math.sin(a + off)),
               fill=color, width=width * S)


def title(d, s, sub="", w=1600):
    text(d, (52, 34), s, 30, TEXT, True)
    text(d, (52, 78), sub, 14, MUTED)
    d.line((52 * S, 108 * S, (w - 52) * S, 108 * S), fill=LINE, width=1 * S)


def fig1():
    im, d = canvas(1600, 880)
    title(d, "图1  知识元类型分布与知识库规模", "数据来自 system/data/knowledge-units.json 与 scripts/build.py 的机械统计")
    data = [("人物", 20, CYAN), ("机构", 10, BLUE), ("术语", 8, ICE),
            ("观念", 17, VIOLET), ("作品", 10, MINT), ("出版物", 3, ROSE),
            ("事件", 7, WARN), ("文化/运动", 10, MAGENTA)]
    rounded(d, (52, 132, 930, 810), 18)
    text(d, (82, 158), "知识元类型（共 85 个）", 18, ICE, True)
    y0, rowh, barx, barw = 210, 68, 200, 620
    for i, (lab, val, col) in enumerate(data):
        y = y0 + i * rowh
        text(d, (82, y + 8), lab, 15, TEXT)
        d.rounded_rectangle((barx * S, y * S, (barx + barw) * S, (y + 22) * S),
                            radius=11 * S, fill="#11283d")
        d.rounded_rectangle((barx * S, y * S, (barx + barw * val / 20) * S, (y + 22) * S),
                            radius=11 * S, fill=col)
        text(d, (barx + barw + 16, y + 3), str(val), 16, col, True)
    rounded(d, (962, 132, 1548, 810), 18)
    text(d, (992, 158), "规模指标", 18, ICE, True)
    metrics = [("来源文献", "24", "篇 PDF 转写 Markdown"), ("知识元", "85", "全部 source_backed"),
               ("知识关系", "125", "显式谓词连接"), ("图像著录", "682", "随文提取图片")]
    for i, (lab, val, sub) in enumerate(metrics):
        x = 992 + (i % 2) * 278
        y = 208 + (i // 2) * 126
        rounded(d, (x, y, x + 255, y + 112), 12, "#0e2740")
        text(d, (x + 16, y + 12), lab, 13, MUTED)
        text(d, (x + 16, y + 38), val, 34, CYAN, True)
        text(d, (x + 16, y + 82), sub, 11, MUTED)
    text(d, (992, 480), "年份跨度", 13, MUTED)
    text(d, (992, 508), "1883 — 2021", 26, MINT, True)
    text(d, (992, 558), "来源构成", 13, MUTED)
    rounded(d, (992, 590, 1518, 626), 8, "#11283d")
    d.rounded_rectangle((992 * S, 590 * S, (992 + 526 * 23 / 24) * S, 626 * S), radius=8 * S, fill=VIOLET)
    d.rounded_rectangle(((992 + 526 * 23 / 24) * S, 590 * S, 1518 * S, 626 * S), radius=8 * S, fill=WARN)
    text(d, (992, 646), "23 篇期刊/学位论文等学术文献", 12, ICE)
    text(d, (992, 674), "1 条网络百科参考（百度百科）", 12, WARN)
    text(d, (992, 718), "筛选边界：仅收录与设计史论直接相关的", 12, MUTED)
    text(d, (992, 744), "风格、人物、机构、作品与传播史料。", 12, MUTED)
    save(im, "图1_知识类型与规模.png")


def fig2():
    im, d = canvas(1600, 880)
    title(d, "图2  知识库建设与蒸馏系统建设全链路", "人机协同：Agent 负责语义判读，脚本负责机械派生，GitHub 负责归档")
    text(d, (60, 136), "A · 知识库建设", 19, CYAN, True)
    row_a = [
        ("01", "文献采集", "24 篇 PDF\n本地文献包", CYAN),
        ("02", "预处理", "Markdown 转写\n4 篇 OCR", BLUE),
        ("03", "图像著录", "682 张图片\n相对路径引用", MINT),
        ("04", "入库归档", "GitHub 私有库\n716 个文件", VIOLET),
        ("05", "知识元抽取", "85 张知识卡\n逐条证据", MAGENTA),
        ("06", "关系构建", "125 条关系\n受控谓词", WARN),
        ("07", "人工核验", "修正 S23\n剔除泛关联", ROSE),
    ]
    x0, bw, gap, y = 60, 190, 22, 174
    for i, (num, name, sub, col) in enumerate(row_a):
        x = x0 + i * (bw + gap)
        rounded(d, (x, y, x + bw, y + 148), 14, PANEL, col, 2)
        d.ellipse(((x + 14) * S, (y + 12) * S, (x + 48) * S, (y + 46) * S), fill=col)
        text(d, (x + 31, y + 29), num, 11, BG, True, "mm")
        text(d, (x + 16, y + 60), name, 16, TEXT, True)
        for j, line in enumerate(sub.split("\n")):
            text(d, (x + 16, y + 96 + j * 22), line, 12, MUTED)
        if i < len(row_a) - 1:
            arrow(d, (x + bw + 3, y + 74), (x + bw + gap - 3, y + 74), col)
    text(d, (60, 380), "B · 蒸馏系统建设", 19, MINT, True)
    row_b = [
        ("01", "语义/机械契约", "Agent 判读\n脚本派生", CYAN),
        ("02", "build.py", "统计/校验\ngraph.json", BLUE),
        ("03", "D3 图谱", "散点力导向\n缩放/回放", ICE),
        ("04", "状态工作流", "5 阶段\n17 卡/20 字段", VIOLET),
        ("05", "运行记录", "6 条演示\n回放/跳转", MAGENTA),
        ("06", "单文件打包", "内联 D3 与数据\n离线可开", WARN),
    ]
    x0, bw, gap, y2 = 60, 226, 26, 418
    for i, (num, name, sub, col) in enumerate(row_b):
        x = x0 + i * (bw + gap)
        rounded(d, (x, y2, x + bw, y2 + 148), 14, PANEL, col, 2)
        d.ellipse(((x + 14) * S, (y2 + 12) * S, (x + 48) * S, (y2 + 46) * S), fill=col)
        text(d, (x + 31, y2 + 29), num, 11, BG, True, "mm")
        text(d, (x + 16, y2 + 60), name, 16, TEXT, True)
        for j, line in enumerate(sub.split("\n")):
            text(d, (x + 16, y2 + 96 + j * 22), line, 12, MUTED)
        if i < len(row_b) - 1:
            arrow(d, (x + bw + 3, y2 + 74), (x + bw + gap - 3, y2 + 74), col)
    arrow(d, (1240, 330), (1240, 410), ROSE)
    rounded(d, (60, 620, 1540, 810), 14, "#0e2740", LINE)
    text(d, (90, 646), "迭代与纠偏", 17, ICE, True)
    lines = [
        "① 第二轮挖掘：知识元 46 → 85、关系 56 → 125，补齐日本/中国在地重构、视觉识别系统、信息可视化等专题；",
        "② 修正来源 S23 的重复登记，修正关系字段顺序与 JSON 标签引号错误，机械校验 bad_links / bad_source_bindings 均为 0；",
        "③ 根据用户反馈把总览改为「内容与工作流总览」，删除独立的方法页，并把页面打包成可单独打开的单文件。",
    ]
    for i, s in enumerate(lines):
        text(d, (90, 690 + i * 34), s, 13, TEXT)
    save(im, "图2_建设全链路.png")


def fig3():
    im, d = canvas(1600, 860)
    title(d, "图3  核心关联子图：师承、传播与在地重构", "截取自 85 节点 / 125 关系知识图谱；连线标注为原文判读的受控谓词")
    nodes = {
        "bauhaus": ((200, 330), "包豪斯", BLUE),
        "newbauhaus": ((420, 210), "芝加哥\n新包豪斯", BLUE),
        "intl": ((1000, 170), "国际主义风格", ICE),
        "swiss": ((760, 350), "国际主义平面\n设计风格", CYAN),
        "grid": ((540, 500), "网格系统", ICE),
        "visual": ((1000, 350), "国际视觉语言", VIOLET),
        "bill": ((280, 600), "马克斯·比尔", MAGENTA),
        "ulm": ((500, 690), "乌尔姆", BLUE),
        "ruder": ((700, 170), "鲁德", MAGENTA),
        "hofmann": ((700, 90), "霍夫曼", MAGENTA),
        "weingart": ((900, 100), "魏因加特", ROSE),
        "brockmann": ((880, 570), "布罗克曼", MAGENTA),
        "tokyo": ((1190, 450), "1960 东京\n设计大会", WARN),
        "chinese": ((1330, 640), "中文语境\n编排", MINT),
        "ny": ((1210, 210), "纽约\n平面设计派", MINT),
        "matter": ((1120, 680), "赫伯特·马特", ROSE),
    }
    edges = [
        ("bauhaus", "grid", "影响"),
        ("newbauhaus", "swiss", "跨大西洋传播"),
        ("intl", "swiss", "包含"),
        ("swiss", "grid", "以…为基础"),
        ("swiss", "visual", "追求"),
        ("bill", "ulm", "奠基"),
        ("ruder", "weingart", "师承"),
        ("hofmann", "weingart", "师承"),
        ("weingart", "swiss", "打破"),
        ("bill", "swiss", "代表"),
        ("ruder", "swiss", "代表"),
        ("brockmann", "swiss", "代表"),
        ("tokyo", "swiss", "对话"),
        ("tokyo", "chinese", "影响"),
        ("chinese", "swiss", "借鉴"),
        ("ny", "swiss", "改良"),
        ("matter", "swiss", "推广"),
    ]
    for a, b, label in edges:
        p1, p2 = nodes[a][0], nodes[b][0]
        arrow(d, p1, p2, "#6f8ba3", 2)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        w = len(label) * 12 + 12
        d.rounded_rectangle(((mx - w / 2) * S, (my - 12) * S, (mx + w / 2) * S, (my + 11) * S),
                            radius=6 * S, fill="#04101f", outline=LINE, width=1 * S)
        text(d, (mx, my - 1), label, 10, ICE, False, "mm")
    for _, ((x, y), label, col) in nodes.items():
        r = 40
        d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill="#0e2740", outline=col, width=3 * S)
        lines = label.split("\n")
        if len(lines) == 1:
            text(d, (x, y), lines[0], 13, TEXT, True, "mm")
        else:
            text(d, (x, y - 10), lines[0], 12, TEXT, True, "mm")
            text(d, (x, y + 12), lines[1], 12, TEXT, True, "mm")
    rounded(d, (60, 770, 1540, 830), 10, "#0e2740", LINE)
    text(d, (82, 790), "蓝=机构　青=术语/观念　紫红=人物　黄=事件　绿=文化/地域", 12, MUTED)
    save(im, "图3_核心关联子图.png")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
