# -*- coding: utf-8 -*-
"""生成 n60-n64 五篇文章的渐变封面与正文数据信息图（程序绘制，无水印）。
封面：渐变底 + 白色圆角方块两字图标 + 白色标题（沿用站点统一风格，无小字）。
正文图：数据展示/信息图，浅色底、充足留白、文字不裁切。
"""
import os
from PIL import Image, ImageDraw, ImageFont

COVERS = r"D:\项目管理文件夹\2026-11-19-15-27-25\site\assets\img\covers"
os.makedirs(COVERS, exist_ok=True)

FONT = "C:/Windows/Fonts/msyh.ttc"
FONT_B = "C:/Windows/Fonts/msyhbd.ttc"
INK = (16, 42, 92)
SUB = (86, 106, 140)
LINE = (206, 222, 246)
CARD = (255, 255, 255)
BLUE = (43, 108, 255)


def f(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)


def grad(w, h, c1, c2):
    im = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / max(h - 1, 1)
        d.line([(0, y), (w, y)], fill=tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)))
    return im, d


def ctext(d, text, cx, y, size, fill, bold=False):
    fo = f(size, bold)
    d.text((cx - d.textlength(text, font=fo) / 2, y), text, font=fo, fill=fill)


def cover(name, glyph, title, c1, c2):
    """渐变封面：两字图标 + 标题，无小字。"""
    w, h = 1200, 675
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)))
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([w - 360, -140, w + 80, 300], fill=(255, 255, 255, 26))
    gd.ellipse([-160, h - 360, 240, h + 80], fill=(255, 255, 255, 20))
    gd.ellipse([w - 260, h - 300, w + 120, h + 140], fill=(255, 255, 255, 16))
    im = Image.alpha_composite(im.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([96, 150, 100, 500], radius=2, fill=(255, 255, 255))
    d.rounded_rectangle([136, 180, 336, 380], radius=38, fill=(255, 255, 255))
    d.text((236, 280), glyph, font=f(58, True), fill=c1, anchor="mm")
    d.text((390, 250), title, font=f(76, True), fill=(255, 255, 255))
    d.rounded_rectangle([394, 368, 554, 374], radius=3, fill=(255, 255, 255))
    im.save(os.path.join(COVERS, name))
    print("cover", name)


def title_block(d, title, sub, W):
    d.rounded_rectangle((W / 2 - 32, 26, W / 2 + 32, 31), radius=3, fill=BLUE)
    ctext(d, title, W / 2, 42, 36, INK, True)
    ctext(d, sub, W / 2, 96, 18, SUB)


def data_card(d, x, y, w, h, big, label, note, col):
    d.rounded_rectangle((x, y, x + w, y + h), radius=16, fill=CARD, outline=LINE, width=2)
    d.rounded_rectangle((x, y, x + w, y + 8), radius=4, fill=col)
    ctext(d, big, x + w / 2, y + 30, 40, col, True)
    ctext(d, label, x + w / 2, y + 92, 21, INK, True)
    ctext(d, note, x + w / 2, y + 132, 15, SUB)


# ===== 封面 =====
cover("cover-gd-15plan.jpg", "规划", "知产十五五规划", (26, 107, 255), (122, 75, 255))
cover("cover-avoid-agent.jpg", "避坑", "申报避坑指南", (226, 21, 127), (255, 122, 77))
cover("cover-ai-match.jpg", "比对", "商标智能比对", (47, 191, 224), (43, 108, 255))
cover("cover-new-rule.jpg", "新规", "知产新规解读", (11, 71, 214), (91, 91, 255))
cover("cover-program-patent.jpg", "程序", "程序产品专利", (31, 184, 148), (47, 191, 224))

# ===== 正文图1：广东十五五关键数据 =====
def gd_plan():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (228, 239, 255))
    title_block(d, "广东知识产权“十五五”关键目标", "从数量扩张转向质量提升，四个数字看懂方向", W)
    data_card(d, 46, 150, 210, 176, "32.2→45", "高价值发明专利", "每万人拥有量（件）", (43, 108, 255))
    data_card(d, 278, 150, 210, 176, "44.6万+", "PCT国际专利", "累计申请量目标（件）", (122, 75, 255))
    data_card(d, 510, 150, 210, 176, "19.5%+", "专利密集型产业", "增加值占GDP比重", (226, 21, 127))
    data_card(d, 742, 150, 210, 176, "80万次+", "专利转让许可", "十五五期间总数", (31, 184, 148))
    d.rounded_rectangle((46, 356, 952, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((76, 382), "背景数据", font=f(22, True), fill=INK)
    lines = [
        "截至今年9月底，广东累计PCT国际专利申请量达35.2万件，占全国总量的43%。",
        "“十四五”期间，每万人口高价值发明专利拥有量达32.2件，较“十三五”末增长明显。",
        "规划同步提出：全省知识产权服务业收入超150亿元，社会满意度提升到84.5分以上。",
    ]
    for i, ln in enumerate(lines):
        d.text((76, 424 + i * 30), "· " + ln, font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "data-gd-15plan.jpg"))
    print("data-gd-15plan.jpg")


# ===== 正文图2：防范不良中介通知要点 =====
def bad_agent():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (232, 240, 255))
    title_block(d, "防范不良中介：四项监管要点", "工信厅联企业〔2026〕40号通知解读", W)
    items = [
        ("01", "完善认定管理", "“双随机”审核，不得将审核委托给涉申报中介机构"),
        ("02", "加强服务引导", "政策解读全覆盖，引导企业自主申报，减少信息差"),
        ("03", "加强数据核验", "建立专利前端排查，用人工智能、大数据比对专利质量"),
        ("04", "强化联合执法", "整治自媒体不实宣传、保证性承诺招揽业务等行为"),
    ]
    x0, cw, gap = 46, 440, 24
    for i, (num, name, desc) in enumerate(items):
        col = i % 2
        row = i // 2
        x = x0 + col * (cw + gap)
        y = 150 + row * 176
        d.rounded_rectangle((x, y, x + cw, y + 156), radius=16, fill=CARD, outline=LINE, width=2)
        d.rounded_rectangle((x + 18, y + 18, x + 70, y + 60), radius=10, fill=BLUE)
        ctext(d, num, x + 44, y + 24, 21, (255, 255, 255), True)
        d.text((x + 88, y + 22), name, font=f(22, True), fill=INK)
        d.text((x + 20, y + 78), desc, font=f(16), fill=(74, 96, 132))
    d.text((46, 516), "提示：数据材料造假将被取消认定，且三年内不得再次申报。", font=f(17, True), fill=(226, 21, 127))
    im.save(os.path.join(COVERS, "data-bad-agent.jpg"))
    print("data-bad-agent.jpg")


