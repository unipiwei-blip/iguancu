# -*- coding: utf-8 -*-
"""补齐 n57/n58/n59 三篇历史文章缺失的封面与正文信息图（此前配置写了文件名但图片未生成）。
封面：渐变底 + 白色圆角方块两字图标 + 白色标题（沿用站点统一风格，无小字）。
正文图：浅色底信息图，文字完整不裁切。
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


def info_card(d, x, y, w, h, head, lines, col):
    d.rounded_rectangle((x, y, x + w, y + h), radius=16, fill=CARD, outline=LINE, width=2)
    d.rounded_rectangle((x, y, x + w, y + 8), radius=4, fill=col)
    d.text((x + 20, y + 24), head, font=f(22, True), fill=col)
    for i, ln in enumerate(lines):
        d.text((x + 20, y + 68 + i * 30), "· " + ln, font=f(16), fill=(74, 96, 132))


# ===== 封面（两字图标均取自站点既定词库：商标/托管/服务）=====
cover("cover-ai-trademark.jpg", "商标", "人工智能商标", (47, 191, 224), (43, 108, 255))
cover("cover-ip-trusteeship.jpg", "托管", "知识产权托管", (31, 184, 148), (47, 191, 224))
cover("cover-local-service.jpg", "服务", "本地知产服务", (26, 107, 255), (122, 75, 255))


# ===== n57 正文图：新兴领域商标注册要点 =====
def ai_trademark():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (228, 239, 255))
    title_block(d, "新兴领域商标注册要点", "类别选择 · 命名要点 · 注册前准备", W)
    info_card(d, 46, 150, 292, 200, "类别选择", [
        "软件工具看计算机", "软件及相关服务类别", "平台服务看线上服务", "智能设备覆盖产品本身",
    ], BLUE)
    info_card(d, 354, 150, 292, 200, "命名要点", [
        "避免直接用智能、算法", "云等描述性通用词", "显著性弱注册难", "创造有识别度品牌名",
    ], (226, 21, 127))
    info_card(d, 662, 150, 292, 200, "注册前准备", [
        "定名之前先做近似查询", "关注读音、含义相近", "准备备选名称", "核心类别逐一排查",
    ], (122, 75, 255))
    d.rounded_rectangle((46, 372, 954, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((72, 396), "基础逻辑不变", font=f(22, True), fill=INK)
    for i, t in enumerate([
        "名字要有识别度：通用描述词不利于注册与保护。",
        "类别要覆盖业务：围绕主营业务链条补充关联类别。",
        "检索要做在前面：别等产品上线、宣传印好后再补。",
    ]):
        d.text((72, 438 + i * 26), "· " + t, font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "ai-trademark-guide.jpg"))
    print("ai-trademark-guide.jpg")


# ===== n58 正文图：知识产权托管管什么 =====
def trusteeship():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (226, 240, 255))
    title_block(d, "知识产权托管都管什么", "把确权之后的关键节点持续管起来", W)
    info_card(d, 46, 150, 292, 200, "商标托管", [
        "续展提醒与办理", "名义与地址变更", "许可备案协助", "近似商标监测与证据归档",
    ], BLUE)
    info_card(d, 354, 150, 292, 200, "专利托管", [
        "年费监控与缴纳提醒", "权利状态跟踪", "侵权线索监测", "按产品线梳理专利组合",
    ], (122, 75, 255))
    info_card(d, 662, 150, 292, 200, "台账管理", [
        "按类别、产品线查看", "按时间节点查看", "重要事项及时提醒", "覆盖确权后运用与维权",
    ], (31, 184, 148))
    d.rounded_rectangle((46, 372, 954, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((72, 396), "哪些企业适合托管", font=f(22, True), fill=INK)
    for i, t in enumerate([
        "权利数量较多、内部没有专门人员管理。",
        "业务扩张快，商标与专利持续增加；或有融资、申报、出海计划。",
        "曾因漏办年费或续展吃过亏，需要清楚的权利清单。",
    ]):
        d.text((72, 438 + i * 26), "· " + t, font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "ip-trusteeship-guide.jpg"))
    print("ip-trusteeship-guide.jpg")


# ===== n59 正文图：本地服务五节点流程 =====
def local_service():
    W, H = 1000, 560
    im, d = grad(W, H, (246, 251, 255), (228, 239, 255))
    title_block(d, "本地知识产权服务流程", "从需求沟通到交付跟进的五个节点", W)
    steps = [
        ("01", "需求沟通", "了解业务与产品", (43, 108, 255)),
        ("02", "方案梳理", "明确需求与路径", (88, 88, 232)),
        ("03", "资料准备", "清单一次讲清", (128, 80, 224)),
        ("04", "服务实施", "确权维权并行", (172, 84, 204)),
        ("05", "交付跟进", "节点记录可查", (206, 92, 160)),
    ]
    x0, cw, gap = 46, 166, 22
    top, bot = 160, 380
    for i, (num, name, desc, col) in enumerate(steps):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle((x, top, x + cw, bot), radius=16, fill=CARD, outline=LINE, width=2)
        d.rounded_rectangle((x + 18, top + 18, x + 68, top + 60), radius=10, fill=col)
        ctext(d, num, x + 43, top + 24, 21, (255, 255, 255), True)
        ctext(d, name, x + cw / 2, top + 76, 20, INK, True)
        d.line((x + 18, top + 112, x + cw - 18, top + 112), fill=(224, 234, 250), width=2)
        ctext(d, desc, x + cw / 2, top + 128, 15, (74, 96, 132))
        if i < 4:
            d.text((x + cw + 4, top + 100), "›", font=f(30, True), fill=col)
    d.rounded_rectangle((46, 402, 954, 512), radius=16, fill=CARD, outline=LINE, width=2)
    d.text((72, 424), "关键在每一步", font=f(22, True), fill=INK)
    d.text((72, 466), "· 每个节点都有对应的沟通与确认，企业可随时了解进展。", font=f(16), fill=(74, 96, 132))
    d.text((72, 492), "· 一对一顾问对接，遇到问题时有明确的对接人。", font=f(16), fill=(74, 96, 132))
    im.save(os.path.join(COVERS, "local-service-guide.jpg"))
    print("local-service-guide.jpg")


ai_trademark()
trusteeship()
local_service()
print("ALL DONE")
