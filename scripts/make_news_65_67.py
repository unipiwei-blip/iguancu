# -*- coding: utf-8 -*-
"""生成 n65-n67 三篇文章的渐变封面与正文数据信息图（程序绘制，无水印）。
封面：渐变底 + 白色圆角方块两字图标 + 白色标题（沿用站点统一风格，无小字）。
正文图：浅色底数据/信息图，文字完整不裁切。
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
    ctext(d, big, x + w / 2, y + 30, 38, col, True)
    ctext(d, label, x + w / 2, y + 92, 20, INK, True)
    ctext(d, note, x + w / 2, y + 130, 15, SUB)


def info_list(d, x, y, w, h, head, lines, col):
    d.rounded_rectangle((x, y, x + w, y + h), radius=16, fill=CARD, outline=LINE, width=2)
    d.rounded_rectangle((x, y, x, y + h), radius=2, fill=col)
    d.text((x + 24, y + 22), head, font=f(22, True), fill=col)
    for i, ln in enumerate(lines):
        d.text((x + 24, y + 66 + i * 30), "· " + ln, font=f(16), fill=(74, 96, 132))


# ===== 封面（两字图标取自站点既定词库：涉外/维权/运营）=====
cover("cover-go-ip-risk.jpg", "涉外", "出海知产风险", (47, 191, 224), (43, 108, 255))
cover("cover-punitive-case.jpg", "维权", "惩罚性赔偿案例", (226, 21, 127), (11, 71, 214))
cover("cover-ip-monetize.jpg", "运营", "知产转化运用", (31, 184, 148), (47, 191, 224))


# ===== n65 正文图：出海知识产权风险数据 =====
def go_ip_risk():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (226, 240, 255))
    title_block(d, "出海知识产权风险：三组关键数据", "案例与统计揭示的现实压力", W)
    data_card(d, 46, 150, 292, 176, "+37.31%", "涉美知识产权案件", "上半年同比增长", (43, 108, 255))
    data_card(d, 354, 150, 292, 176, "2760万美元", "3D打印专利案赔偿", "陪审团裁定补偿性赔偿", (226, 21, 127))
    data_card(d, 662, 150, 292, 176, "九成以上", "出海企业遭遇", "商标海外抢注比例", (122, 75, 255))
    info_list(d, 46, 350, 454, 172, "事前：把风险挡在出海前", [
        "按目标国做专利检索与自由实施分析", "核心品牌尽早申请海外商标", "包装、图片、说明书同步排查",
    ], BLUE)
    info_list(d, 518, 350, 436, 172, "事后：应诉而非沉默", [
        "收到资金限制通知先固定证据", "区分TRO、禁令与诉讼性质", "评估答辩、解封与和解路径",
    ], (226, 21, 127))
    im.save(os.path.join(COVERS, "data-go-ip-risk.jpg"))
    print("data-go-ip-risk.jpg")


# ===== n66 正文图：惩罚性赔偿典型案例 =====
def punitive_case():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (228, 239, 255))
    title_block(d, "惩罚性赔偿：近期典型案例信号", "恶意与情节严重，正在推高侵权成本", W)
    info_list(d, 46, 150, 292, 210, "技术秘密案", [
        "违约披露并使用技术秘密", "补偿性赔偿4458.49万元", "在此基础上适用2倍惩罚赔偿", "以项目取酬认定侵权获利",
    ], (11, 71, 214))
    info_list(d, 354, 150, 292, 210, "重复侵权案", [
        "和解承诺后再换主体侵权", "按侵权获利2.4万元为基数", "适用2.6倍惩罚性赔偿", "连同开支共赔7万余元",
    ], (226, 21, 127))
    info_list(d, 662, 150, 292, 210, "字号仿冒案", [
        "近似标识登记为企业字号", "规范使用仍难避免混淆", "最高法再审认定不正当竞争", "制止傍名牌搭便车",
    ], (122, 75, 255))
    d.rounded_rectangle((46, 384, 954, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((72, 408), "趋势判断", font=f(22, True), fill=INK)
    for i, t in enumerate([
        "赔偿计算更看重侵权获利证据，维权时的证据固定更关键。",
        "重复侵权、换壳再犯会被认定故意，惩罚性赔偿适用更频繁。",
    ]):
        d.text((72, 450 + i * 30), "· " + t, font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "data-punitive-case.jpg"))
    print("data-punitive-case.jpg")


# ===== n67 正文图：专利转化与数据资产数据 =====
def ip_monetize():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (226, 240, 255))
    title_block(d, "从确权到运用：两组转化数据", "沉睡专利被唤醒，数据资产开始变现", W)
    data_card(d, 46, 150, 210, 176, "145.8万次", "专利转让许可", "三年专项行动备案", (31, 184, 148))
    data_card(d, 278, 150, 210, 176, "+48%", "转让许可增速", "较专项行动前", (43, 108, 255))
    data_card(d, 510, 150, 210, 176, "5914件", "广东数据知产证书", "截至10月颁发", (226, 21, 127))
    data_card(d, 742, 150, 210, 176, "约13亿元", "数据知产质押融资", "落地70单", (122, 75, 255))
    d.rounded_rectangle((46, 356, 954, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((72, 380), "企业可以做什么", font=f(22, True), fill=INK)
    lines = [
        "高校院所发明专利产业化率仍偏低（高校10.1%），校企合作与许可空间大。",
        "企业可将研发、检测、销售中形成的数据集梳理确权，用于许可、质押与融资。",
        "专利与数据双线盘活：把证书变成可交易、可融资的经营资产。",
    ]
    for i, ln in enumerate(lines):
        d.text((72, 422 + i * 30), "· " + ln, font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "data-ip-monetize.jpg"))
    print("data-ip-monetize.jpg")


go_ip_risk()
punitive_case()
ip_monetize()
print("ALL DONE")