# ===== 正文图3：AI与商标审查数据 =====
def ai_match():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (226, 240, 255))
    title_block(d, "人工智能进入商标审查环节", "第23届上海知识产权国际论坛披露的数据", W)
    # 左：近25%
    d.rounded_rectangle((46, 150, 466, 350), radius=18, fill=CARD, outline=LINE, width=2)
    ctext(d, "近25%", 256, 186, 58, (226, 21, 127), True)
    ctext(d, "图形商标智能比对检索准确率提升", 256, 268, 19, INK, True)
    ctext(d, "借助多模态大模型，近似图形比对更精准", 256, 306, 15, SUB)
    # 右：80→32分钟
    d.rounded_rectangle((490, 150, 954, 350), radius=18, fill=CARD, outline=LINE, width=2)
    ctext(d, "80 → 32 分钟", 722, 190, 44, (122, 75, 255), True)
    ctext(d, "外观设计AI图像检索平均耗时", 722, 268, 19, INK, True)
    ctext(d, "加拿大知识产权局的审查实践", 722, 306, 15, SUB)
    # 下方提示
    d.rounded_rectangle((46, 372, 954, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((72, 396), "对企业意味着什么", font=f(22, True), fill=INK)
    tips = [
        "在先标识被检出的概率提高，注册前的近似查询更要做扎实。",
        "仅靠改动笔画、替换颜色规避近似的做法，空间明显变小。",
        "新修订商标法新增动态标志为可注册要素，2027年1月起施行。",
    ]
    for i, t in enumerate(tips):
        d.text((72, 438 + i * 26), "· " + t, font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "data-ai-match.jpg"))
    print("data-ai-match.jpg")


# ===== 正文图4：西安条例八大客体 =====
def new_rule():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (228, 239, 255))
    title_block(d, "西安知识产权新规：八大客体全覆盖", "《西安市知识产权保护和促进条例》12月1日起施行", W)
    objs = ["作品", "专利", "商标", "地理标志", "商业秘密", "植物新品种", "集成电路布图", "数据知识产权"]
    x0, y0, cw, ch, gap = 46, 150, 216, 66, 18
    for i, o in enumerate(objs):
        col = i % 4
        row = i // 4
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + 14)
        colr = [BLUE, (122, 75, 255), (226, 21, 127), (31, 184, 148)][col]
        d.rounded_rectangle((x, y, x + cw, y + ch), radius=12, fill=CARD, outline=LINE, width=2)
        d.rounded_rectangle((x, y, x + 8, y + ch), radius=4, fill=colr)
        ctext(d, o, x + cw / 2 + 4, y + 18, 21, INK, True)
    d.rounded_rectangle((46, 326, 954, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((72, 350), "条例释放的信号", font=f(22, True), fill=INK)
    lines = [
        "截至2026年7月底，西安有效发明专利拥有量13.4万件，每万人发明专利101.49件。",
        "每万人高价值发明专利40.85件；条例贯通创造、运用、保护、管理、服务全链条。",
        "建立财政项目知识产权承诺制度，涉及知识产权事项须提交不侵权书面承诺。",
    ]
    for i, ln in enumerate(lines):
        d.text((72, 392 + i * 30), "· " + ln, font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "data-new-rule.jpg"))
    print("data-new-rule.jpg")


# ===== 正文图5：新兴领域制度时间表 =====
def program_patent():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (226, 240, 255))
    title_block(d, "新兴领域知识产权制度时间表", "几项已落地或即将施行的规则变化", W)
    d.line((120, 176, 120, 470), fill=(190, 212, 244), width=3)
    nodes = [
        ("2026.01", "计算机程序产品可直接申请专利", "《专利审查指南》修改施行", (43, 108, 255)),
        ("2026.10", "光子、量子芯片布图设计纳入保护", "《集成电路布图设计保护条例》修订施行", (122, 75, 255)),
        ("2027.01", "动态标志可作为商标要素注册", "新修订《商标法》施行", (226, 21, 127)),
    ]
    for i, (date, name, note, col) in enumerate(nodes):
        y = 200 + i * 100
        d.ellipse((108, y - 12, 132, y + 12), fill=col)
        d.rounded_rectangle((160, y - 34, 930, y + 42), radius=14, fill=CARD, outline=LINE, width=2)
        d.text((180, y - 24), date, font=f(20, True), fill=col)
        d.text((320, y - 24), name, font=f(21, True), fill=INK)
        d.text((320, y + 8), note, font=f(15), fill=SUB)
    im.save(os.path.join(COVERS, "data-program-patent.jpg"))
    print("data-program-patent.jpg")


gd_plan()
bad_agent()
ai_match()
new_rule()
program_patent()
print("ALL DONE")
