# -*- coding: utf-8 -*-
"""生成全站静态页面。运行：python build.py"""
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import *
from tpl import page, web_page_jsonld, org_jsonld

SITE = r"D:\项目管理文件夹\2026-11-19-15-27-25\site"
os.chdir(SITE)

def write(path, html):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)

def seo(key):
    """从统一配置取 (title, description, keywords)，避免各页面重复硬编码。"""
    t, d, k = SEO[key]
    return t, d, k

def crumb(*items):
    parts = ['<a href="/">首页</a>']
    for name, href in items:
        parts.append((' / <a href="/%s">%s</a>' % (href, name)) if href else (' / ' + name))
    return '<div class="crumb">' + ''.join(parts) + '</div>'

def ph(title, sub, en=""):
    enhtml = '<div class="ph-en">%s</div>' % en if en else ''
    return '''<section class="page-hero">
  <div class="hero-city"></div>
  <div class="container page-hero-inner">
%s<h1>%s</h1><p class="ph-sub">%s</p>
  </div>
</section>''' % (enhtml, title, sub)

# ============ 首页 ============
# 集团式彩色渐变（与集团官网 biz-ico 一致的多彩配色）
GRADS = [
    "linear-gradient(135deg,#2b7bff,#4d9bff)",
    "linear-gradient(135deg,#e2157f,#ff7a4d)",
    "linear-gradient(135deg,#7a4bff,#a06bff)",
    "linear-gradient(135deg,#2fbfe0,#2b7bff)",
    "linear-gradient(135deg,#0b47d6,#5b5bff)",
    "linear-gradient(135deg,#ffa62b,#ff7a4d)",
    "linear-gradient(135deg,#1fb894,#2fbfe0)",
]
# 图标统一用两字中文标签（用户规则：所有图标类元素均用两字，不用单字/小字）
SERVICE_GLYPH = {"patent":"专利","trademark":"商标","copyright":"版权","international":"涉外","litigation":"维权","project":"申报","operation":"托管"}

def build_index():
    def sector_card(s, i):
        return '''<a class="sector-card" href="/service-%s.html">
      <div class="sector-ico" style="background:%s">%s</div>
      <div class="sector-name">%s</div>
      <div class="sector-desc">%s</div>
      <span class="sector-more">了解详情</span>
    </a>''' % (s["id"], GRADS[i%len(GRADS)], SERVICE_GLYPH.get(s["id"], s["name"][0]), s["name"], s["desc"])
    # 上三下四，两行各自居中，卡片等大
    sector_top = "".join(sector_card(s, i) for i, s in enumerate(SERVICES[:3]))
    sector_bottom = "".join(sector_card(s, i) for i, s in enumerate(SERVICES[3:], start=3))
    advs = "".join('''<div class="adv-item"><div class="adv-icon adv-icon--2" style="background:%s">%s</div><h3>%s</h3><p>%s</p></div>''' % (GRADS[i%len(GRADS)], ["团队","方案","服务","效率","保障","协同"][i%6], t, d) for i,(t,d) in enumerate(ADVANTAGES))
    # 首页资讯展示3条非通知类文章，保持封面风格统一（通知公告由新闻中心/通知栏目呈现）
    home_news = [n for n in NEWS if n["cat"] != "通知公告"][:3]
    news = "".join('''<a class="news-card" href="/%s">
      <div class="news-card__img" style="background-image:url('/%s')"></div>
      <div class="news-card__body"><div class="news-meta"><span class="news-cat">%s</span><span>%s</span></div>
      <div class="news-card__title">%s</div><div class="news-card__desc">%s</div>
      <span class="news-card__more">阅读全文 →</span></div>
    </a>''' % (n["file"], n["cover"], n["cat"], n["date"], n["title"], n["desc"]) for n in home_news)
    body = '''
<section class="hero">
  <div class="hero-city"></div>
  <div class="container hero-inner">
  <div>
    <div class="hero-eyebrow">%s</div>
    <h1>守护创新<br><em>成就价值</em></h1>
    <p class="hero-lead">%s（简称莞促知产，官网 %s）是莞促集团旗下关联机构。我们拥有一批在专利申请、商标注册、高新认定、知识产权维权等方面资深的代理人团队，为企业提供一站式的知识产权与科技创新解决方案。</p>
    <div class="hero-btns">
      <a class="btn btn--gold btn--lg" href="/services.html">专业服务</a>
      <a class="btn btn--ghost btn--lg" href="/about.html">了解莞促</a>
    </div>
  </div>
  <div class="hero-visual">
    <div class="hero-ring"></div><div class="hero-ring two"></div>
    <div class="hero-badge"><img src="/assets/img/logo-blue.png" alt="莞促知产"></div>
    <span class="float-tag t1"><b>专利</b> · 商标 · 版权</span>
    <span class="float-tag t2">国家级<b>知识产权</b>服务</span>
    <span class="float-tag t3">一对一<b>专属顾问</b></span>
    <span class="float-tag t4">扎根东莞 · <b>服务湾区</b></span>
  </div>
</div></section>

<section class="stats"><div class="container stats-inner">
  <div class="stat"><div class="stat-num">7 大业务板块</div><div class="stat-label">确权 · 运用 · 保护 · 管理</div></div>
  <div class="stat"><div class="stat-num">一对一顾问</div><div class="stat-label">专属对接，全程跟进</div></div>
  <div class="stat"><div class="stat-num">当天申报</div><div class="stat-label">问题第一时间处理</div></div>
  <div class="stat"><div class="stat-num">莞促集团旗下</div><div class="stat-label">连锁运营，协同支撑</div></div>
</div></section>

<section class="section section--alt"><div class="container">
  <div class="section-head"><div class="section-kicker">Our Services</div>
    <h2 class="section-title">七大板块，护航创新全程</h2>
    <p class="section-sub">从确权、运用到保护、管理，专业分工协同推进，为企业构建完整的知识产权保护与价值实现体系。</p>
  </div>
  <div class="sector-rows">
    <div class="sector-row sector-row--top">%s</div>
    <div class="sector-row sector-row--bottom">%s</div>
  </div>
</div></section>

<section class="section section--alt"><div class="container">
  <div class="section-head"><div class="section-kicker">Why Us</div>
    <h2 class="section-title">为什么选择莞促知产</h2>
    <p class="section-sub">专业团队、规范流程、严格保密，以长期服务陪伴企业成长。</p>
  </div>
  <div class="adv-grid">%s</div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head"><div class="section-kicker">News</div>
    <h2 class="section-title">近期资讯</h2>
    <p class="section-sub">政策法规、专业解读与行业动态，持续为企业传递知识产权领域的有用信息。</p>
  </div>
  <div class="news-grid">%s</div>
  <div style="text-align:center;margin-top:34px"><a class="btn btn--outline" href="/news.html">查看全部资讯 →</a></div>
</div></section>

<section class="cta"><div class="container cta-inner">
  <h2>让 <em>知识产权</em> 成为企业增长的护栏</h2>
  <p>无论是确权申请、维权保护，还是科技项目申报，欢迎与我们沟通需求。</p>
  <div class="cta-btns">
    <a class="btn btn--gold btn--lg" href="/contact.html">业务咨询</a>
    <a class="btn btn--ghost btn--lg" href="/process.html">了解服务流程</a>
  </div>
</div></section>
''' % (LOC, BRAND, BASE, sector_top, sector_bottom, advs, news)
    service_nodes = [{
        "@type": "Service",
        "name": s["name"],
        "serviceType": s["name"],
        "description": s["desc"],
        "provider": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
        "areaServed": {"@type": "AdministrativeArea", "name": "东莞市"},
        "url": BASE + "/service-%s.html" % s["id"],
    } for s in SERVICES]
    write("index.html", page(
        *seo("index"), "", body, active="index",
        jsonld={"@context": "https://schema.org", "@graph": [org_jsonld()] + service_nodes}))

# ============ 关于莞促 ============
def build_about():
    body = ph("关于莞促", "了解我们的定位、团队与服务理念", "ABOUT US") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="content-block">
    <h2>事务所简介</h2>
    <div class="lead-box">广东莞促知识产权代理事务所（普通合伙），简称莞促知产，官方网站 %s，是莞促集团旗下关联的公司，在集团管理下实行连锁运营，下设 8 家分公司及 1 家自主产权科技孵化器。</div>
    <p>我们拥有一批在专利申请、商标注册、高新认定、知识产权维权等方面资深的强大专业代理人团队，为客户提供一站式的解决方案。</p>
    <p>所有知识产权案件当天申报，涉及相关问题在第一时间处理，提供一对一顾问服务，并具备完善的售后保障体系。严格遵守执业道德，忠诚执业信仰，公司建立有严格的保密体系，与客户之间所有业务均签订规范的保密协议。</p>
  </div>
  <div class="content-block">
    <h2>主体名称说明</h2>
    <p>本站为广东莞促知识产权代理事务所（普通合伙）官方网站，对外简称莞促知产，域名为 %s。事务所专注于专利代理、商标代理、版权登记、涉外知识产权、维权与法律、科技项目申报及知产运营托管服务，与企业服务、财税及产业投资等其他集团业务分属不同主体。</p>
    <p>名称相近的莞促（广东）知识产权代理有限公司、东莞市莞促知识产权代理有限公司为其他市场主体，与本站所属事务所并非同一机构。企业在办理知识产权业务时，请以本站公布的机构名称、联系方式与办公地址为准，避免混淆。</p>
  </div>
  <div class="content-block">
    <h2>服务网络</h2>
    <p>依托集团连锁运营体系，事务所下设 8 家分公司及 1 家自主产权科技孵化器，形成覆盖多地的服务网络，为湾区企业提供贴近、便捷的知识产权服务。</p>
    <div class="card-grid" style="margin-top:18px">
      <div class="mini-card"><div class="mi">8</div><h4>家分公司</h4><p>连锁运营，就近服务</p></div>
      <div class="mini-card"><div class="mi">1</div><h4>家科技孵化器</h4><p>自主产权，产业协同</p></div>
      <div class="mini-card"><div class="mi">1:1</div><h4>专属顾问</h4><p>一对一对接服务</p></div>
      <div class="mini-card"><div class="mi">全天</div><h4>当天申报</h4><p>问题第一时间处理</p></div>
    </div>
  </div>
  <div class="content-block">
    <h2>我们的承诺</h2>
    <ul>
      <li>严格遵守执业道德，忠诚执业信仰，规范执业。</li>
      <li>对商业信息、公司信息、专利信息严格保密，签订规范保密协议。</li>
      <li>案件当天申报，相关问题第一时间响应处理。</li>
      <li>一对一顾问服务，配套完善的售后保障体系。</li>
    </ul>
  </div>
</div>''' % (BASE, BASE)
    write("about.html", page(*seo("about"), "about.html", body, active="about", jsonld=web_page_jsonld("关于莞促", "事务所简介与服务理念", "about.html", "AboutPage")))

def build_group():
    body = ph("莞促集团", "扎根东莞，与产业共同成长", "GUANCU GROUP") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="content-block">
    <h2>集团概览</h2>
    <p>莞促集团（www.guancu.com）从企业事务代理起步，已形成覆盖企业服务、财税工商、知识产权、数字科技、产业投资与教育文旅的协同格局，以多家成员与投资企业，为湾区企业提供全周期专业支持。</p>
    <p>集团秉持“扎根东莞，与产业共同成长”的发展理念，主张“把专业做深，把协同做实”，围绕企业经营的真实需求组织能力，以持续服务陪伴企业成长。</p>
  </div>
  <div class="content-block">
    <h2>六大业务板块</h2>
    <div class="card-grid">
      <div class="mini-card"><div class="mi mi--2">总部</div><h4>企业总部管理与咨询</h4><p>集团管控、组织设计与经营顾问</p></div>
      <div class="mini-card"><div class="mi mi--2">财税</div><h4>财税与工商服务</h4><p>注册记账、审计税筹与资质代办</p></div>
      <div class="mini-card"><div class="mi mi--2">知产</div><h4>知识产权与科技申报</h4><p>商标专利、著作权与项目申报</p></div>
      <div class="mini-card"><div class="mi mi--2">数科</div><h4>数字科技与大数据</h4><p>数据服务、软件开发与系统集成</p></div>
      <div class="mini-card"><div class="mi mi--2">投资</div><h4>产业投资与园区运营</h4><p>产业投资、园区管理与新能源</p></div>
      <div class="mini-card"><div class="mi mi--2">文旅</div><h4>教育与文旅发展</h4><p>教育投资、文旅运营与传媒</p></div>
    </div>
  </div>
  <div class="content-block">
    <h2>我们的定位</h2>
    <p>广东莞促知识产权代理事务所是集团“知识产权与科技申报”板块的专业承接平台。依托集团的资源与协同优势，我们专注于知识产权的确权、运用、保护与管理，并与集团财税、工商、科技服务等领域形成协同，为客户提供更完整的解决方案。</p>
    <div style="text-align:center;margin-top:22px"><a class="btn btn--primary" href="https://www.guancu.com/" target="_blank" rel="noopener">访问莞促集团官网 →</a></div>
  </div>
</div>'''
    write("group.html", page(*seo("group"), "group.html", body, active="about", jsonld=web_page_jsonld("莞促集团", "集团概览与业务板块", "group.html", "AboutPage")))

def build_culture():
    cult = "".join('''<div class="cult-card"><div class="cc-label">%s</div><div class="cc-main">%s</div></div>''' % p for p in [
        ("事务所定位 POSITION", CULTURE["position"]),
        ("服务宗旨 PURPOSE", CULTURE["purpose"]),
        ("使命 MISSION", CULTURE["mission"]),
        ("愿景 VISION", CULTURE["vision"]),
    ])
    vals = "".join('''<div class="value-item"><div class="v-name">%s</div><div class="v-desc">%s</div></div>''' % p for p in CULTURE["values"])
    body = ph("企业文化", "与莞促集团一脉相承的价值主张", "CULTURE") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="lead-box" style="text-align:center">承接莞促集团“扎根东莞，与产业共同成长”的发展理念与“把专业做深，把协同做实”的务实精神，形成以专业、诚信、协同、长期为核心的文化基调。</div>
  <div class="cult-grid" style="margin-bottom:28px">%s</div>
  <div class="section-head" style="margin-bottom:22px"><h2 class="section-title" style="font-size:26px">核心价值观</h2></div>
  <div class="values-grid">%s</div>
  <div class="content-block" style="margin-top:28px;text-align:center">
    <h2 style="border:none;padding:0">企业精神</h2>
    <p style="font-size:22px;color:var(--gold-500);font-weight:700">%s</p>
  </div>
</div>''' % (cult, vals, CULTURE["spirit"])
    write("culture.html", page(*seo("culture"), "culture.html", body, active="about", jsonld=web_page_jsonld("企业文化", "企业文化与价值主张", "culture.html", "AboutPage")))

def build_team():
    items = [("团队", "专业代理人团队", "覆盖专利、商标、版权等领域，具备扎实的专业能力与实务经验。"),
             ("专利", "专利代理专家", "擅长专利挖掘、撰写与审查意见答复，处理复杂专利事务。"),
             ("商标", "商标版权顾问", "专注商标确权、异议复审与版权登记，熟悉审查实践。"),
             ("申报", "项目申报顾问", "熟悉高企认定、贯标等政策，辅导企业高效申报。"),
             ("涉外", "涉外服务团队", "对接 PCT、马德里体系，支持企业海外知识产权布局。"),
             ("客服", "客户服务员", "一对一跟进案件进度，及时同步关键节点信息。")]
    cards = "".join('''<div class="mini-card"><div class="mi mi--2">%s</div><h4>%s</h4><p>%s</p></div>''' % item for item in items)
    body = ph("专业团队", "专业分工，对口服务每一项业务", "OUR TEAM") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="content-block">
    <h2>团队构成</h2>
    <p>我们拥有一批在专利申请、商标注册、高新认定、知识产权维权等方面资深的强大专业代理人团队。依托专业分工机制，按业务类型匹配对应团队，让每一项业务都获得专业的处理。</p>
    <div class="card-grid" style="margin-top:20px">%s</div>
  </div>
  <div class="content-block">
    <h2>服务方式</h2>
    <ul>
      <li>专家级顾问一对一服务，明确对接人与沟通机制。</li>
      <li>案件当天申报，关键节点主动同步。</li>
      <li>严格保密，签订规范保密协议。</li>
      <li>配套完善售后保障体系，交付后持续跟进。</li>
    </ul>
  </div>
</div>''' % cards
    write("team.html", page(*seo("team"), "team.html", body, active="about", jsonld=web_page_jsonld("专业团队", "团队构成与服务方式", "team.html", "AboutPage")))

def build_honors():
    cards = "".join('''<div class="mini-card"><div class="mi mi--2">%s</div><h4>%s</h4><p>专业资质与行业认可</p></div>''' % (h[:2], h) for h in HONORS)
    body = ph("荣誉资质", "规范执业，诚信经营", "HONORS") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="content-block">
    <h2>公司资质</h2>
    <p>我们在传承中发展，在感恩中前行。事务所持有专利代理机构执业许可，并为行业协会会员单位，连续获得多项信用与诚信类认定。</p>
    <div class="card-grid" style="margin-top:20px">%s</div>
  </div>
  <div class="content-block">
    <h2>合作与认可</h2>
    <p>%s。我们将继续以规范执业和诚信服务，为客户创造长期价值。</p>
  </div>
</div>''' % (cards, PARTNERS_NOTE)
    write("honors.html", page(*seo("honors"), "honors.html", body, active="about", jsonld=web_page_jsonld("荣誉资质", "专业资质与行业认可", "honors.html", "AboutPage")))

# ============ 专业服务总览 ============
def build_services():
    sectors = "".join('''<a class="sector-card" href="/service-%s.html">
      <div class="sector-ico" style="background:%s">%s</div>
      <div class="sector-name">%s</div>
      <div class="sector-desc">%s</div>
      <span class="sector-more">查看服务</span></a>''' % (s["id"], GRADS[i%len(GRADS)], SERVICE_GLYPH.get(s["id"], s["name"][0]), s["name"], s["desc"]) for i,s in enumerate(SERVICES))
    list_items = [{"@type":"ListItem","position":i+1,"name":s["name"],"url":BASE+"/service-"+s["id"]+".html"} for i,s in enumerate(SERVICES)]
    service_nodes = [{
        "@type": "Service",
        "name": s["name"],
        "serviceType": s["name"],
        "description": s["desc"],
        "provider": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
        "areaServed": {"@type": "AdministrativeArea", "name": "东莞市"},
        "url": BASE + "/service-%s.html" % s["id"],
    } for s in SERVICES]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "ItemList", "itemListElement": list_items, "name": "莞促知产专业服务"},
    ] + service_nodes}
    body = ph("专业服务", "从确权到维权，从申报到运营的全链条服务", "OUR SERVICES") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="lead-box">以客户需求和产品发展理念为驱动力，围绕知识产权的创造、运用、保护与管理，形成七大专业服务板块，为企业提供一站式解决方案。</div>
  <div class="sector-grid">%s</div>
  <div class="content-block" style="margin-top:28px">
    <h2>东莞本地服务</h2>
    <ul>%s</ul>
  </div>
  <div class="content-block" style="margin-top:28px;text-align:center">
    <h2 style="border:none;padding:0">需要哪方面的帮助？</h2>
    <p>欢迎说明业务类型与企业情况，我们将匹配专业团队与您对接。</p>
    <a class="btn btn--gold" href="/contact.html" style="margin-top:10px">立即咨询 →</a>
  </div>
</div>''' % (sectors, "".join('<li><a href="/%s">%s</a></li>' % (c["file"], c["kw"]) for c in CITY_PAGES))
    write("services.html", page(*seo("services"), "services.html", body, active="services", jsonld=ld))

def build_service_detail(s):
    items = "".join('''<div class="item-card"><h4>%s</h4><p>%s</p></div>''' % p for p in s["items"])
    others = "".join('''<a class="sector-card" href="/service-%s.html" style="padding:22px"><div class="sector-ico" style="width:48px;height:48px;border-radius:15px;font-size:20px;background:%s">%s</div><div class="sector-name" style="font-size:17px">%s</div></a>''' % (o["id"], GRADS[i%len(GRADS)], SERVICE_GLYPH.get(o["id"], o["name"][0]), o["name"]) for i,o in enumerate(SERVICES) if o["id"] != s["id"])
    body = ph(s["name"], s["desc"], s["en"]) + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="content-block">
    <h2>服务概述</h2>
    <p>%s</p>
    <p>%s</p>
  </div>
  <div class="content-block">
    <h2>服务内容</h2>
    <div class="item-list">%s</div>
  </div>
  <div class="content-block">
    <h2>服务流程</h2>
    <p>需求沟通 → 方案梳理 → 资料准备 → 服务实施 → 交付跟进。专业团队全程对接，关键节点及时同步。</p>
    <div style="text-align:center;margin-top:16px"><a class="btn btn--outline" href="/process.html">查看完整服务流程 →</a></div>
  </div>
  <div class="section-head" style="margin:34px 0 22px"><h2 class="section-title" style="font-size:26px">其他服务</h2></div>
  <div class="sector-grid">%s</div>
</div>''' % (s["desc"], s["short"]+"。", items, others)
    fn = "service-"+s["id"]+".html"
    st, sd, sk = SERVICE_SEO[s["id"]]
    write(fn, page(st, sd, sk, fn, body, active="services", jsonld=web_page_jsonld(s["name"], s["desc"], fn, "ServicePage")))

# ============ 东莞地域核心词落地页 ============
def build_city_pages():
    for c in CITY_PAGES:
        blocks = []
        for title, paras in c["sections"]:
            ps = "".join("<p>%s</p>" % p for p in paras)
            blocks.append('<div class="content-block"><h2>%s</h2>%s</div>' % (title, ps))
        blocks_html = "".join(blocks)
        faq_items = "".join(
            '<div class="faq-item"><div class="faq-q"><span class="qmark">问</span><span>%s</span></div><div class="faq-a"><strong>答：</strong>%s</div></div>' % (q, a)
            for q, a in c["faqs"]
        )
        related = "".join(
            '<li><a href="/%s">%s</a></li>' % (o["file"], o["kw"])
            for o in CITY_PAGES if o["file"] != c["file"]
        )
        body = ph(c["kw"], c["service"], "DONGGUAN SERVICE") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="lead-box">%s</div>
  %s
  <div class="content-block">
    <h2>常见问题</h2>
    %s
  </div>
  <div class="content-block">
    <h2>相关服务</h2>
    <ul>%s</ul>
    <div style="text-align:center;margin-top:18px">
      <a class="btn btn--gold" href="/contact.html">咨询 %s →</a>
    </div>
  </div>
</div>''' % (c["lead"], blocks_html, faq_items, related, c["kw"])
        # Service + LocalBusiness 结构化数据，标注东莞本地服务属性与 FAQ
        ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Service",
                    "name": c["service"],
                    "serviceType": c["kw"],
                    "description": c["desc"],
                    "provider": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
                    "areaServed": {"@type": "AdministrativeArea", "name": "东莞市"},
                    "url": BASE + "/" + c["file"],
                },
                {
                    "@type": "FAQPage",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in c["faqs"]
                    ],
                },
            ],
        }
        write(c["file"], page(c["title"], c["desc"], c["keywords"], c["file"], body,
                              active="services", jsonld=ld))

# ============ 服务流程 ============
def build_process():
    steps = "".join('''<div class="step"><div class="step-num">%s</div><h3>%s</h3><p>%s</p></div>''' % p for p in PROCESS)
    body = ph("服务流程", "从一次沟通，到长期同行", "SERVICE PROCESS") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="content-block"><h2>五步服务流程</h2>
    <div class="process" style="margin-top:24px">%s</div></div>
  <div class="content-block">
    <h2>服务保障</h2>
    <ul>
      <li>专家级顾问一对一服务，明确对接人与响应机制。</li>
      <li>案件当天申报，涉及问题第一时间处理。</li>
      <li>商业信息、公司信息、专利信息严格保密，签订规范保密协议。</li>
      <li>完善的售后保障体系，交付后持续跟进。</li>
    </ul>
  </div>
</div>''' % steps
    write("process.html", page(*seo("process"), "process.html", body, active="process", jsonld=web_page_jsonld("服务流程", "五步服务流程与服务保障", "process.html")))

# ============ 新闻资讯 ============
def news_listing(title, sub, en, items, fn, active, cats=None):
    cards = "".join('''<a class="news-card" href="/%s">
      <div class="news-card__img" style="background-image:url('/%s')"></div>
      <div class="news-card__body"><div class="news-meta"><span class="news-cat">%s</span><span>%s</span></div>
      <div class="news-card__title">%s</div><div class="news-card__desc">%s</div>
      <span class="news-card__more">阅读全文 →</span></div></a>''' % (n["file"], n["cover"], n["cat"], n["date"], n["title"], n["desc"]) for n in items)
    body = ph(title, sub, en) + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="news-grid">%s</div>
</div>''' % cards
    key = fn.replace(".html", "")
    write(fn, page(*seo(key), fn, body, active=active, jsonld=web_page_jsonld(title, sub, fn, "CollectionPage")))

def build_news():
    # 统一资讯中心：一个栏目发布通知公告、政策速递、事务所动态、知产课堂等文章，带分类筛选与分页
    cards = "".join('''<a class="news-card" href="/%s" data-cat="%s">
      <div class="news-card__img" style="background-image:url('/%s')"></div>
      <div class="news-card__body"><div class="news-meta"><span class="news-cat">%s</span><span>%s</span></div>
      <div class="news-card__title">%s</div><div class="news-card__desc">%s</div>
      <span class="news-card__more">阅读全文 →</span></div></a>''' % (n["file"], n["cat"], n["cover"], n["cat"], n["date"], n["title"], n["desc"]) for n in NEWS)
    cats = ["全部"] + list(dict.fromkeys(n["cat"] for n in NEWS))
    tabs = "".join('<span class="news-tab%s" data-filter="%s">%s</span>' % (" active" if c=="全部" else "", c, c) for c in cats)
    body = ph("新闻资讯", "通知公告、政策速递、事务所动态与专业知识解读", "NEWS & INSIGHTS") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="news-tabs">%s</div>
  <div class="news-grid" id="newsGrid">%s</div>
  <div class="news-pager" id="newsPager" aria-label="资讯分页"></div>
</div>
<script>
(function(){
  var pageSize=9;
  var tabs=Array.prototype.slice.call(document.querySelectorAll('.news-tab'));
  var cards=Array.prototype.slice.call(document.querySelectorAll('#newsGrid .news-card'));
  var pager=document.getElementById('newsPager');
  var grid=document.getElementById('newsGrid');
  var filter='全部';
  var current=1;
  function visibleCards(){
    return cards.filter(function(c){
      return filter==='全部'||c.getAttribute('data-cat')===filter;
    });
  }
  function render(){
    var list=visibleCards();
    var total=Math.max(1,Math.ceil(list.length/pageSize));
    if(current>total) current=total;
    cards.forEach(function(c){c.style.display='none'});
    list.slice((current-1)*pageSize,current*pageSize).forEach(function(c){c.style.display=''});
    var html='<button class="pager-btn" data-page="'+(current-1)+'"'+(current===1?' disabled':'')+'>上一页</button>';
    for(var i=1;i<=total;i++){
      html+='<button class="pager-btn'+(i===current?' is-active':'')+'" data-page="'+i+'">'+i+'</button>';
    }
    html+='<button class="pager-btn" data-page="'+(current+1)+'"'+(current===total?' disabled':'')+'>下一页</button>';
    pager.innerHTML=html;
    Array.prototype.slice.call(pager.querySelectorAll('.pager-btn')).forEach(function(b){
      b.addEventListener('click',function(){
        if(b.disabled) return;
        current=parseInt(b.getAttribute('data-page'),10);
        render();
        var anchor=document.querySelector('.news-tabs');
        var y=anchor.getBoundingClientRect().top+window.pageYOffset-130;
        window.scrollTo({top:y<0?0:y,behavior:'smooth'});
      });
    });
  }
  tabs.forEach(function(t){
    t.addEventListener('click',function(){
      tabs.forEach(function(x){x.classList.remove('active')});
      t.classList.add('active');
      filter=t.getAttribute('data-filter');
      current=1;
      render();
    });
  });
  render();
})();
</script>''' % (tabs, cards)
    write("news.html", page(*seo("news"), "news.html", body, active="news", jsonld=web_page_jsonld("新闻资讯", "通知公告、政策与专业知识资讯", "news.html", "CollectionPage")))

    news_listing("通知公告", "本所服务通知与重要事项公告", "NOTICE", [n for n in NEWS if n["cat"]=="通知公告"] or NEWS[:2], "notice.html", "news")
    news_listing("知产课堂", "用通俗的方式讲清专业知识", "IP CLASSROOM", [n for n in NEWS if n["cat"]=="知产课堂"] or NEWS[:3], "knowledge.html", "news")
    news_listing("政策速递", "及时传递知识产权与科技政策要点", "POLICY", [n for n in NEWS if n["cat"]=="政策速递"] or NEWS[:3], "policy.html", "news")

# 文章正文（按文章标题提供贴合内容；键为文件名，未提供则用通用模板）
# 文章 → 东莞地域落地页内链映射（集中主关键词权重）
CITY_LINK_BY_ARTICLE = {
    "news/n106.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n107.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n104.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n105.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n102.html": ("service-project.html", "高新技术企业认定"),
    "news/n103.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n100.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n101.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n97.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n98.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n95.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n96.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n93.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n94.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n91.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n92.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n89.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n90.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n87.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n88.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n85.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n86.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n83.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n84.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n81.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n82.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n79.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n80.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n77.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n78.html": ("dongguan-zhishichanquan.html", "东莞知识产权代理"),
    "news/n75.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n76.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n74.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n72.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n73.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),

    # 最新两篇（12-03）
    "news/n70.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n71.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    # 最新两篇（12-02）
    "news/n68.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n69.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    # 最新三篇（12-01）
    "news/n65.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n66.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n67.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    # 最新五篇（11-30）
    "news/n60.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n61.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n62.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n63.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n64.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    # 商标类 → 东莞商标注册
    "news/n57.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n58.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n59.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n52.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n53.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n54.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n55.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n47.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n48.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n51.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n49.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n50.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n44.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n45.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n46.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n41.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n43.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n42.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n40.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n19.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n34.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n35.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n36.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n11.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n14.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n28.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    "news/n27.html": ("dongguan-shangbiao-zhuce.html", "东莞商标注册"),
    # 专利类 → 东莞专利申请
    "news/n20.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n29.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n37.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n38.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n05.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n08.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    "news/n10.html": ("dongguan-zhuanli-shenqing.html", "东莞专利申请"),
    # 布局/高企/综合类 → 东莞知识产权
    "news/n24.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n30.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n23.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n22.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n25.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n31.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n32.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n33.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
    "news/n39.html": ("dongguan-zhishichanquan.html", "东莞知识产权"),
}

ARTICLE_BODIES = {
    "news/n106.html": [
        "一家松山湖精密部件企业手里有十几件发明专利，真正自己实施的只有几件，其余证书长期躺在档案柜里；同一时间，周边配套厂商却在反复研发投入相近的结构。企业在东莞专利申请上持续投入，却很少把已授权专利转成可交易的许可收益。专利开放许可提供了一条把「闲置证书」接上产业需求的公开通道，东莞知识产权代理在实务里需要把它和普通许可的边界讲清楚。",
        "一、什么是专利开放许可：专利法第五十条至第五十二条的制度框架",
        "《中华人民共和国专利法》自2021年6月1日起施行的第四次修正新增第六章「专利实施的特别许可」。第五十条规定，专利权人自愿以书面方式向国务院专利行政部门声明愿意许可任何单位或者个人实施其专利，并明确许可使用费支付方式、标准的，由国务院专利行政部门予以公告，实行开放许可；就实用新型、外观设计专利提出开放许可声明的，应当提供专利权评价报告。第五十一条规定，任何单位或者个人有意愿实施开放许可专利的，以书面方式通知专利权人，并依照公告的支付方式、标准支付许可使用费后，即获得专利实施许可；开放许可实施期间，对专利权人缴纳专利年费相应给予减免；实行开放许可的专利权人可以与被许可人协商后给予普通许可，但不得就该专利给予独占或者排他许可。第五十二条同时规定了纠纷的调解与诉讼路径。",
        "二、如何办理与需要注意什么：三个常见问答",
        "问：开放许可声明能随时撤回吗？答：第五十条规定，撤回应以书面方式提出并由国务院专利行政部门公告，声明被公告撤回不影响在先给予的开放许可的效力。问：所有专利都能声明开放许可吗？答：据国家知识产权局公开办理要求，提出声明的专利应为已授权公告且处于有效状态，请求人应为专利登记簿副本记载的全体专利权人，实用新型与外观设计还需提交结论支持专利权有效的评价报告。问：开放许可等于放弃独占权吗？答：在声明有效期内，该专利不能再授出独占或排他许可，但仍可按第五十一条给予普通许可，许可费标准由专利权人在声明时公开。",
        "三、现象、原因与影响：为什么授权专利容易长期闲置",
        "现象是，不少制造企业重视东莞专利申请数量和授权率，却缺少专利分级、年费测算与许可定价的后续管理，原因在于把专利当作防御性证书或项目申报材料，没有把实施转化纳入研发与经营考核。影响有三层：年费持续支出却无收益回流，专利资产在账面上难以体现价值，产业链上下游重复研发造成资源浪费。判断是，随着开放许可配套服务与评价报告机制完善，松山湖知识产权运营会从「单件许可谈判」向「批量公开挂牌」延伸，提前做好专利分级的企业更容易把技术变成稳定现金流。",
        "四、东莞知识产权代理的适用场景与服务建议",
        "适用场景包括高校院所与龙头企业闲置专利的对外转化、零部件配套企业寻找可实施技术方案、需要降低年费负担的存量专利组合，以及高企认定与知识产权运营中需要证明实施转化能力的企业。服务建议是：先按技术领域与使用频次对存量专利分级，筛出有效且可实施的专利；再核对专利权人、年费节点与评价报告结论，明确许可费标准；最后把开放许可声明与在先合同、独占许可安排逐一比对，避免与既有排他约定冲突。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请的权属梳理、年费管理与转化安排提供本地服务，具体以国家知识产权局现行规定为准。",
        "写在最后",
        "开放许可不是简单公开一个价格，而是把专利的有效状态、许可边界和年费减免放进同一套规则。东莞知识产权代理在做好东莞专利申请的同时，帮企业把闲置专利分级、把声明条件核清，松山湖知识产权才能真正从证书数量走向实施收益。",
    ],
    "news/n107.html": [
        "一家东莞消费品企业把自有品牌授权给多家加盟商，合同只写「允许使用商标」，既未约定许可类型，也未报备案。后来其中一家加盟商超范围使用标识引发投诉，企业想追究责任，却发现自身对同一区域还签过另一份授权。东莞商标注册只是确权起点，授权规则不清会抵消前期投入，也是东莞知识产权代理的高频咨询。",
        "一、什么是商标使用许可：商标法第四十三条的四个动作",
        "《中华人民共和国商标法》第四十三条规定，商标注册人可以通过签订商标使用许可合同，许可他人使用其注册商标；许可人应当监督被许可人使用其注册商标的商品质量，被许可人应当保证使用该注册商标的商品质量；经许可使用他人注册商标的，必须在使用该注册商标的商品上标明被许可人的名称和商品产地；许可他人使用其注册商标的，许可人应当将其商标使用许可报商标局备案，由商标局公告，商标使用许可未经备案不得对抗善意第三人。四个动作分别对应合同约定、质量监督、标识标注与公示备案，缺一都会留下风险敞口。",
        "二、三类许可差在哪：司法解释第三条与第四条",
        "《最高人民法院关于审理商标民事纠纷案件适用法律若干问题的解释》（2020年修正）第三条将商标使用许可分为三类：独占使用许可，指在约定期间、地域和方式内仅许可一个被许可人使用，商标注册人依约定也不得使用；排他使用许可，指仅许可一个被许可人使用，注册人自己可以使用但不得另行许可他人；普通使用许可，指注册人可自行使用并可许可他人使用。第四条进一步明确发生侵权时的起诉资格：独占被许可人可自行起诉，排他被许可人可共同起诉或在注册人不起诉时自行起诉，普通被许可人须经明确授权方可起诉。第十九条还明确，未备案不影响合同效力，但当事人另有约定的除外。",
        "三、需要注意什么：三个常见问答",
        "问：合同签了却没备案，授权是不是无效？答：按上述司法解释第十九条，未备案不影响许可合同效力，但依据商标法第四十三条不得对抗善意第三人。问：商标转让后，原来的许可合同自动失效吗？答：按司法解释第二十条，商标转让不影响转让前已生效许可合同的效力，但合同另有约定的除外。问：加盟商只被允许在门店使用，能顺手印到包装和线上店铺吗？答：不能，许可范围应写明类别、地域、期限与使用方式。",
        "四、现象、原因与影响：为什么「先授权、后补备案」容易埋雷",
        "现象是，品牌方在招商旺季先让加盟商把标识用起来，备案材料却一拖再拖；等到重复授权、商标转让或侵权诉讼发生，才回头找合同与备案记录。原因在于把备案当成可选项，忽视了公示对抗效力与质量监督义务。影响有两层：一是重复许可时未备案的在先被许可人难以对抗在后善意第三人，二是标注信息与商品质量失控会削弱品牌信誉。判断是，随着连锁经营与线上分销扩张，东莞商标注册后的授权管理会越来越依赖「合同分类、备案公示、质量留痕」三件事同时到位。",
        "五、东莞商标注册与东莞知识产权代理的适用场景与服务建议",
        "适用场景包括品牌加盟授权、制造企业向经销商开放自有品牌、集团内部商标许可，以及商标转让前的既有许可核查。服务建议是：先明确许可类型，在合同中写明类别、地域、期限与终止后的库存处理；再核对商品上是否标明被许可人名称和商品产地，留存质量监督记录；最后按商标法第四十三条办理备案公告并更新台账。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册的授权备案、合同梳理与争议预防提供本地服务，具体以国家知识产权局现行规定为准。",
        "写在最后",
        "商标授权的核心不是交出标识，而是把权利边界、质量责任与公示效力一同定下来。把三类许可写进合同，再完成备案与标注，东莞商标注册的价值才能在松山湖知识产权运营中稳妥放大。",
    ],
    "news/n104.html": [
        "一家松山湖智能装备企业收到研发工程师的离职结算单，对方提出把任职期间完成的几件发明专利按实施效益补付报酬；企业主翻出劳动合同，却发现里面只写了「工资已包含知识产权对价」，没有单独的奖酬条款。分歧不在专利归属，而在奖酬怎么算。东莞专利申请做得多，配套制度却常被忽略，这类争议在东莞知识产权代理实务里正变得常见。",
        "一、什么是职务发明奖酬：专利法第十五条的两层要求",
        "《中华人民共和国专利法》第十五条规定，被授予专利权的单位应当对职务发明创造的发明人或者设计人给予奖励；发明创造专利实施后，根据其推广应用的范围和取得的经济效益，对发明人或者设计人给予合理的报酬。同一条还明确，国家鼓励被授予专利权的单位实行产权激励，采取股权、期权、分红等方式，使发明人或者设计人合理分享创新收益。奖励对应授权，报酬对应实施，两个环节不能混为一谈，也不能用一句概括性的工资条款直接替代。",
        "二、法定底线是多少：实施细则第九十三条与第九十四条",
        "《中华人民共和国专利法实施细则》（2023年12月11日第三次修订，国务院令第769号公布，自2024年1月20日起施行）第九十二条允许单位与发明人、设计人约定，或者在其依法制定的规章制度中规定奖励、报酬的方式和数额，并鼓励产权激励。第九十三条进一步规定，既未约定也未在规章制度中规定的，单位应当自公告授予专利权之日起3个月内发给奖金，一项发明专利的奖金最低不少于4000元，一项实用新型专利或者外观设计专利的奖金最低不少于1500元；发明人或者设计人的建议被单位采纳而完成发明创造的，应当从优发给奖金。第九十四条则明确，报酬未约定或未规定时，应依照《中华人民共和国促进科技成果转化法》的规定给予合理报酬，该法对国家设立的研究开发机构、高等院校另有不低于50%作价投资股份或出资比例、连续三至五年从营业利润提取不低于5%等具体标准，企业可参照其精神并结合自身制度安排。",
        "三、需要注意什么：三个常见问答",
        "问：劳动合同写了「工资包含一切知识产权费用」就够了吗？答：细则第九十二条要求有明确约定或依法制定的规章制度，笼统表述容易在争议中被认为未就奖酬方式和数额作出有效安排，具体以裁判口径为准。问：奖金和报酬能在专利授权后一次性算清吗？答：奖金以公告授权为节点在3个月内发放，报酬则与专利实施后的推广范围和经济效益相关，属于两个环节。问：股权、期权、分红能不能替代现金奖金？答：第九十二条鼓励产权激励，但应通过约定或依法制定的规章制度明确方式、数额与兑现条件，避免口径含糊。",
        "四、现象、原因与影响：为什么制度总落在申请之后",
        "现象是，不少制造企业把预算花在东莞专利申请与答复审查上，授权证书拿到手后，奖酬制度却没有同步建立，等研发人员流动或专利产生收益时才临时协商。原因在于把奖酬视为人事问题，而非知识产权管理链条的一环，忽视了发明人配合交底、答复审查与实施转化都需要长期激励。影响有两层：一是奖金底线与发放时点缺乏依据，容易引发劳动争议；二是核心研发人员对企业创新激励缺少稳定预期，影响后续技术交底质量。判断是，随着2023年修订细则提高法定奖金标准并明确产权激励方向，东莞专利申请正从「拿到授权」走向「授权后的权利与收益治理」，制度前置会成为科技型企业的常规动作。",
        "五、东莞企业的适用场景与服务建议",
        "适用场景包括研发人员密集的制造与智能装备企业、需要申报高新技术企业和专精特新的科技型中小企业、职务发明数量较多的集团研发中心，以及核心工程师流动频繁的松山湖企业。服务建议是：先梳理现有劳动合同、员工手册与研发管理制度，确认是否已有符合细则第九十二条的奖酬条款；再区分奖金与报酬，明确授权公告后3个月内的发放流程及实施后的核算口径；最后把产权激励方案与专利台账、实施记录对应起来，留存交底与签收凭证。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请的权属梳理与知识产权管理制度提供本地服务，具体以现行法律和主管部门规定为准。",
        "写在最后",
        "职务发明奖酬不是授权之后才补的一张单据，而是研发管理与东莞专利申请同步设计的激励规则。把4000元、1500元与3个月这些法定底线写进制度，再结合实施效益约定合理报酬，松山湖知识产权管理才能既保护企业投入，也稳住创新人才。",
    ],
    "news/n105.html": [
        "一家东莞五金制品企业用了近八年的老商标，忽然收到律师函：同一类商品上的相同标识已被他人注册，对方要求停止使用并更换包装。企业主很困惑，自己一直合法经营，怎么反倒成了「侵权」？这类咨询在东莞商标注册业务里并不少见，答案不在谁先想出这个名字，而在谁先注册、以及能否构成在先使用抗辩。",
        "一、什么是在先使用抗辩：商标法第五十九条第三款",
        "《中华人民共和国商标法》第五十九条第三款规定，商标注册人申请商标注册前，他人已经在同一种商品或者类似商品上先于商标注册人使用与注册商标相同或者近似并有一定影响的商标的，注册商标专用权人无权禁止该使用人在原使用范围内继续使用该商标，但可以要求其附加适当区别标识。国家知识产权局2021年5月25日《关于〈商标法〉第五十九条第三款法律适用问题的批复》进一步阐明，该款目的在于平衡商标注册人与在先使用人的利益。由此可见，先用权不是「我先用就完全不受约束」，而是带原使用范围与区别标识两项限制的继续使用许可。",
        "二、如何判断能不能用：三个要件与两条路径",
        "判断时先核对三个要件：使用时间须早于商标注册人的申请日，使用商品须为同一种或类似商品，标识须相同或者近似且已具有一定影响。关于「使用」的认定，商标法第四十八条规定，将商标用于商品、商品包装、容器、服务场所以及交易文书上，或者用于广告宣传、展览以及其他商业活动中，用于识别商品或者服务来源的，属于商标意义上的使用；国家知识产权局印发的《商标侵权判断标准》第三条采用同一口径。路径上有两条：一是依据第五十九条第三款主张在原范围内继续使用并配合附加区别标识，二是若对方以不正当手段抢先注册已使用并有一定影响的商标，可依据商标法第三十二条在法定期限内提出异议或请求无效宣告，主动争取确权。",
        "三、需要注意什么：三个常见问答",
        "问：只要比对方早用，就能无条件继续用吗？答：不能，还需满足同一种或类似商品、相同或者近似标识以及「有一定影响」，并受原使用范围限制，注册人可要求附加适当区别标识。问：只有发票和送货单算不算使用证据？答：商标法第四十八条强调用于识别商品来源，合同、发票、包装、广告、展览与销售记录等相互印证，比单一单据更有说服力。问：在先使用抗辩能用来开新店、扩新品类吗？答：原则上限于原使用范围，跨区域扩张或扩展到新的商品类别，风险会明显上升，应先核查注册状态。",
        "四、现象、原因与影响：为什么老字号最容易被动",
        "现象是，一些东莞制造企业靠老客户和线下渠道把标识做出了口碑，却长期未办东莞商标注册，等发现被他人抢先注册时，再谈渠道、包装与线上店铺整改都为时已晚。原因在于把商标当成经营副产品，忽视了注册制度以申请先后确定权利归属的基本逻辑，也缺少持续留存的公开使用证据。影响有三层：一是原有商品与渠道被迫附加区别标识，增加包装与说明成本；二是线上平台与经销体系可能因投诉被下架或暂停；三是品牌后续融资、授权与出海布局受制于他人权利。判断是，随着商品流通与线上核验更透明，商标检索与注册会继续前置到产品上市之前，在先使用抗辩更多是被动补救，而不能替代主动确权。",
        "五、东莞企业的适用场景与服务建议",
        "适用场景包括老牌制造企业的自有品牌合规盘点、展会或电商上架前的商标风险排查、收到侵权函后的证据梳理，以及发现疑似抢注后的异议与无效评估。服务建议是：先按商品与服务类别做在先检索，尽早完成东莞商标注册；再建立使用证据台账，按年度归档合同、发票、包装实物与宣传材料；若已出现冲突，先比对申请日与使用证据，再在继续使用、附加区别标识与异议确权之间选择组合方案。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册检索、证据整理与争议应对提供本地服务，具体以国家知识产权局现行规定为准。",
        "写在最后",
        "在先使用抗辩给长期诚实经营的企业留了一条缓冲带，但它的边界是原使用范围与适当区别标识。把东莞商标注册做在品牌投入使用之前，把使用证据留在日常经营之中，松山湖知识产权保护才不会总在收到律师函后才开始。",
    ],
    "news/n102.html": [
        "一家松山湖智能装备企业准备申报高新技术企业认定，财务把全年营收一并计入，自测高新技术产品收入占比却总差几个百分点。复核后发现，几笔代工贸易和材料转售收入被算进了产品收入，真正对应核心专利的自研设备收入反而没有单独标注。这类口径偏差在东莞高新技术企业认定实务里并不少见，问题往往不在技术实力，而在收入与知识产权的对应关系没有理顺。",
        "一、什么是高新技术产品（服务）收入：60%的法定口径",
        "《高新技术企业认定管理办法》（国科发火〔2016〕32号）第十一条第（六）项明确，近一年高新技术产品（服务）收入占企业同期总收入的比例不低于60%。同条第二项要求企业通过自主研发、受让等方式，获得对主要产品（服务）在技术上发挥核心支持作用的知识产权所有权；第九条规定资格自颁发证书之日起有效期为三年；第十条规定自证书颁发之日所在年度起享受税收优惠。三条合起来看，60%不是孤立的财务比例，而是技术成果转化为收入的验证线。",
        "二、如何把收入与知识产权对应起来：四个核对动作",
        "一是核对权属，逐件确认核心知识产权的权利人是否为申报企业，并与主要产品（服务）形成技术对应。二是拆分合同，把自研产品销售、技术服务与纯贸易、材料转售在合同与发票上分开列示，避免笼统归入同一品名。三是整理技术指标，备好关键技术资料、生产批文或检测报告。四是核对专项审计，第十二条要求提交经具有资质的中介机构出具的研发费用和高新技术产品（服务）收入专项审计或鉴证报告，认定企业还需在「高新技术企业认定管理工作网」公示10个工作日。",
        "三、需要注意什么：三个常见问答",
        "问：营业外收入要不要计入同期总收入？答：应按《高新技术企业认定管理工作指引》（国科发火〔2016〕195号）及中介机构口径逐项核对，不宜自行只挑有利项目。问：受让的专利能支撑产品收入吗？答：管理办法第十一条允许通过受让等方式取得所有权，但须对主要产品（服务）在技术上发挥核心支持作用。问：占比刚过60%就稳妥吗？答：比例达标只是条件之一，知识产权权属、研发费用、科技人员占比与创新能力评价需同时满足。",
        "四、现象、原因与影响：为什么占比常在申报季才暴露",
        "现象是，企业平时按开票习惯记账，申报前才临时把产品收入「挑出来」，专项审计口径与账面口径对不上。原因在于把60%当作填表数字，而非日常台账管理。影响有两层：一是材料反复退回，拖慢申报；二是收入重新归类后，连带影响研发费用归集与创新成果转化说明。判断是，随着材料真实性核查趋严，东莞知识产权代理的价值正从申报季突击转向全年度口径前置管理。",
        "五、东莞企业的适用场景与服务建议",
        "适用场景包括首次申报高新技术企业认定的制造企业、三年期满重新认定时的收入复核、产品线扩张后的合同梳理，以及受让专利后的权属整合。服务建议是：先在上一年度结束前按产品建立「知识产权—技术指标—合同发票」对应表，再请有资质的中介机构提前核对专项审计口径，最后在申报窗口开启前完成权属与材料一致性检查。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞高新技术企业认定的知识产权布局与申报材料协同提供本地服务，具体以主管部门现行规定为准。",
        "写在最后",
        "60%考的是技术有没有真正变成收入，而不是表格填得是否漂亮。把产品收入与知识产权的对应关系建在平时，东莞高新技术企业认定才能少走弯路，松山湖知识产权布局也才能与企业的经营账本相互印证。",
    ],
    "news/n103.html": [
        "东莞一家汽车零部件企业收到侵权警告函，对方拿出一件实用新型专利，要求下架产品并索赔。企业先看专利证书，觉得「对方先授权就没办法」，准备直接谈和解；技术团队却翻出更早的公开销售记录，质疑这件专利的新颖性。类似局面在东莞知识产权代理维权应对中并不少见：分歧不在要不要应诉，而在是否先弄清专利是否有效、保护范围到底覆盖到哪里。",
        "一、什么是专利无效宣告：专利法第四十五条的请求权",
        "《中华人民共和国专利法》（2020年修正，2021年6月1日起施行）第四十五条规定，自公告授予专利权之日起，任何单位或者个人认为该专利权的授予不符合本法有关规定的，可以请求国务院专利行政部门宣告该专利权无效。第四十六条明确，对宣告无效或者维持专利权的决定不服的，可自收到通知之日起三个月内向人民法院起诉，法院应通知对方当事人作为第三人参加诉讼。授权不是终点，有效性可以在法定程序中接受检验。",
        "二、如何判断要不要提请求：先比对权利要求，再找证据",
        "《中华人民共和国专利法》第六十四条规定，发明或者实用新型专利权的保护范围以其权利要求的内容为准，说明书及附图可以用于解释权利要求的内容。可执行核对分四步：一是拆解对方独立权利要求的技术特征，判断被控产品是否全部落入；二是核查申请日前的公开文献、销售记录与展品使用证据，寻找影响新颖性或创造性的材料；三是核对权利要求是否清楚、说明书是否充分公开；四是把证据按公开时间与对应关系编号，形成完整证据链，而不是零散截图。",
        "三、需要注意什么：三个常见问答",
        "问：宣告无效后，之前已经履行的许可费要退吗？答：第四十七条规定宣告无效的专利权视为自始即不存在，但对宣告前已执行的判决、处理决定以及已履行的许可和转让合同不具有追溯力；因恶意造成损失应赔偿，不返还费用明显违反公平原则的应全部或部分返还。问：无效决定出来还能救济吗？答：依第四十六条，对决定不服可自收到通知之日起三个月内向人民法院起诉。问：先提无效就能暂停侵权诉讼吗？答：无效程序与侵权审理分属不同程序，是否中止需依个案由审理机关判断，不能把提无效当成自动暂停。",
        "四、现象、原因与影响：为什么企业常在第一封函件上失分",
        "现象是，收到警告函后要么急于和解，要么只凭「技术差不多」就断言对方专利无效，缺少权利要求比对与证据支撑。原因在于把专利证书当作不可动摇的结论，忽视了授权后的无效审查与范围解释。影响有两层：一是仓促让步带来不必要的许可成本，二是证据不足反复补充，错过谈判节奏。判断是，随着制造企业专利纠纷增多，东莞专利申请与维权应对会更依赖前期检索与权利要求解读。",
        "五、东莞企业的适用场景与服务建议",
        "适用场景包括收到警告函后的应诉评估、招投标或入驻平台前的自由实施核查、产品上市前的规避设计，以及无效证据组织。服务建议是：先做权利要求对照表确定风险边界，再按时间线固定公开证据，最后结合商业目标在无效请求、抗辩与许可谈判之间选择路径。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞知识产权代理的专利稳定性分析与无效证据整理提供本地服务，具体程序以国务院专利行政部门现行规定为准。",
        "写在最后",
        "无效宣告不是用来否定所有对手专利的工具，而是把授权质量放回可检验程序的制度安排。先读懂权利要求、再备齐公开证据，东莞专利申请与后续维权才有同一套事实基础，松山湖知识产权保护也才谈不上被动应对。",
    ],
    "news/n100.html": [
        "东莞一家智能装备企业先在海外提交了发明专利申请，半年后再回松山湖布局东莞专利申请，才发现先前那次公开已影响新颖性。团队一度以为来不及，其实只要用足优先权制度，十二个月内回到中国申请，仍可把在先申请日作为判断新颖性的起点。这类时间差在东莞知识产权代理实务里很常见，关键是把优先权当成可规划的期限，而不是事后补救。",
        "一、什么是优先权：专利法第二十九条的两条路径",
        "《中华人民共和国专利法》第二十九条给出两种情形。外国优先权是指申请人就相同主题的发明或者实用新型在外国第一次提出申请之日起十二个月内，或就相同主题的外观设计在外国第一次提出申请之日起六个月内，又在中国提出申请的，可依该国与中国签订的协议、共同参加的国际条约或互惠原则享有优先权。本国优先权则是在中国第一次提出申请后，十二个月内就相同主题再提出发明或实用新型申请，或六个月内就相同主题再提出外观设计申请。东莞专利申请若涉及出海或国内二次布局，这两条路径都要提前算清。",
        "二、期限怎么算：十二个月与六个月的分界",
        "国家知识产权局公开答复强调，优先权期限按在先申请的第一次申请日计算，发明与实用新型是十二个月，外观设计是六个月。同一件申请可以要求一项或多项优先权，外观设计在先申请的主题应是发明或实用新型附图显示的设计，或外观设计申请的主题。期限属于法定期间，错过后一般不能恢复，因此东莞知识产权代理在排期时会把在先申请日、转换申请国别与译文准备都倒排进时间表。",
        "三、需要注意什么：三个常见问答",
        "问：先用公开论文再申请，还能主张优先权吗？答：优先权要建立在先专利申请之上，论文公开不构成可主张优先权的在先申请，还可能破坏新颖性。问：本国优先权能替换原申请吗？答：符合条件的在先申请可被视为撤回，但涉及已经授权或已办理登记的情形要另行核对。问：优先权是否自动生效？答：不是，需在申请时提出书面声明并在期限内提交在先申请文件副本，具体以国家知识产权局现行规定为准。",
        "四、现象、原因与影响：为什么窗口常被错过",
        "现象是，一些企业把海外首发当成宣传节点，等市场反馈好了再考虑国内布局，回头发现优先权窗口正在关闭。原因在于把优先权理解为申请之后的手续，而非产品发布前的排期工具。影响有两层：一是新颖性被自己的公开行为破坏，二是本可并行的多国布局被迫压缩成仓促申请。判断是，随着制造企业出海常态化，东莞专利申请的前置排期会比单纯加快审查更能决定布局质量，优先权正从专业术语变成项目管理的必查项。",
        "五、东莞企业的适用场景与服务建议",
        "适用场景包括海外首发前后的中国同族布局、发明与实用新型之间的转换申请、外观设计在多国的分批提交，以及展会公开节点前的期限核算。服务建议是：先锁定第一次申请的申请日与主题范围，再按十二个月或六个月倒排译文、费用与文件副本准备，最后在提交时同步完成优先权声明与副本核对。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请的优先权核算与同族布局提供本地服务，具体以国家知识产权局现行规定为准。",
        "写在最后",
        "优先权不是多填一栏的法律术语，而是把在先申请日转化为布局主动权的时间工具。把十二个月与六个月的边界算在发布之前，东莞专利申请才能把一次海外首发变成可延续的知识产权资产，松山湖知识产权布局也才有清晰的节奏。",
    ],
    "news/n101.html": [
        "一家东莞制造企业手里握着几件核心商标，资金周转时想把品牌资产用起来，却被告知光有商标注册证还不够，质权要办出质登记才设立。企业主疑惑：商标明明是自己的，为什么还要再去登记一次？分歧不在权利归属，而在质权设立与后续使用限制。这个误区在东莞知识产权代理的融资咨询中并不少见。",
        "一、商标质押的法律依据：民法典第四百四十四条",
        "《中华人民共和国民法典》第四百四十四条规定，以注册商标专用权、专利权、著作权等知识产权中的财产权出质的，质权自办理出质登记时设立。同一条还明确，知识产权中的财产权出质后，出质人不得转让或者许可他人使用，但经出质人与质权人协商同意的除外；转让或许可所得价款，应当向质权人提前清偿债务或者提存。这把商标质押的设立要件与使用边界写得很清楚。",
        "二、设立要件是什么：登记与价款去向两条线",
        "民法典第四百四十条把可以转让的注册商标专用权列入可出质权利范围，第四百四十四条则把设立时点落在出质登记上。也就是说，双方签了质押合同并不等于质权已设立，未办理出质登记，质权不发生设立的效力。登记之后，出质人处分该商标要受限制，所得价款按条文用于提前清偿或提存，避免价值被转移而债务悬空。东莞知识产权代理在做这类业务时，通常先核实商标权属与状态，再核对登记与价款安排。",
        "三、需要注意什么：三个常见问答",
        "问：商标还在申请中能质押吗？答：可出质的是可以转让的注册商标专用权，申请中商标尚未获准注册，一般不能直接作为标的，须以现行登记状态为准。问：质押后还能许可别人使用吗？答：原则上不得转让或许可，但经与质权人协商同意的除外，所得价款应提前清偿或提存。问：办了质押合同就生效吗？答：质权自办理出质登记时设立，合同生效与质权设立是两个环节，不能混同。",
        "四、现象、原因与影响：品牌资产为何难变现",
        "现象是，不少企业把商标当成账面之外的隐形成本，融资时既不知道能质押，也不清楚登记与限制，谈判一度卡在权属确认上。原因在于把商标的使用价值与担保价值割裂看待，忽视了财产权可以依法出质这一通道。影响有两面：一方面品牌资产闲置，另一方面若忽视出质后的使用限制，擅自许可还可能引发违约。判断是，随着知识产权运用受重视，商标质押会从个别案例走向常规工具，东莞知识产权代理的前置核实价值随之上升。",
        "五、东莞企业的适用场景与服务建议",
        "适用场景包括制造企业的流动资金融资、品牌价值较高的消费品企业增信、以商标为核心资产的企业融资结构设计，以及质押期间的品牌授权安排。服务建议是：先核查商标注册状态、权属与是否存在在先质押，再由借贷双方明确登记与价款去向，最后把出质后的使用与许可边界写入协议。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册状态核查与商标质押实务提供本地服务，具体以现行登记规定为准。",
        "写在最后",
        "商标质押让品牌从宣传投入变成可融资的财产权，但前提是登记到位、限制清楚。把民法典第四百四十四条的设立要件与使用边界弄明白，东莞知识产权代理才能把东莞商标注册之后的资产价值真正盘活，松山湖知识产权运用也才落到可执行的层面。",
    ],
    "news/n99.html": [
        "12月17日，常平镇工商联（商会）第九届执委会就职典礼隆重举行，政企代表和社会各界人士齐聚一堂，以“聚力担使命、同心启新程”为主题，共商高质量发展大计。常平个体私营企业协会会长、莞促集团董事长谭喜出席典礼并当选副主席，为常平民营经济发展注入新动能。莞促知产作为莞促集团旗下专注知识产权与科技申报的机构，与有荣焉。",
        "一、政企齐聚，共赴新程",
        "当晚，现场人员共同观看常平镇工商联（商会）宣传片，重温商会发展历程。随后，镇领导为新一届执委会主席（会长）、常务副主席（常务副会长）、副主席（副会长）、监事长等颁发牌匾。常平新一轮大建设、大发展热潮的到来，为广大企业家大展身手、成就事业提供了广阔舞台，也对商会架好政企桥梁、当好纽带助手提出了更高要求。",
        "二、荣誉加冕，谭喜当选副主席",
        "在副主席颁牌环节，谭喜与其他副主席一同接过牌匾。作为常平个体私营企业协会会长，此次又当选常平镇工商联（商会）第九届执委会副主席，这份荣誉既是对其深耕常平、服务本地企业发展的认可，也彰显了其在本地商界链接政企、凝聚力量的影响力。",
        "三、扎根常平，链接政企",
        "作为常平个体私营企业协会会长，谭喜长期致力于搭建政企沟通桥梁、服务本地民营企业，及时传递产业导向与惠企举措，常态化收集并反映企业诉求。与此同时，他还担任莞促连锁、促苗董事长，深耕企业服务与产业投资领域。此次当选，让他在链接政企、服务企业上的角色更加立体。莞促知产所在的莞促集团，正是这一服务企业体系中的重要组成部分。",
        "四、聚力担当，同心启新程",
        "新一届执委会的就职，标志着常平民营经济发展开启新篇章。未来，谭喜将继续以常平个体私营企业协会会长身份为纽带，依托莞促连锁、促苗等平台，秉持服务企业、赋能产业的初心，积极参与商会建设，助力企业转型升级、拓展市场，为常平经济社会高质量发展贡献力量。莞促知产也将继续扎根这片热土，把知识产权专业服务做到企业身边，与集团一道服务好本地企业。",
    ],
    "news/n97.html": [
        "东莞一家食品企业把本地特色农产品做成礼盒，包装上印着产地名称，却被告知该名称已被外地机构注册为证明商标，自己反倒「侵权」。这类争议在东莞商标注册实务里并不少见，根源在于对地理标志证明商标的权利结构不了解。",
        "一、什么是地理标志证明商标：两条法律定义",
        "理清概念要看两条条文。《中华人民共和国商标法》第三条规定，证明商标由对某种商品或服务具有监督能力的组织所控制，供该组织以外的单位或个人使用，用以证明商品或服务的原产地、原料、制造方法、质量等特定品质。第十六条界定，地理标志是标示商品来源于某地区、其特定质量或信誉主要由该地区自然因素或人文因素决定的标志。两条说明：地理标志证明商标既是商标，也是一套产地品质证明体系，东莞商标注册不能只按普通商标思路看待。",
        "二、谁来申请：监督能力是核心门槛",
        "与普通商标不同，地理标志证明商标的申请人不能是单个企业。《集体商标、证明商标注册和管理办法》要求，申请证明商标注册应具有检测监督能力，能对所证明商品的特定品质进行检测监督；以地理标志申请的，还应说明标示地区、特定品质与自然或人文因素的关系。实践中多由行业协会、商会或经授权的事业单位提出，成员企业经审核后方可使用。这一门槛决定了东莞知识产权代理前期要做的不是抢注，而是确认主体是否具备代表性与监督能力。",
        "三、材料怎么准备：管理规则与品质说明两条线",
        "按公开办理要求，申请地理标志证明商标要提交主体资格证明、商标图样及使用管理规则。规则一般载明使用人资格、申请审核程序、质量要求与违规处理办法；以地理标志申请的，还要提交说明其客观存在与特定品质的材料，如产区范围、传统工艺、历史记载或检测报告。材料是否把「产地—品质—监督」这条链讲清楚，往往比图样本身更影响审查结果。",
        "四、需要注意什么：三个常见问答",
        "问：产地在东莞，企业能自己注册吗？答：一般不能，证明商标由具监督能力的组织注册并控制，单个生产者通常是使用人。问：注册后当地企业能随便用吗？答：不能，使用人要符合管理规则并经审核，未经许可使用可能构成侵权。问：企业名称带地名会被挡住吗？答：要区分善意合理使用与商标性使用，建议申请前做在先权利检索，以现行规定和个案认定为准。",
        "五、现象、原因与影响：产地品牌为什么反复起争议",
        "现象是，一些地方特产把产地名称当成公共资源，谁都能印；等品牌做起来，才发现名称已被注册为证明商标，自己反而受限。原因在于把产地名称等同于通用描述，忽视其专有属性与许可机制。影响有三层：企业投入的包装渠道可能推倒重来，区域品牌信誉被搭便车者稀释，抱团的产业因内耗错过窗口期。判断是，随着地理标志保护与运用受重视，产地名称正从「公共词汇」转为需依法管理和授权的品牌资产，东莞商标注册与东莞知识产权代理的前置规划价值随之上升。",
        "六、东莞企业的适用场景与服务建议",
        "适用场景包括特色农产品与食品礼盒的区域品牌打造、行业协会统筹的产地证明体系建设、老字号与传统工艺的品质背书，以及电商渠道产地标识的合规使用。服务建议是：先检索在先商标与地理标志登记，确认名称是否已被注册；再由具监督能力的组织牵头，准备产区范围、品质特征与管理规则；最后把使用许可与检测流程落到书面。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册中的地理标志布局与使用管理提供本地服务，具体以国家知识产权局现行规定为准。",
        "写在最后",
        "地理标志证明商标不是把地名注册下来就万事大吉，而是把产地、品质与监督责任写成可执行规则。东莞商标注册只有把主体资格和使用管理两端做实，松山湖知识产权布局才能把区域特产变成长期品牌资产。",
    ],
    "news/n98.html": [
        "一家东莞制造企业投标，宣传材料写了「中国驰名商标」，被竞争对手举报，材料被要求整改还牵出夸大宣传疑问。企业主觉得商标确实有名，写上去有何不可？问题在于，驰名商标不是荣誉称号，而是法律个案中认定的保护资格。这个误解在东莞商标注册与品牌宣传中相当普遍。",
        "一、驰名商标保护什么：第十三条的两条路径",
        "《中华人民共和国商标法》第十三条规定，为相关公众所熟知的商标，持有人认为权利受侵害时可请求驰名商标保护。该条区分两种情形：就相同或类似商品申请注册的商标是复制、摹仿或翻译他人未在中国注册的驰名商标，容易导致混淆的，不予注册并禁止使用；就不相同或不相类似商品申请注册的商标是复制、摹仿或翻译他人已在中国注册的驰名商标，误导公众并可能致使其利益受损的，不予注册并禁止使用。前者解决混淆，后者解决跨类误导。",
        "二、怎么认定：按需认定与五项考虑因素",
        "商标法第十四条明确，驰名商标应根据当事人请求、作为处理商标案件需要认定的事实进行认定，这确立了按需认定、个案认定、被动保护的思路——主管机关不会主动评称号，只在具体案件中才有认定必要。该条列出五项考虑因素：相关公众的知晓程度、商标使用的持续时间、宣传工作的持续时间程度和地理范围、作为驰名商标受保护的记录，以及其他驰名因素。公开规定还要求，认定结果仅对具体案件有效，不能当成永久通用的资质。",
        "三、边界在哪里：宣传禁区与证据准备",
        "商标法第十四条第五款规定，生产、经营者不得将「驰名商标」字样用于商品、包装或容器上，也不得用于广告宣传、展览等商业活动。把认定结果印上包装、写进标书本身就踩了红线。真正能用的是案件中的保护效力：遇到抢注、摹仿或跨类搭乘时，以在先知名度与误导可能性为基础提出异议、无效或侵权主张。证据准备应围绕持续使用、销售规模、广告投放地域与获奖记录展开，形成时间线清晰的材料链，而非临时拼凑几张奖状。",
        "四、需要注意什么：三个常见问答",
        "问：名气大能主动申请驰名商标称号吗？答：不能，依第十四条它是在处理案件时依请求认定的事实，不是可评定的荣誉。问：认定过一次以后能直接用吗？答：结果随案件而定，后续仍需结合当时情况举证，以往记录只是因素之一。问：宣传能写「知名品牌」吗？答：应避免与认定直接挂钩的表述，涉及「第一」「最」等绝对化用语还要遵守广告法，以现行规定为准。",
        "五、现象、原因与影响：为什么荣誉化理解风险大",
        "现象是，一些企业把驰名商标当成品牌等级标签，印在包装、放进标书甚至作招商话术；一旦被核查，反而带来整改与失信风险。原因在于混淆法律保护资格与商业宣传称号，把个案认定误读为一次评定、长期通用。影响有两面：对内，资源可能投向「拿称号」而非积累真实使用证据；对外，夸大宣传容易被同行抓住，转化为投诉或不正当竞争争议。判断是，随着打击抢注与虚假宣传协同加强，驰名商标正回到「个案救济工具」的定位。",
        "六、东莞企业的适用场景与服务建议",
        "适用场景包括跨类抢注后的异议与无效、仿冒包装的维权取证、投标材料的品牌表述合规审查，以及出海中的知名度证据整理。服务建议是：先按第十三条判断属于同类混淆还是跨类误导，再依第十四条五项因素系统整理使用与宣传证据；对外宣传严格避开「驰名商标」字样，用可核查的销售与获奖事实替代。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册中的知名度证据组织与争议应对提供本地服务，具体以现行规定为准。",
        "写在最后",
        "驰名商标的价值在个案保护，而不在包装上的四个字。把商标法第十三条的保护路径与第十四条的认定边界弄清楚，东莞商标注册的品牌投入才不会用错地方，松山湖知识产权布局也才有扎实的证据底座。",
    ],
    "news/n95.html": [
        "东莞松山湖一家智能装备企业研发出新的传动结构，技术团队同时提交发明和实用新型申请，本以为双保险，却在发明即将授权时被通知二选一：要么放弃已拿到的实用新型，要么放弃这件发明。这类困惑在东莞专利申请实务中很常见，根源在于对同日双申规则不了解。",
        "一、同日双申是什么：一条发明创造的两条路径",
        "同日双申，指同一申请人在同一申请日就同样发明创造既申请实用新型、又申请发明。可行性来自两类专利的审查差异：实用新型只作初步审查、授权快但稳定性相对弱；发明经实质审查、授权慢但权利更稳。《专利法》第九条第一款确立同样发明创造只能授予一项专利权，《专利法实施细则》第四十七条进一步规定，同日既申请实用新型又申请发明的，应当在申请时分别说明已就同样发明创造申请另一专利。对东莞知识产权代理而言，先判断技术方案是否适合双申，是规划的第一步。",
        "二、为什么企业愿意双申：时间换空间",
        "双申的价值在于时间差。实用新型通常数月即可授权，企业能尽快拿到权利凭证用于投标、融资或制止侵权；发明经实质审查周期往往一年以上，但保护期限更长、权利更稳。对产品迭代快的制造企业，先用实用新型占住可用权利，再等发明结果，是务实安排。但两条路径最终不能同时形成两项有效专利权，双申解决的是速度问题，不是把同一技术变成两份永久权利，国家知识产权局公开答复也反复强调这一点。",
        "三、放弃规则怎么走：四十七条与2026年审查指南修改",
        "按《专利法实施细则》第四十七条，申请时应分别说明已就同样发明创造申请另一专利；未说明的，依专利法第九条第一款处理。作出说明的，发明专利申请经审查没有驳回理由时，审查部门会通知申请人在规定期限内声明放弃实用新型专利权；声明放弃的，作出授予发明专利权决定并公告放弃声明；不同意放弃的驳回发明申请；期满未答复的视为撤回。需注意，国家知识产权局修改专利审查指南的决定自2026年1月1日起施行，相关新规适用于所有在审案件，实务中同日双申案件在发明授权阶段通常不能再靠修改权利要求规避放弃程序。",
        "四、需要注意什么：三个常见问答",
        "问：申请时忘了勾选同日申请，能补说明吗？答：依据第四十七条应在申请时分别说明，事后一般不能补充。问：实用新型已授权，发明还能靠改权利要求拿两项专利吗？答：据国家知识产权局公开答复与2026年施行的修改后指南，不能，仍需在规定期限内声明放弃实用新型。问：放弃声明何时提交？答：通常在答复发明审查意见通知书时附交书面声明，实用新型专利权自公告授予发明专利权之日起终止，具体时限以通知书为准。",
        "五、现象、原因与影响：为什么总卡在放弃环节",
        "现象是，不少企业把双申当成多交一份申请，申请时未分别说明，等发明授权通知下发才临时研究要不要放弃，甚至错过答复期限导致被视为撤回。原因在于对程序节点误判：技术团队关注能否授权，却忽视申请时的说明义务与授权前的选择动作。影响很具体——选择不当可能让核心技术只剩保护期较短的实用新型，或让已投入实审费用的发明前功尽弃。判断是，随着2026年审查指南修改落地，双申合规要求更清晰，把说明义务前置到申请当天、把放弃决策纳入授权预案，已成为东莞专利申请中不能省的一步。",
        "六、东莞企业的适用场景与服务建议",
        "适用场景包括产品迭代快、需尽快取得权利凭证的智能装备与电子企业，核心技术既要快速保护又追求长期稳定的制造企业，以及融资、投标、维权对权利状态有明确时间要求的项目。服务建议是：先评估技术方案的新颖性与创造性，判断是否值得双申；确定后务必在两份请求书中分别说明已就同样发明创造申请另一专利并留存凭证；在发明进入授权阶段前预备放弃决策。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请中的双申策略、声明手续与放弃程序提供本地服务，具体以国家知识产权局现行规定为准。",
        "写在最后",
        "同日双申不是多领一张证书的捷径，而是用时间差换取保护节奏的安排。把申请时的说明做实、把授权时的放弃规则弄清，东莞专利申请的服务价值才能真正落到技术保护上，松山湖知识产权布局也才有可靠的程序基础。",
    ],
    "news/n93.html": [
        "东莞松山湖一家工业软件企业接到一笔政府采购订单，招标方要求提供软件的著作权登记证书作为权属证明。企业技术负责人以为“代码是自己写的，证书随时能办”，把整理材料交给了行政人员，结果申请表里“开发完成日期”“发表状态”几栏填得含糊，源代码文档只打印了薄薄几页，第一次提交被要求补正。类似的场景在东莞知识产权代理服务中并不少见：软件著作权登记门槛不高，却常因为对材料口径不熟而反复返工。",
        "一、什么是软件著作权登记：自愿原则与权利产生",
        "软件著作权登记是权利人向登记机构提交申请材料、由登记机构审查并颁发登记证书的一项自愿性登记。《计算机软件保护条例》第七条规定，软件著作权人可以向国务院著作权行政管理部门认定的软件登记机构办理登记，登记证明事项可作为主张权利的初步证明。第十四条进一步明确，软件著作权自软件开发完成之日起产生，自然人的保护期为终生及死亡后50年，法人或其他组织的保护期为50年，截止于软件首次发表后第50年的12月31日，但软件自开发完成之日起50年内未发表的不再保护。这两条合起来说明：登记不是权利产生的前提，权利在完成开发时自动取得；登记解决的是“如何证明”的问题。对需要东莞知识产权代理协助梳理权属的企业来说，先弄清这一前提，才不会把登记与申请专利混为一谈。",
        "二、源代码与文档怎么准备：前后三十页与五十行",
        "登记材料里最容易出错的是鉴别材料，也就是源代码和文档。中国版权保护中心公开的填报说明要求，源代码和文档一般应各提交前后连续30页；第31页至第60页之间的内容如不足，可提交全部。每页源代码不少于50行，不足50行的应全部提交；文档则包括设计说明书、用户手册、操作说明等能反映软件开发与功能的文字材料。实践中常被忽略的有两点：一是源代码中不能出现与申请无关的第三方标识或开源协议声明，否则容易被质疑权属；二是文档内容要与程序功能对应，不能拿通用模板应付。东莞专利申请涉及的是技术方案，软著登记看的是代码与文档的真实对应，二者审查逻辑并不相同。",
        "三、申请表怎么填：开发方式与发表状态",
        "申请表的核心栏目包括软件全称、简称、版本号、开发完成日期、发表日期、开发方式和权利取得方式。开发方式分为独立开发、合作开发、委托开发和职务开发；发表状态则分为已发表和未发表，已发表的要填写发表日期与地点。这些栏目看似琐碎，却是审查人员判断权属链条的关键。版本号要与实际代码一致，常见做法是用V1.0这类简明写法；开发完成日期应能与文档、代码形成时间上的相互印证，不宜随意填写一个更早的日期以“显得年限久”。把这几栏填准，是东莞知识产权代理在提交前必须逐项核对的动作。",
        "四、需要注意什么：三个常见问答",
        "问：不登记是不是就没有著作权？答：不是。按《计算机软件保护条例》，权利自开发完成之日起产生，登记是自愿的，只是为权属争议提供初步证明。问：合作开发的软件由谁登记？答：由著作权人共同申请，通常需提交合作协议约定权属；委托开发的归属按合同约定，没有约定的归受托人。问：登记证书全国通用、长期有效吗？答：登记证书在全国范围内作为权属证明使用，保护期则按条例第十四条计算，与自然人的生存期间或法人50年的期限挂钩，登记本身不额外延长保护期。",
        "五、现象、原因与影响：为什么材料总被打回",
        "现象是，不少企业把软著登记当成“填表加打印”，一次提交不成再补一次，短则多花几周，长则错过投标或融资的时间窗口。原因在于对登记逻辑缺乏认识：技术团队懂代码却不懂填报口径，行政人员会填表却拿不到规范的鉴别材料，两头没有对上。影响不只在时间上——权属证明链条含糊，股东核查、软件产品评估、高新技术产品归集时都可能被要求补充说明。判断是，随着软件在制造与服务中的比重上升，软著登记正从“可有可无的证书”变成企业经营中的基础权属凭证，把它纳入研发流程的收尾环节，比临时补办更稳妥。",
        "六、东莞软件企业的适用场景与服务建议",
        "适用场景包括投标或政府采购要求提供权属证明、软件产品评估与销售备案、高新技术企业认定中的知识产权归集，以及融资尽调、股权变更时的无形资产梳理。服务建议是：在版本冻结时就固定开发完成日期并留存归档代码，按前后30页、每页50行的口径整理鉴别材料，再对照申请表逐栏核对开发方式与发表状态；涉及委托或合作开发的，先把合同里的权属条款理清。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞知识产权代理中的软著登记、材料规范与权属梳理提供本地服务，具体审查口径以中国版权保护中心及主管部门现行要求为准。",
        "写在最后",
        "软件著作权登记不难，难的是把代码、文档与申请表三者对齐。把权利产生与权利证明这两件事分清，把材料口径一次备齐，东莞知识产权代理的服务才能真正帮企业把自主开发的成果变成可用的权属凭证，松山湖知识产权布局也才有扎实的起点。",
    ],
    "news/n96.html": [
        "一家东莞制造企业每年在专利申请与年费上投入不菲，财务负责人以为只能全额缴纳，直到同行提醒才去办费用减缴备案，才发现符合条件的申请费、实质审查费与年费可按比例减缴。这类情形在东莞知识产权代理服务里并不少见：费减政策公开多年，却常因不了解条件、错过备案时点而没有真正用上。",
        "一、费减减什么：四类费用与两个比例",
        "《专利收费减缴办法》（财税〔2016〕78号）明确，可请求减缴的费用包括申请费（不含公布印刷费、申请附加费）、发明专利申请实质审查费、复审费，以及自授权当年起十年内的年费。比例为：申请人或专利权人为个人、单位的减缴85%；两个以上个人、单位共同申请或共有的减缴70%。两档比例不是按费用重要性区分，而是按申请人数量确定，共有关系会直接影响减缴幅度，是东莞专利申请规划权属时易被忽略的细节。",
        "二、谁能申请：收入与应纳税所得额两条线",
        "费减主体与上年度经营情况挂钩。按公开办理指南，个人需上年度月均收入低于5000元、即年收入低于6万元；企业需上年度应纳税所得额低于100万元；事业单位、社会团体、非营利性科研机构也可申请。两个以上个人或单位共同申请的应分别符合条件。个人填报的上年度收入指综合所得收入，含工资薪金、劳务报酬、稿酬、特许权使用费等，主管部门与税务数据存在核验机制；成立不满一年的企业通常提交营业执照即可备案。",
        "三、怎么备案：先备案、后请求、卡时点",
        "费减实行备案制。申请人须先在专利业务办理系统实名注册，再通过专利事务服务模块提交费减备案请求、上传证明材料，审核合格后完成资格备案。个人一般提交单位收入证明、街道或民政部门的经济困难证明、学生在读证明等；企业提交加盖公章的营业执照复印件与上年度企业所得税年度纳税申报表复印件。备案通过后，还需在具体费用缴纳时提出减缴请求，且请求最迟应在缴费期限届满日两个半月之前提出。备案与请求是两个动作，只备案不请求同样享受不到减缴。",
        "四、需要注意什么：三个常见问答",
        "问：备案一次通过以后一直有效吗？答：资格与上年度收入或应纳税所得额挂钩，需按年度重新备案并提交相应证明，具体周期以系统提示为准。问：授权多年的专利还能申请年费减缴吗？答：可减缴的是授权当年起十年内的年费，且只能请求减缴尚未到期的收费。问：材料填低一点能否蒙混过关？答：不建议，公开指南提示主管部门与税务部门建立核验机制，提供虚假材料可能被取消费减资格并被要求补缴。",
        "五、现象、原因与影响：为什么好政策用不上",
        "现象是，不少中小企业和个人发明人承担了本可减缴的申请费、实审费与年费，批量申请或有共有权利人时累积支出相当可观。原因在于信息差：规则分散在办法、公告与办理指南中，备案又要经实名注册、材料准备与期限把控，企业常因流程繁琐而搁置。影响不止多花钱——预算压力会影响申请节奏，甚至让有价值的技术放弃提交。判断是，随着费减与税务数据核验趋于常态化，把备案纳入知识产权管理的固定动作，比临时补办更符合成本效益，也是东莞知识产权代理服务中应主动提示的一环。",
        "六、东莞企业的适用场景与服务建议",
        "适用场景包括科技型中小企业批量布局专利、共有知识产权的产学研合作项目、个人发明人独立申请，以及进入授权后十年内年费缴纳期的存量专利。服务建议是：年初先核对上年度应纳税所得额或个人收入是否符合条件，符合即办年度备案；把费减请求的提出时点纳入缴费台账，留出两个半月的提前量；共有申请按两档比例重算预算，避免按85%估算后实际只能减70%。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞知识产权代理中的费减备案、费用测算与年费管理提供本地服务，具体条件以国家知识产权局现行规定为准。",
        "写在最后",
        "费用减缴的价值不在省下多少单笔费用，而在让专利布局可持续。把备案条件核清、把请求时点管住，东莞专利申请与东莞知识产权代理才能真正把政策红利转化为企业的创新预算。",
    ],
    "news/n94.html": [
        "东莞一家消费电子企业为新款耳机设计了独特的造型与配色，产品还没上市，设计图纸就在展会上被同行拍走。企业想用外观专利保护，法务却把一张带阴影、带背景的产品宣传图当成了申请附图提交，很快收到补正通知。外观专利保护的是产品的外观新设计，附图是否规范直接决定保护范围清不清楚。这类细节，正是东莞专利申请实务中最该前置处理的一环。",
        "一、什么是外观设计：整体与局部都在保护范围内",
        "《中华人民共和国专利法》第二条第四款规定，外观设计是对产品的整体或者局部的形状、图案或者其结合以及色彩与形状、图案的结合所作出的富有美感并适于工业应用的新设计。与发明、实用新型保护技术方案不同，外观设计保护的是产品外观，且必须依附于具体产品。2024年1月20日起施行的新修改专利法实施细则增加了局部外观设计相关内容，允许对产品的局部设计单独申请，这对只在一个部件上有创新、整体造型并无新意的东莞制造企业尤其重要。理解这一点，才能决定申请是覆盖整体还是聚焦局部。",
        "二、附图怎么准备：六面视图与图片规范",
        "专利法第二十七条要求，申请外观设计专利应提交请求书、该外观设计的图片或者照片以及简要说明。按照专利审查指南的公开要求，通常需提交主视图、后视图、左视图、右视图、俯视图、仰视图六面视图，必要时补充立体图；对于对称或无需表达的面，可以在简要说明中声明省略。图片应当清晰、主题明确，不得有阴影、反射或无关背景，各视图比例一致，不能使用带文字标注的宣传图。请求保护色彩的，应提交彩色图片并在简要说明中写明。把视图拍规范，是东莞专利申请中最基础也最容易返工的一步。",
        "三、简要说明怎么写：设计要点与指定图片",
        "简要说明不是可有可无的附件。它通常包括产品名称、用途、设计要点，并要指定一幅最能表明设计要点的图片或照片。设计要点应指向区别于现有设计的具体部位，例如“设计要点在于产品外壳的弧面过渡与按键布局”，而不是笼统写“造型美观”。指定图片决定了审查与后续维权时以哪幅图为核心比对，填写时要选最能体现创新点的一幅。对于成套产品，还应说明成套包含哪几件、其中哪一件最能表明设计要点。东莞知识产权代理协助准备材料时，通常会把简要说明与视图作为整体反复核对，避免文字与图片互相矛盾。",
        "四、需要注意什么：三个常见问答",
        "问：产品只改了局部，能单独申请吗？答：可以。现行专利法已把局部设计纳入保护，申请时应以虚线表示不要求保护的部分、实线表示要求保护的部分，具体以审查指南要求为准。问：六面视图是不是缺一不可？答：某面无设计要点或与对应视图对称时，可在简要说明中说明并省略，但应保证能清楚显示要求保护的外观。问：能用电脑渲染图代替实物照片吗？答：可以是线条图或照片，关键是清楚、准确地显示设计，且各视图一致，不得夸大或加入产品本身没有的效果。",
        "五、现象、原因与影响：为什么外观申请常被补正",
        "现象是，企业往往把营销部门的宣传素材直接交给申请环节，图片讲究观感却不符合专利附图规范，导致补正、分案甚至保护范围缩水。原因在于设计、市场与知识产权三个环节各自为战：设计交付的是效果图，市场拿去做海报，没人按六面视图与简要说明的标准重新整理。影响很直接——附图不规范会拖慢授权，保护要点没写清会缩小保护范围，等到维权时才发现附图覆盖不住被仿冒的部位。判断是，外观设计的竞争正在从“抢先上市”转向“上市前先把保护范围画准”，东莞专利申请的前期附图质量，越来越决定后续维权能否站得住。",
        "六、东莞制造企业的适用场景与服务建议",
        "适用场景包括消费电子、家具、五金、玩具等外观迭代快的产品上市前保护，局部设计需要单独保护，以及发现产品被仿冒后补齐权利基础。服务建议是：在设计定稿时就按六面视图规范留存标准图片，明确整体保护还是局部保护，写好设计要点并指定核心图片，再与设计稿、样品逐项比对。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请中的外观附图规范、简要说明撰写与布局节奏提供本地服务，具体审查要求以国家知识产权局现行规定为准。",
        "写在最后",
        "外观专利的保护力，藏在六面视图与简要说明的细节里。把附图拍规范、把设计要点写清楚，东莞专利申请取得的权利才能覆盖真正被仿冒的部位，松山湖知识产权保护也才有可执行的抓手。",
    ],
    "news/n91.html": [
        "东莞松山湖一家智能终端企业发现，市面上出现的产品几乎照搬了自己花了三年研发的核心结构。企业决定维权，却在估算损失时卡了壳：能说清对方大概卖了多少，却拿不出自己因此少赚了多少的精确账本。面对“这个案子大概能赔多少”的追问，答案并不在情绪里，而在《中华人民共和国专利法》第七十一条设定的赔偿计算顺序中。对准备通过东莞知识产权代理维护权利的制造企业来说，读懂这套顺序，比开庭时的临场陈述更能决定结果。",
        "一、赔偿怎么算：法律给出的四层顺序",
        "专利法第七十一条规定，侵犯专利权的赔偿数额，按照权利人因被侵权所受到的实际损失或者侵权人因侵权所获得的利益确定；这两项难以确定的，参照该专利许可使用费的倍数合理确定。三层都难以确定时，人民法院可以根据专利权的类型、侵权行为的性质和情节等因素，确定给予三万元以上五百万元以下的赔偿。赔偿数额还应当包括权利人为制止侵权行为所支付的合理开支。这四层顺序是东莞知识产权代理在评估案件时的基本框架：先算损失与获利，再谈许可费倍数，最后才落到法定赔偿区间。",
        "二、惩罚性赔偿：故意且情节严重才适用",
        "第七十一条同时写明，对故意侵犯专利权、情节严重的，可以在按上述方法确定数额的一倍以上五倍以下确定赔偿数额。国家知识产权局在专利法第四次修改情况介绍中把这一条列为提高侵权成本的核心内容，强调其针对的是恶意、重复侵权。公开裁判中，侵权人曾因同类侵权被判决或调解后再次实施的，往往被认定为主观上具有故意、客观上情节严重，从而适用惩罚性赔偿。这意味着东莞专利申请取得权利只是起点，把权利维持好、把侵权证据固定好，才可能在维权时主张更高赔偿。",
        "三、举证与时效：两个容易被忽略的关口",
        "赔偿算得准不准，很大程度取决于举证。第七十一条规定，在权利人已经尽力举证、而与侵权行为相关的账簿资料主要由侵权人掌握的情况下，法院可以责令侵权人提供；侵权人不提供或者提供虚假账簿资料的，法院可以参考权利人的主张和提供的证据判定赔偿数额。诉讼时效方面，专利法第七十四条规定，侵犯专利权的诉讼时效为三年，自权利人或者利害关系人知道或者应当知道侵权行为以及侵权人之日起计算。这两条提醒企业：发现线索就要尽早固定销售记录、网页快照与公证购买证据，而不是等到账目齐全才动手。",
        "四、需要注意什么：三个常见问答",
        "问：能不能一上来就要求五百万元顶格赔偿？答：法定赔偿区间适用于前三层都难以确定的情形，法院仍要综合专利类型、侵权性质与情节酌定，并非自动顶格。问：权利人自己没有损失，还能主张赔偿吗？答：可以按侵权人因侵权所获得的利益确定，或在均难以确定时适用法定赔偿，合理开支也单独计入。问：惩罚性赔偿和合理开支能同时算吗？答：惩罚性赔偿是在确定基数上按倍数加重，合理开支是另行计入，二者口径不同，具体以裁判认定为准。",
        "五、现象、原因与影响：为什么维权常常“赢了官司、赔得不多”",
        "现象是，不少制造企业拿着专利证书去维权，最后拿到的赔偿远低于预期，甚至不足以覆盖维权成本。原因在于权利管理与取证脱节：研发部门关心技术能不能申请下来，销售部门没有逐月记录被仿冒产品的市场数据，法务又缺少一套把销售额换算成损失或获利的口径。影响很现实——赔偿偏低会削弱维权意愿，也会让恶意侵权者觉得违规成本可控。判断是，随着惩罚性赔偿与举证妨碍规则落地，专利维权的重心正在从“有没有证书”转向“有没有可计算的证据链”，东莞知识产权代理的价值也应落在证据与算账能力上。",
        "六、东莞专利维权的适用场景与服务建议",
        "适用场景包括发现产品被仿冒后的赔偿预估、收到侵权警告后的应对评估、准备提起侵权诉讼前的证据梳理，以及许可谈判中的费率参照。服务建议是：先按实际损失、侵权获利、许可费倍数三条路径分别建模，保留销售合同、发票、电商页面与公证购买记录；再核对诉讼时效起算点，避免权利睡在三年窗口之外；最后把合理开支逐项留票。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞知识产权代理中的赔偿测算、证据固定与专利布局提供本地服务，具体数额认定以司法机关与主管部门现行规则为准。",
        "写在最后",
        "专利侵权赔偿不是一句“赔多少”的情绪题，而是一套有顺序、有倍数、有区间的法律计算。把证据提前备好、把权利持续维护好，东莞专利申请形成的资产才能在维权时真正兑现，松山湖知识产权保护也才有可执行的落点。",
    ],
    "news/n92.html": [
        "一家东莞五金企业准备给自有品牌注册商标，业务覆盖了第6类金属制品、第8类手动工具、第35类广告销售和线上店铺。负责人原本打算分别递交四份申请，预算和材料都翻了一倍。代理顾问提醒他，现行商标法允许通过一份申请就多个类别注册同一商标。这类场景在东莞商标注册实务中很常见：企业业务横跨多个类别，究竟该一标一类分开报，还是一标多类一次覆盖，直接关系成本、审查效率与后续管理。",
        "一、什么是一标多类：法条与分类体系",
        "现行《中华人民共和国商标法》第二十二条第二款规定，商标注册申请人可以通过一份申请就多个类别的商品申请注册同一商标；该条第一款要求申请人按规定的商品分类表填报使用商标的商品类别和商品名称。我国自1988年起采用尼斯分类的商品部分，并以尼斯分类为基础编制《类似商品和服务区分表》，把商品和服务划分为45个类别，其中商品34类、服务11类。区分表是商标审查时判断类似商品或服务的参考，申请时应按提交时施行的版本，使用其中规范的类别序号与项目名称填报。",
        "二、一标多类怎么填：项目、群组与费用口径",
        "填报时，一份申请书可指定多个类别，各类别按区分表的分类序号分别填写具体的商品或服务项目。需要注意两点：一是不能把类别注释或群组名称当成商品名称填写，应选取区分表列明的规范项目，或在可接受范围内申报未列明项目；二是一标多类的官费会随类别数量叠加，节省的是重复提交的基础服务费和时间，而不是每个类别的官费。对东莞商标注册申请人来说，先把实际经营涉及的核心类别列全，再评估防御性类别，通常比盲目铺满45类更务实。",
        "三、部分驳回与后续管理：一标多类的两面性",
        "一标多类并非只有好处。公开实务资料提到，多类别申请若在部分类别上被驳回，通常需要办理分割，把原申请拆成继续审查与已驳回两部分，程序会比单类别复杂；各类别进入后续程序的时间节点也可能不完全一致。注册后遇到连续三年不使用被撤销的情形，权利人要在每个类别上分别提供使用证据，不能拿一个类别的销售凭证覆盖全部类别。因此提交时的分割声明与日后的分类台账，是东莞知识产权代理协助企业管理多类别注册的常规动作。",
        "四、需要注意什么：三个常见问答",
        "问：一标多类是不是把45个类别全填上最保险？答：否，需按实际使用与合理防御确定范围，全类填报会显著增加官费，且未使用类别日后面临撤三风险。问：一份申请里各类别的审查结果一定同步吗？答：不一定，部分类别被驳回时需办理分割，其余部分继续审查。问：一标多类将来能不能单独转让其中一个类别？答：可以，但需按规定办理分割或转让手续，具体以商标注册与管理部门现行要求为准。",
        "五、现象、原因与影响：为什么企业总在项目选择上返工",
        "现象是，不少企业把商标注册当成填一张表，商品项目照抄同行或随意选几个热门词，等到被部分驳回、被提撤三或要转让时，才发现类别与项目没搭好。原因在于填报环节缺少对业务的拆解：产品归哪一类、服务归哪一类、线上销售要不要单列，没有事先对照区分表梳理。影响体现在三个地方——保护范围出现空档、后续程序成本上升、举证时拿不出对应类别的使用证据。判断是，商标布局正从“抢注一个名字”转向“按业务地图精确落类”，东莞商标注册的前期梳理会越来越决定权利质量。",
        "六、东莞商标注册的适用场景与服务建议",
        "适用场景包括品牌覆盖多个产品线或服务类型、计划开设线上店铺、筹备加盟或连锁经营，以及出海前需要做类别延展的东莞企业。服务建议是：先按产品与服务画一张业务清单，逐项对照区分表落类；再区分核心类别与防御类别，控制官费总额；最后为每个类别建立使用证据归集方式，保存合同、发票、包装与页面截图。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册中的类别规划、项目填报与后续维护提供本地服务，松山湖知识产权布局有类似需求的企业可结合经营节奏提前对接。",
        "写在最后",
        "一标多类解决的是“一次申请覆盖多个类别”的效率问题，真正决定保护力的，仍是类别与项目是否贴合业务。把这张业务地图画清楚，东莞商标注册才能既省钱又管用，松山湖知识产权资产也才有清晰的使用边界。",
    ],
    "news/n89.html": [
        "东莞松山湖一家智能装备企业连续两年申报高新技术企业认定，第一次把六件实用新型专利作为核心知识产权报送，第二次却被告知其中多数不能重复计入。企业负责人不理解：证书还在有效期内，为什么换个年度就不管用了？答案藏在《高新技术企业认定管理工作指引》（国科发火〔2016〕195号）的知识产权分类评价规则里。对准备东莞高新技术企业认定的科技企业来说，弄清Ⅰ类与Ⅱ类的差别，比临时凑数量更能决定申报结果，这也是东莞知识产权代理在辅导前期最该讲清的一课。",
        "一、什么是Ⅰ类与Ⅱ类：分类评价的官方口径",
        "《高新技术企业认定管理办法》（国科发火〔2016〕32号）第十一条要求，企业通过自主研发、受让、受赠、并购等方式，获得对主要产品在技术上发挥核心支持作用的知识产权所有权。《高新技术企业认定管理工作指引》进一步明确，认定中的知识产权采用分类评价：发明专利（含国防专利）、植物新品种、国家级农作物品种、国家新药、国家一级中药保护品种、集成电路布图设计专有权等按Ⅰ类评价；实用新型专利、外观设计专利、软件著作权等（不含商标）按Ⅱ类评价。这一分类是后续所有计分与复用规则的起点，松山湖知识产权布局也要据此安排。",
        "二、Ⅱ类只能使用一次：规则原文与条件",
        "指引写得十分直接：按Ⅱ类评价的知识产权在申请高新技术企业时，仅限使用一次。这意味着一件实用新型或软件著作权，无论有效期还有多少年，一旦在某次认定中被用作支撑材料，再次认定时就不能重复计分。同时指引规定，知识产权有多个权属人时，只能由一个权属人在申请时使用；申请认定时专利的有效性，以企业申请认定前获得授权证书或授权通知书并能提供缴费收据为准。换句话说，证书状态、缴费凭证与权属清晰，都是能否计入的前置条件。",
        "三、知识产权怎么计分：数量之外的三把尺子",
        "在高新技术企业认定评分表中，知识产权占30分，由技术先进程度、对主要产品的核心支持作用、数量与获得方式等维度综合评价。公开解读普遍提到，Ⅰ类中发明专利的分值空间明显高于Ⅱ类；若以Ⅱ类取得较高分，通常需要达到一定件数。更重要的是“关联性与核心支持作用”——知识产权要与主营业务、高新技术产品（服务）收入直接对应，权属要通过受让、受赠、并购取得的提供完整变更备案证明。把自己名下的专利与申报产品逐件对应，是东莞知识产权代理在材料准备阶段的基本动作。",
        "四、需要注意什么：三个常见问答",
        "问：Ⅱ类知识产权“用一次”是从申请年度算起吗？答：指在申请高新技术企业这一事项中仅限使用一次，再次申请（含重新认定）不宜重复作为计分依据，具体以认定机构口径为准。问：软件著作权能按Ⅰ类计分吗？答：不能，指引把软件著作权列入Ⅱ类评价，且不含商标。问：专利还在实质审查、没拿到证书，可以先报吗？答：指引以授权证书或授权通知书并能提供缴费收据为准，仅有受理通知通常不足以证明有效性，应提前规划申请节奏。",
        "五、现象、原因与影响：为什么总在申报季才发现“用过了”",
        "现象是，企业把知识产权当成一次性交付的证书，申报季才临时盘点，结果发现Ⅱ类专利已在上一轮认定中用过、今年无新成果可替补，或权属仍登记在同一个人名下。原因在于知识产权管理与认定节奏脱节：研发部门只管产出，申报部门只管报送，缺少一张按类别、按使用次数滚动更新的台账。影响很具体——轻则知识产权项失分、总分逼近70分合格线，重则因核心支持作用说不清而被否。判断是，Ⅰ类Ⅱ类的分类评价导向很明确：认定正在从“看数量”转向“看质量与可复用性”，企业早一年布局发明专利，就少一年被动。",
        "六、东莞高新技术企业认定的适用场景与服务建议",
        "适用场景包括首次申报高企、三年到期重新认定、计划把Ⅱ类专利替换为发明专利、以及以受让方式取得知识产权准备用于申报。服务建议是：先按Ⅰ类Ⅱ类建立知识产权台账，标注每件的使用年度与法律状态；再核对权属人与变更备案是否一致；最后把每件专利与高新技术产品收入逐项对应，形成可追溯的支撑关系。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞高新技术企业认定中的知识产权分类、布局节奏与材料核对提供本地服务，具体认定口径以主管部门现行规定为准。",
        "写在最后",
        "Ⅱ类知识产权只能用一次，不是限制企业创新，而是提醒企业把知识产权当成需要持续经营的资产。东莞高新技术企业认定考察的是真本事，松山湖知识产权布局越早按Ⅰ类Ⅱ类分层规划，重新认定时就越从容。",
    ],
    "news/n90.html": [
        "东莞一家精密制造企业手握一件发明专利，发现竞争对手的产品几乎照搬了自己的方案，于是准备维权。可当律师问“你认为对方哪几个技术特征落进了你的保护范围”时，企业拿出的却是一份写满产品参数与技术效果的说明，真正划边界的权利要求只有短短几行。这类场景在东莞专利申请实务中反复出现：企业把专利证书当成保护伞，却忽略了法律认定的保护范围究竟以什么为准。",
        "一、保护范围以什么为准：先看法律条文",
        "《中华人民共和国专利法》（2020年修正）第六十四条规定，发明或者实用新型专利权的保护范围以其权利要求的内容为准，说明书及附图可以用于解释权利要求的内容；外观设计专利权的保护范围，则以表示在图片或者照片中的该产品的外观设计为准。国家知识产权局在公开解读中把这一条概括为权利要求的“公示性”：社会公众通过权利要求判断边界，权利人维权的起点也是权利要求，而不是说明书里的技术效果或宣传材料。",
        "二、权利要求怎么写：以说明书为依据，清楚简要",
        "专利法第二十六条第四款要求，权利要求书应当以说明书为依据，清楚、简要地限定要求专利保护的范围。同一条第三款则要求说明书对发明作出清楚、完整的说明，以所属技术领域的技术人员能够实现为准。国家知识产权局的实质审查资料把“以说明书为依据”“充分公开”“新颖性创造性”“修改不得超范围”列为并列的审查维度。实施细则第二十条第二款进一步指出，独立权利要求应当从整体上反映技术方案，记载解决技术问题的必要技术特征——少了必要特征会因不清楚、不支持被质疑，多了非必要特征又会不当缩小保护范围。",
        "三、修改的边界：申请阶段也不是想改就改",
        "专利法第三十三条规定，申请人对发明和实用新型专利申请文件的修改，不得超出原说明书和权利要求书记载的范围。这条“不超范围”原则贯穿审查、答复与复审全过程。国家知识产权局在一件纸容器包装材料的无效宣告案例中，围绕权利要求中技术术语的含义与多参数限定展开判断，相关认定得到两审判决支持，说明权利要求中的术语与数值区间一旦写定，后续解释和修改都要受原始记载约束。对东莞专利申请而言，撰写阶段多花一小时界定术语，往往胜过授权后数月的争议。",
        "四、需要注意什么：三个常见问答",
        "问：说明书里写了很多创新点，没写进权利要求还算保护吗？答：一般不算，保护范围以权利要求内容为准，说明书与附图只用于解释。问：权利要求写得越宽越好吗？答：过宽可能因缺少必要技术特征、得不到说明书支持而被驳回或无效，应在清楚支持的前提下争取合理范围。问：授权后才发现写窄了怎么办？答：授权后不能主动扩大保护范围，只能在全过程里依靠原始文本，因此申请前的检索与撰写尤为关键。",
        "五、现象、原因与影响：保护范围意识为何总在维权时才被提起",
        "现象是，企业把专利数量当成绩单，撰写环节交由没有技术背景的模板套用，权利要求要么照抄产品说明，要么堆砌营销词汇；等到发现侵权，才意识到手中权利覆盖不到对方产品。原因在于研发、法务与代理之间缺少一次“把技术点翻译成法律边界”的共同评审，加件数、赶授权的压力盖过了质量要求。影响是双重的：维权时拿不出可对应的技术特征，被无效时又因撰写缺陷缺少回旋空间。判断是，东莞专利申请的价值重心正从“拿到证书”转向“拿到边界清楚的证书”，权利要求的质量会成为专利资产能否变现的分水岭。",
        "六、东莞专利申请的适用场景与服务建议",
        "适用场景包括研发成果准备申请发明专利、产品方法需要界定保护边界、收到审查意见需要修改权利要求，以及准备维权前核查权利稳定性。服务建议是：申请前先做检索，确认区别技术特征；撰写时由技术人员与代理顾问共同评审独立权利要求的必要特征；答复审查意见时逐条核对修改是否超出原始记载。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请中的权利要求撰写、审查答复与保护范围梳理提供本地服务，有松山湖知识产权布局需求的企业可结合研发节点提前对接。",
        "写在最后",
        "专利保护的是边界，不是热情。把权利要求写清楚、把说明书支撑做扎实，东莞专利申请才能在维权与运营中真正发挥作用，松山湖知识产权资产也才有可执行的法律基础。",
    ],
    "news/n87.html": [
        "东莞一家做智能终端的企业，品牌图形里带着一个看似普通的字样，用了三年才知道这类写法在新规下有被认定为误导公众的风险。类似的事在商标实务里并不少见：企业把注册当成终点，却忽略了使用环节的规则。2026年6月26日，十四届全国人大常委会第二十三次会议表决通过新修订的商标法，自2027年1月1日起施行。对东莞商标注册与品牌管理来说，这次修订不只是条文的增删，而是从注册入口到使用监管的一次整体调整，东莞知识产权代理需要提前把这些变化讲给企业听。",
        "一、新法什么时候生效：先看时间轴",
        "中国人大网公开信息显示，现行商标法于1983年施行，此前经过四次修正，这次是施行四十多年来首次由“修正”升级为“修订”，条文由原来的8章73条扩容至9章87条。新法将于2027年1月1日起施行，这意味着2026年递交的申请与已经取得的注册，都会在过渡期内面临规则衔接。企业不需要恐慌性重新申请，但应当把现有商标的使用方式、标识含义与核定商品逐项对照新规做一次盘点。",
        "二、注册入口怎么变：增设专章与“不以使用为目的”",
        "新修订的商标法增设“商标注册的条件”专章，把原来分散在各章的注册条件集中规定并予以完善。其中明确，不以使用为目的、且明显超出正常生产经营需要申请商标注册的，不予注册。这一条延续了近年治理恶意注册的方向。公开报道显示，2023年以来国家知识产权局已驳回127.3万件易误导消费者的“心机商标”申请；2023年上半年、2024年上半年全国打击商标恶意注册均超过20万件。对东莞商标注册申请人而言，按真实业务需要分批布局、保留使用意图的证据，比一次性囤积大量标识更稳妥。",
        "三、使用环节怎么管：误导公众要用罚款与举报约束",
        "这次修订把监管重心从注册环节延伸到使用环节。对以误导公众的方式使用注册商标的行为，法律规定由负责商标执法的部门责令限期改正；违法经营额五万元以上的，可以处违法经营额五倍以下的罚款；没有违法经营额或者不足五万元的，可以处二十五万元以下的罚款。任何单位或者个人有权向负责商标管理、商标执法的部门投诉、举报。据中国人大网披露，截至2025年底，我国国内有效注册商标量已达4987.7万件。存量越大，使用端的规范越重要，东莞知识产权代理在服务于商标续展、许可与维权时，也应把使用合规纳入日常提醒。",
        "四、代理机构与驰名商标：两处容易被忽略的变化",
        "新法加强对商标代理机构及其从业人员的规范，要求代理机构将本机构及从业人员的相关信息报国务院商标管理部门备案，各级商标管理、执法部门应加强管理。对企业更实用的一处变化是：在境外商标注册审查审理或处理商标案件过程中，需要证明商标在中国境内为相关公众所熟知的，当事人可以请求国务院商标管理部门依照规定对驰名情况作出确认。有出海业务的制造企业，在准备境外异议、无效材料时，可以据此提前整理境内的使用与知名度证据。",
        "五、现象、原因与影响：为什么企业总是在临门一脚出问题",
        "现象是，不少企业把东莞商标注册视为一次交付，申请完就把标识交给设计或销售团队自由使用，图形改样、字样夸张，多年不复核；也有企业把防御性申请做成批量囤积，缺少与经营规模相称的使用安排。原因在于注册与使用被拆成两件事，内部没有统一台账，加上对“标注即合法”的误解。影响会落在三处：申请端可能因不以使用为目的被驳回，使用端可能因误导公众被责令改正甚至罚款，出海端则因缺少知名度证明而在境外程序里被动。判断是，2027年之后，商标工作的重心会从“拿证”转向“合规使用＋证据留存”，越早建立台账的企业越从容。",
        "六、东莞商标注册的适用场景与服务建议",
        "适用场景包括：企业计划批量申请防御商标、修改包装或官网上的标识样式、发现他人以误导方式使用近似标识，以及在境外商标案件中需要证明境内知名度。服务建议是：先核对现有注册与核定商品是否一致，再把标识中的功能性、品质性描述逐项排查，最后把使用证据按年份归档，为新法施行后的复核留出材料。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册中的申请规划、使用合规与证据整理提供本地服务，具体适用以国家主管部门现行规定为准。",
        "写在最后",
        "新修订的商标法把注册的门槛与使用的边界同时收紧。东莞商标注册企业把台账、证据与合规审查做成日常动作，松山湖知识产权布局才不会在2027年新法施行时被动调整。",
    ],
    "news/n88.html": [
        "一位在东莞做了八年销售的客户经理离职，带走的不只是名片夹，还有一份按采购习惯、付款周期和决策人整理过的客户名单。新东家照着这份名单逐一联系，原企业的订单在两个月内明显下滑。企业想主张商业秘密，却拿不出保密制度、访问记录与名单形成过程的证明。这类纠纷在东莞知识产权代理实务中反复出现：企业把客户信息当成当然的资产，却忽略了法律要求的“相应保密措施”。",
        "一、什么是商业秘密：三个要件缺一不可",
        "2025年6月27日，十四届全国人大常委会第十六次会议通过新修订的反不正当竞争法，自2025年10月15日起施行。该法第十条明确，商业秘密是指不为公众所知悉、具有商业价值并经权利人采取相应保密措施的技术信息、经营信息等商业信息。客户名单要获得保护，通常要同时满足三个条件：信息并非公开渠道可直接获得、具有实际的商业价值、企业采取了与其价值相称的保密措施。把姓名与电话简单汇总，很难达到这一标准。",
        "二、哪些行为构成侵犯：四类情形要看清",
        "反不正当竞争法第十条列举了四类侵犯商业秘密的行为：以盗窃、贿赂、欺诈、胁迫、电子侵入或者其他不正当手段获取；披露、使用或者允许他人使用以前述手段获取的商业秘密；违反保密义务或者违反权利人有关保守商业秘密的要求，披露、使用或者允许他人使用；教唆、引诱、帮助他人违反保密义务。经营者以外的其他自然人、法人和非法人组织实施上述行为的，也视为侵犯商业秘密。第三人明知或者应知前员工实施违法行为仍获取、使用的，同样可能被认定侵权。",
        "三、举证责任怎么转移：第三十九条改变了难度",
        "新法第三十九条对民事审判程序中的举证作出专门规定：商业秘密权利人提供初步证据，证明其已经对所主张的商业秘密采取保密措施，且合理表明商业秘密被侵犯，涉嫌侵权人应当证明该信息不属于商业秘密。权利人提供初步证据合理表明被侵犯，并有证据表明涉嫌侵权人有渠道或者机会获取且与主张信息实质相同等情形之一的，涉嫌侵权人应当证明其不存在侵犯行为。这意味着，东莞知识产权代理在协助企业维权时，第一阶段要做的不是争论损害金额，而是把保密措施与接触机会的证据链补齐。",
        "四、需要注意什么：三个常见问答",
        "问：签了保密协议是不是就万事大吉？答：协议只是保密措施的一种，还需要配合权限分级、文件标注、离职交接等可核验的管理动作。问：客户名单在名片和公开网站上都有，还算商业秘密吗？答：能从公开渠道直接获取的部分一般不受保护，但采购习惯、价格区间、决策链等深度整理的信息，若能证明非公知且采取了保密措施，仍有主张空间。问：发现泄密后第一步做什么？答：先固定证据，包括系统访问日志、导出记录、邮件往来、客户联系时间线，再考虑申请行为保全或提起诉讼，具体路径以办案机关要求为准。",
        "五、现象、原因与影响：为什么举证总是卡在第一步",
        "现象是，企业能说清客户被带走的事实，却拿不出制度文本、权限设置和名单形成过程；有的只在劳动合同里写一句笼统的保密条款，没有界定信息范围。原因在于中小企业把客户维系寄托在个人关系上，管理重心在成交而非留痕；也有企业误以为标注“保密”二字就自动产生权利。影响是双重的：主张方可能因无法证明保密措施而在诉讼中处于劣势，员工一方也可能因边界不清在入职新单位时陷入纠纷。判断是，商业秘密保护的重心正在前移到日常管理，松山湖知识产权工作应把制度、权限与交接记录同步建立。",
        "六、东莞知识产权代理的适用场景与服务建议",
        "适用场景包括：销售或研发人员集中离职、核心客户资料被竞争对手使用、企业与外协方共享工艺参数，以及准备把客户信息纳入员工手册与权限体系。服务建议是：先梳理哪些信息真正具备非公知性与商业价值，再制定分级访问与标识规则，最后把保密义务写进劳动合同与离职交接清单并留存签字版本。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞知识产权代理中的商业秘密边界梳理、证据留存与维权路径提供本地服务，具体适用以现行法律和个案事实为准。",
        "写在最后",
        "商业秘密不是写在纸上的一句话，而是一套能被核验的管理痕迹。东莞知识产权代理帮企业把保密措施做实，松山湖知识产权保护才有可援引的证据基础。",
    ],
    "news/n85.html": [
        "东莞松山湖一家智能装备企业手握数件发明专利，账户上却缺少流动资金，老板一度以为这些证书只能挂在墙上。后来企业把其中一件核心专利拿去办理质押登记，从银行拿到了贷款。 把专利变成资产这件事听起来简单，实际要经过一套有明确规则的登记程序。对有融资需求的科技企业来说，东莞知识产权代理的一项价值，就是把专利权质押的条件、材料和期限讲清楚，避免企业把“签了合同”误当成“已经设立”。",
        "一、质权什么时候设立：登记是关键一步",
        "《中华人民共和国民法典》第四百四十四条规定，以注册商标专用权、专利权、著作权等知识产权中的财产权出质的，质权自办理出质登记时设立。这意味着，质押合同签得好，只是双方之间有了约定；真正让债权人取得优先受偿地位的是登记动作。国家知识产权局发布的《专利权质押登记办法》（国家知识产权局公告第四六一号，自2021年11月15日起施行）第三条进一步明确，出质人与质权人应当订立书面合同，并共同向国家知识产权局办理专利权质押登记，专利权质权自登记时设立。几次强调“登记时设立”，正是东莞知识产权代理在融资辅导中最需要提醒客户的边界。",
        "二、谁可以申请、准备哪些材料",
        "按办法第五条，在中国没有经常居所或者营业所的外国人、外国企业或者外国其他组织办理质押登记，应当委托依法设立的专利代理机构办理；中国单位或个人可以委托，也可以自行办理。第七条列明的材料包括：出质人和质权人共同签字或盖章的专利权质押登记申请表、专利权质押合同、双方身份证明或承诺书、委托代理的委托书，以及经过资产评估时应提交的评估报告。第八条要求质押合同写明当事人名称地址、被担保债权的种类和数额、债务人履行债务的期限、每项专利的名称与专利号、质押担保范围等。材料缺一项，审查就可能退回，这也是不少企业第一次办理耗时的原因。",
        "三、时限、费用与不予登记的情形",
        "办事指南显示，国家知识产权局自受理质押登记请求之日起五个工作日内作出审查结论；通过互联网在线提交的，两个工作日内作出审查结论，且办理不收取任何费用。但并非所有专利都能质押。公开的不予登记情形包括：出质人不是专利登记簿记载的专利权人、专利权已终止或被宣告无效、专利申请尚未授权、专利权未按规定缴纳年费、债务人履行债务的期限超过专利权有效期、以共有专利权出质但未取得其他共有人同意等。换句话说，权利是否有效、年费是否缴清、期限是否匹配，都要在申请前先自查。",
        "四、现象、原因与影响：为什么融资常卡在权利状态",
        "现象是，一些制造企业拿着专利证书去谈融资，到了登记环节才发现专利因漏缴年费已经终止，或者债务期限写得比专利剩余保护期还长。原因在于企业把专利证书当成静态资产，没有把法律状态、年费缴纳和期限安排纳入日常台账；也有企业把质押和转让、许可混为一谈，忽略登记这一步的法律意义。影响是实的：登记办不下来，贷款提款节点被迫后移，原本排好的采购与生产计划随之调整。判断是，东莞知识产权代理在专利融资服务中，应把权利状态核查前移——先确认专利有效、年费在缴、期限匹配，再组织合同和申请材料，而不是等银行催办才补材料。",
        "五、东莞知识产权代理的适用场景与服务建议",
        "适用场景包括：科技型企业以发明专利申请流动资金贷款、质押期间需要办理变更或注销登记、以共有专利出质需要协调共有人，以及外籍主体在华办理质押需要委托代理机构。服务建议是：先调取专利登记簿核对权利人与法律状态，再按合同必备条款起草质押合同，最后根据线上或线下渠道准备对应材料并跟踪审查期限。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞知识产权代理中的专利权质押登记、权利状态核查与材料准备提供本地服务，具体受理口径以国家知识产权局现行规定为准。",
        "写在最后",
        "专利权质押的价值不在于证书本身，而在于一项处于有效状态、能被登记确认的财产权。把年费、期限和登记这三件事做扎实，东莞知识产权代理才能把技术成果真正变成企业可用的融资资源。",
    ],
    "news/n86.html": [
        "东莞一家电子企业提交的一件发明专利被审查员指出存在单一性问题：一件申请里写进了两套技术方案。企业既想保留核心方案，又舍不得另一套已经投入研发的成果，最后一个可行办法是提出分案申请。很多团队以为分案是随时可以补做的“拆分动作”，实际上它有严格的递交窗口和内容边界。对东莞专利申请而言，分案用得好可以守住布局，用错了则可能连原本能保留的权利一起失去。",
        "一、什么是分案申请：从单一性说起",
        "《中华人民共和国专利法》第三十一条规定，一件发明或者实用新型专利申请应当限于一项发明或者实用新型；属于一个总的发明构思的两项以上的发明或者实用新型，可以作为一件申请提出。当一件申请包含两项以上发明、实用新型或者外观设计时，申请人可以提出分案申请。《中华人民共和国专利法实施细则》（2023年修订）第四十八条明确，申请人可以在规定期限届满前提出分案申请，但专利申请已经被驳回、撤回或者视为撤回的，不能提出分案申请；分案的申请不得改变原申请的类别。这是东莞专利申请中判断能否分案的第一道门槛。",
        "二、分案能保留什么、不能改什么",
        "细则第四十九条规定，分案申请可以保留原申请日，享有优先权的可以保留优先权日，但是不得超出原申请记载的范围；请求书中应当写明原申请的申请号和申请日。这一条决定了分案的核心价值与核心风险：好处是时间回到原点，不会因为拆分而丢失新颖性时间点；风险是技术方案必须原本就写进去了，不能借分案补进新内容。国家知识产权局审查指南还要求，原申请与分案申请的权利要求书应分别要求保护不同的发明，申请人和发明人原则上与原申请保持一致。",
        "三、递交时机：几个必须记住的时间点",
        "按审查指南第一部分第一章第5.1节的口径，对于拟授权的申请，申请人最迟应在收到授予专利权通知书之日起两个月（即办理登记手续的期限）届满之前提出分案；对于已发出驳回决定的申请，自收到驳回决定之日起三个月内，不论是否提出复审请求都可以分案，在复审及行政诉讼期间也可以提出。原申请视为撤回的，需先办理恢复权利手续。针对分案申请再次提出分案的，递交时间仍按原申请审核。最高人民法院在（2026）最高法知行终392号公开案例中，就因再次分案的递交日不符合原申请审核的时间规定，认定相关分案不合法。这类案例提醒企业，东莞专利申请的分案不是想拆就拆。",
        "四、现象、原因与影响：分案误区为何反复出现",
        "现象是，企业常在产品上市或收到授权通知后才想起还有技术方案没单独保护，匆忙提出分案，结果错过期限；也有企业想在分案里补写原申请没有记载的技术效果，被审查员指出超范围。原因在于研发、知识产权与产品排期各管一段，分案时间没有进入项目日历；加上“保留原申请日”容易被误读成可以无限次、无边界地拆分。影响不仅是这一次分案被拒：布局节奏被打乱，核心技术可能落入公开状态，后续维权也缺少稳定的权利基础。判断是，东莞专利申请应把单一性判断放在撰写阶段，把分案窗口写进审查节点台账，收到授权或驳回通知当日就登记期限。",
        "五、东莞专利申请的适用场景与服务建议",
        "适用场景包括：一件申请含多个独立技术方案需要分别保护、审查意见指出单一性缺陷、原申请被驳回但仍有可保护内容，以及准备分案后办理再次分案的情形。服务建议是：先核对原申请文本是否记载了拟分案方案，再按授权或驳回节点计算递交期限，最后确认申请人、发明人与类别是否一致。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请中的分案规划、期限管理与文本核对提供本地服务，有松山湖知识产权服务需求的企业可结合审查进度提前对接，具体适用以国家知识产权局现行规定为准。",
        "写在最后",
        "分案是一次有窗口、有边界的程序选择。把单一性想在前面、把时间点记在台账上，东莞专利申请才能在保留原申请日的同时，真正把每项技术成果安排到合适的位置。",
    ],
    "news/n83.html": [
        "一家东莞松山湖电子设备企业在准备高新技术企业认定材料时，把研发部门十二名工程师全部计入科技人员，又把全年只在项目上工作四个月的一名兼职顾问也算进去，报送比例一度接近12%。复核时，这两类口径都被要求重新核对：一名行政人员被列入研发管理名单却缺少工作记录，兼职顾问全年累计工作不足183天。东莞高新技术企业认定中，科技人员占比看似只是一个数字，实际牵涉身份、工作时间与统计方法三层规则。",
        "一、10%门槛与183天定义",
        "《高新技术企业认定管理办法》（国科发火〔2016〕32号）第十一条要求，企业从事研发和相关技术创新活动的科技人员占当年职工总数的比例不低于10%。《高新技术企业认定管理工作指引》（国科发火〔2016〕195号）进一步定义：企业科技人员是指直接从事研发和相关技术创新活动，以及专门从事上述活动的管理和提供直接技术服务的，累计实际工作时间在183天以上的人员，包括在职、兼职和临时聘用人员。这里的183天是累计工作时间，不是连续在岗天数，也不是缴纳社保的月数。",
        "二、职工总数怎么算：分母并非月末在册人数",
        "同一指引明确，企业职工总数包括在职、兼职和临时聘用人员；在职人员可通过是否签订劳动合同或缴纳社会保险费鉴别，兼职与临时聘用人员全年须在企业累计工作183天以上。两个口径合在一起，意味着分母不是月末在册人数，分子也不是研发部门花名册。例如一名兼职测试工程师全年累计工作190天且参与研发活动，可以同时计入职工总数和科技人员；一名只工作120天的外协人员，则两边都不计入。企业把符合条件的劳务派遣人员计入时，也应据实核算并提供佐证材料。青岛市科技局在公开答复中同样要求企业按上述口径提供名单、岗位与工作时间证明。",
        "三、全年月平均数怎么算：按比例倒推容易出错",
        "指引给出的统计方法是：月平均数等于月初数加月末数除以二，全年月平均数等于全年各月平均数之和除以十二；年度中间开业或者终止经营活动的，按实际经营期作为纳税年度确定相关指标。举例来说，某企业各月科技人员月平均数之和为102，职工总数月平均数之和为1020，科技人员占比为10%。这一算法提醒企业按月留痕：人员名单、岗位说明、考勤或工时记录、项目任务书与工资发放凭证要能相互印证，不能到申报季再按印象补一张表。",
        "四、现象、原因与影响：占比问题为何常在申报季暴露",
        "现象是，申报材料里的科技人员名单常在提交前才由行政人员临时拼凑，研发、人事与财务三套数据互不对应。原因在于企业把占比当作一次性填报项，没有把人员工时需要按项目归集写进日常管理；中小企业人员身兼多职，也容易把偶尔参与评审的管理人员全部计入。影响不止于比例数字：若人员名单与研发费用中的人工费用、项目成员表、社保缴纳记录相互矛盾，会削弱整套申报材料的可信度。判断是，东莞高新技术企业认定应把人员口径前移到月度台账，每季度核对一次科技人员名单与研发项目参与记录，临近申报时只需复核而非重建。",
        "五、东莞高新技术企业认定的适用场景与服务建议",
        "适用场景包括首次申报高企的科技型企业、兼职或临时聘用人员较多的制造企业、研发与行政岗位界限不清的中小企业，以及资格有效期届满前的重新认定自查。服务建议是：先按劳动合同、社保和工时记录确认职工总数，再按研发项目任务核对哪些人真正满足183天，最后按全年月平均数计算比例并留存备查材料。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞高新技术企业认定中的人员口径核对、知识产权匹配与申报材料梳理提供本地化服务，有松山湖知识产权服务需求的企业可结合实际对接，具体认定条件以主管部门现行规定为准。",
        "写在最后",
        "科技人员占比考验的不是名单写得多漂亮，而是人员、工时与研发项目能否对上。把183天口径和月平均算法写进日常台账，东莞高新技术企业认定才能少一些临时补材料，多一些可核对的事实。",
    ],
    "news/n84.html": [
        "一家东莞制造企业带着新研发的检测夹具参加行业展会，样品在现场演示后就收到询盘。团队准备提交专利申请时才被告知，展台上的技术参数已经构成公开，能否主张新颖性宽限期，要看展会性质、公开内容与声明举证是否符合条件。类似的场景也出现在论文发表和合作方演示中。对东莞专利申请来说，先展示还是先申请不是节奏偏好，而是会影响技术方案能否被授权的程序问题。",
        "一、新颖性与宽限期不是一回事",
        "《中华人民共和国专利法》第二十二条规定，授予专利权的发明和实用新型应当具备新颖性、创造性和实用性；现有技术是指申请日以前在国内外为公众所知的技术。第二十四条另设例外：申请专利的发明创造在申请日以前六个月内，在国家出现紧急状态或者非常情况时为公共利益目的首次公开、在中国政府主办或者承认的国际展览会上首次展出、在规定的学术会议或者技术会议上首次发表，或者他人未经申请人同意泄露其内容的，不丧失新颖性。宽限期不是把新颖性标准整体放宽，而是给特定公开情形一个有限补救。",
        "二、四类情形要逐项对照，不能凭名称判断",
        "第一类公共利益公开有严格前提，不能把普通促销发布归入其中。第二类展会公开要看展会是否属于中国政府主办或承认的国际展览会，并非任何商业展都自动适用。第三类学术或技术会议强调规定的会议范围，论文预印本与内部培训资料的边界需要单独判断。第四类他人泄露，国家知识产权局公开答复说明，包括他人违反明示或默示保密约定公开，以及通过威胁、欺诈等手段获知后公开。四类情形共同的前提是首次公开发生在申请日以前六个月内，且公开内容与申请专利的技术方案直接对应。",
        "三、声明与证明：宽限期不会自动生效",
        "国家知识产权局公开答复指出，符合条件的，提交专利申请时应在请求书中勾选不丧失新颖性宽限期声明，并提交证明文件。对他人泄露情形，若申请人在申请日前已获知，应在提出申请时声明，并自申请日起两个月内提交证明材料；若在申请日以后得知，应在得知情况后两个月内提出声明并附具证明材料。北京知识产权法院公开的一起发明专利权无效行政纠纷中，A公司因未能在知晓相关公开后两个月内提出声明并附证明，被认定不享有宽限期，涉案公开可作为评价新颖性与创造性的现有技术。这个案例说明，期限管理本身就是宽限期能否成立的一部分。",
        "四、现象、原因与影响：宽限期为什么常被误读",
        "现象是，制造企业常把样品先送到展会测试市场反应，销售团队又在社交平台发布参数，等订单稳定后才考虑申请专利。原因在于企业把专利当作成果确认手续，而不是产品上市前的风险闸门；宽限期又容易被误读成半年内随便公开都没事。影响是，若展会不属于列明范围、发布内容超出首次公开边界，或没有按期声明和举证，技术方案可能成为自己的现有技术，后续申请被驳回，维权时也会遇到权利稳定性质疑。判断是，东莞专利申请应把先检索、再申请、后展示作为默认顺序；确需先展示的，要提前核对展会与会议性质，并在申请文件中同步完成声明与证据归集。",
        "五、东莞专利申请的适用场景与服务建议",
        "适用场景包括参加展会的智能装备企业、计划发表论文或技术报告的研发团队、与外协厂或高校合作中可能泄露方案的制造企业，以及产品发布节奏已经排定的出口型企业。服务建议是：在展示前完成技术交底与新颖性检索，确认哪些内容可以公开；展示当天留存展位资料、议程、照片与时间记录；发现未经同意泄露时立即固定证据并启动期限计算。广东莞促知识产权代理事务所（普通合伙）围绕东莞专利申请中的申请前布局、宽限期声明与材料准备提供本地服务，松山湖知识产权服务需求集中的企业可结合展示计划提前对接，具体适用以国家知识产权局现行规定为准。",
        "写在最后",
        "六个月不是缓冲带，而是有条件的例外。把公开动作纳入东莞专利申请的时间表，展会与论文才不会在无意中改写技术方案的命运。",
    ],
    "news/n81.html": [
        "一家东莞制造企业年初提交了品牌商标申请，初审公告后企业以为三个月异议期还长，直到第二个月末才发现有人在类似商品上提出异议。由于使用证据与在先设计稿分散在多个部门，临时整理材料十分被动。这件事说明，东莞商标注册的关键不只在于提交申请，还在于公告阶段是否有人持续监测、能否迅速组织回应。异议规则的变化，正在把这项准备工作进一步提前。",
        "一、三个月与两个月：现行规则与下一步安排",
        "现行《中华人民共和国商标法》（2019年修正）第三十三条规定，对初步审定公告的商标，自公告之日起三个月内，在先权利人、利害关系人或者符合条款列举情形的任何人，可以向商标局提出异议；公告期满无异议的，予以核准注册。2026年6月26日修订通过的新商标法将于2027年1月1日起施行，其第三十六条把异议期调整为两个月。对目前处于申请与审查阶段的品牌而言，两个时间口径都要纳入计划：现行申请按三个月准备，跨越施行节点的申请则按更短的窗口预留响应能力。",
        "二、异议不是反对注册，而是一场有期限的陈述",
        "商标局对初步审定公告的商标提出异议的，应当听取异议人和被异议人陈述事实和理由，经调查核实后作出是否准予注册的决定。现行商标法第三十五条规定，商标局一般自公告期满之日起十二个月内作出决定，特殊情况可延长六个月。公开资料还显示，新法在压缩异议期的同时完善了异议事由，并将通过信息网络实施的使用行为纳入商标使用定义。这意味着品牌的线上使用记录、电商平台页面与广告投放材料，不再只是经营资料，也可能成为说明在先使用与识别影响的证据。",
        "三、现象、原因与影响：为什么公告期常被误读为等待期",
        "现象是，不少企业收到初审公告通知后只等待注册证，既没有安排定期检索，也没有指定异议材料的责任人。原因在于初审公告看起来只是流程中的一环，异议又被理解为竞争对手的事，缺少具体触发器。影响却可能很直接：一旦被异议，企业需要围绕在先权利、近似判断或使用事实组织说明，材料若散落在设计、销售和电商团队手中，内部协调会消耗大量时间。判断是，东莞商标注册应把公告监测列为固定节点，在收到公告信息当天记录期限、指定联系人，并在一周内完成一次证据盘点。",
        "四、异议前后的四步可执行动作",
        "第一步是核对主体与商品服务项目，确认异议人主张的权利基础与自身商标的实际使用范围。第二步是固定证据，把最早设计稿、采购合同、发票、店铺页面、广告记录和物流单据按时间排序，保证来源可追溯。第三步是围绕争议焦点陈述，而不是用销量宣传替代事实说明；涉及在先权利的，重点核对权利取得时间与知名度材料。第四步是准备后续路径，现行法下不予注册决定可自收到通知之日起十五日内申请复审；新法对程序和期限另有安排，具体以施行时有效法律及主管部门通知为准。",
        "五、东莞商标注册的适用场景与服务建议",
        "适用场景包括新品牌首次申请、企业更名后的品牌衔接、电商渠道先行使用后再补注册，以及计划2027年前后集中布局商标的企业。服务建议是：按公告日期建立台账，把监测频率设为至少每月一次；把核心商标的图样、类别与使用证据归入同一文件夹；在重要品牌发布前完成近似检索与使用证据自查。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞商标注册中的公告监测、异议答辩与证据整理提供本地化服务，具体期限与适用范围以主管部门现行规定为准。",
        "写在最后",
        "异议期缩短反映的是确权效率提升，对企业提出的是更快响应的要求。把公告监测、证据归集和期限管理前移到日常，东莞商标注册才能从一次申请变成可持续管理的品牌资产。",
    ],
    "news/n82.html": [
        "东莞松山湖一家智能装备企业完成了一项核心技术研发，产品上市计划已经排定，发明专利申请却仍在实质审查阶段。团队希望加快审查进度，便把“优先审查”理解为付一笔费用就能提速。实际上，优先审查是一套有明确适用条件、材料要求和答复节奏的程序。东莞专利申请能否进入这条通道，取决于案件类型与证明文件，而不是企业主观上是否着急。",
        "一、哪些案件可以申请优先审查",
        "《专利优先审查管理办法》（国家知识产权局令第76号，自2017年8月1日起施行）第二条列明适用范围：实质审查阶段的发明专利申请，实用新型和外观设计专利申请，三种专利申请的复审案件，以及三种专利的无效宣告案件。第三条进一步列出可以请求优先审查的情形，包括涉及节能环保、新一代信息技术、生物、高端装备制造、新能源、新材料、新能源汽车、智能制造等国家重点发展产业，以及涉及互联网、大数据、云计算等领域且技术或产品更新速度快的情形；已经做好实施准备、开始实施或有证据证明他人正在实施，以及同主题首次在中国申请后又向其他国家或地区提出申请的，也在列举范围内。",
        "二、材料与同意：三个硬性关口",
        "第一，申请方式必须是电子申请。办法第七条明确，请求优先审查的专利申请或者专利复审案件应当采用电子申请方式。第二，需要全体申请人或全体复审请求人同意；无效宣告案件则需经请求人或全体专利权人同意。第三，材料要对应案件类型：申请人提出发明、实用新型、外观设计专利申请优先审查请求的，应提交优先审查请求书、现有技术或现有设计信息材料及相关证明文件；除办法第三条第五项情形外，优先审查请求书应由国务院相关部门或者省级知识产权局签署推荐意见。请求被受理后，国家知识产权局会及时通知审核意见。",
        "三、同意之后：速度来自更短的答复间隔",
        "办法第十条规定，同意优先审查后，发明专利申请在四十五日内发出第一次审查意见通知书，并在一年内结案；实用新型和外观设计专利申请在两个月内结案；专利复审案件在七个月内结案；发明和实用新型专利无效宣告案件在五个月内结案，外观设计专利无效宣告案件在四个月内结案。与此配套的是更紧的答复期限：答复发明审查意见通知书的期限为发文日起两个月，答复实用新型和外观设计审查意见通知书的期限为十五日。速度并不是审查员单方面加快，而是申请人与审查流程同步提速。",
        "四、现象、原因与影响：为什么“快通道”也会变慢",
        "现象是，一些企业提交优先审查请求后仍未明显提速，甚至被转入普通程序。原因在于材料准备与答复节奏没有跟上：办法第十二条列明，申请人逾期答复、提交虚假材料、在获得同意后对申请文件作特定修改，或被发现属于非正常专利申请，国家知识产权局可以停止优先审查并按普通程序处理。影响不仅是时间成本，还包括技术公开与产品上市排期被打乱。判断是，东莞专利申请是否申请优先审查，应先做一次匹配度评估：看技术领域是否落在列举范围，看证据能否支撑实施或产业属性，看团队能否在两个半月内完成答复。",
        "五、东莞专利申请的适用场景与服务建议",
        "适用场景包括产品上市日期明确且技术方案已成熟的发明申请；更新速度快的互联网、大数据相关实用新型与外观申请；复审程序中需要尽快确定权利状态；以及面临侵权纠纷、需要尽快明确无效宣告结果的案件。服务建议是：在提交前先核对电子申请状态与全体申请人意见，再按请求类型准备现有技术和证明文件，最后把答复期限写入项目日历并预留代理人复核时间。广东莞促知识产权代理事务所（普通合伙）围绕东莞专利申请中的路径选择、材料准备与审查意见答复提供本地服务，有松山湖知识产权服务需求的企业可结合实际对接，具体受理口径以国家知识产权局现行规定为准。",
        "写在最后",
        "优先审查解决的是符合条件案件的效率问题，不替代技术交底与权利要求质量。把适用条件、证明材料和答复节奏三件事提前安排好，东莞专利申请才可能在需要的时间窗口里真正发挥作用。",
    ],
    "news/n79.html": [
        "东莞松山湖一家电子企业提交的一项发明专利申请收到驳回决定，研发团队认为是核心技术，坚持要求继续争取；行政人员却把通知当作普通邮件归档，等再次想起时，三个月期限已经过去大半。企业负责人后来才明白，东莞专利申请被驳回并不等于技术没有价值，真正决定能否继续争取的，是是否卡准了法定期限。类似的情形在中小企业里并不少见，判断与动作都必须建立在公开规则之上。",
        "一、驳回决定与视为撤回不是一回事",
        "《中华人民共和国专利法》第三十七条规定，审查员在审查中发现申请不符合规定的，应通知申请人在指定期限内陈述意见或者修改；第三十八条明确，申请人无正当理由逾期不答复的，申请即被视为撤回。经审查仍认为不符合授权条件的，国务院专利行政部门作出驳回决定。两者法律后果不同：视为撤回针对的是程序性失期，通常需要按规定办理恢复；驳回决定是实体审查结论，申请人可以依法请求复审。把两种通知混为一谈，往往会选错救济路径。",
        "二、三个月期限怎么起算",
        "《中华人民共和国专利法》第四十一条给出了明确窗口：专利申请人对国务院专利行政部门驳回申请的决定不服的，可以自收到通知之日起三个月内请求复审。国家知识产权局公开办事指南要求提交复审请求书，说明复审理由，必要时附具相关证明文件，并按规定缴纳复审请求费。复审由国务院专利行政部门审理并作出决定；申请人对复审决定仍不服的，可以自收到通知之日起三个月内向人民法院提起诉讼。可见，从驳回通知到复审、再到司法救济，每一段都有独立期限，不能只在最后一步才想起维权。",
        "三、答复的重点是改什么、怎么改",
        "复审不是把申请理由重写一遍。《中华人民共和国专利法》第三十三条限定，申请人可以对其专利申请文件进行修改，但不得超出原说明书和权利要求书记载的范围。这意味着，申请时没有写进去的技术效果、参数范围，事后不能借答复补进来了。可执行的做法是：先把驳回决定引用的条款逐条列出，再核对审查意见指出的区别技术特征，围绕“区别特征—实际解决的技术问题—产生的技术效果”组织意见陈述；涉及新颖性争议的，则对照对比文件逐项说明差异。只强调市场前景或研发投入，通常无法回应审查结论。",
        "四、现象、原因与影响：驳回后为什么常常错过窗口",
        "现象是，驳回通知到达后，企业内部常在“继续投入还是放弃”之间反复讨论，等到形成一致意见，期限已所剩无几。原因在于通知由单一岗位接收，期限没有进入统一台账；也与把一次驳回误读为最终判决有关。影响不止于个案：核心技术失去保护，产品上市与融资尽调都可能被追问权利状态，原定高企申报或质押融资安排也要重排。判断是，东莞专利申请应把驳回管理前移，收到通知当日登记送达日期、复审期限与责任人，并在两周内完成初步复核。对松山湖知识产权服务需求集中的企业，可借助本地代理机构做期限托管。",
        "五、东莞专利申请的适用场景与服务建议",
        "适用场景主要包括：收到驳回决定但技术仍有保护价值；审查意见多次答复仍未克服缺陷；计划通过分案或继续申请保留保护范围；以及融资、高企申报前需要核实专利法律状态。服务建议是：先确认送达与期限，再调取原始申请文本核对修改边界，最后按驳回理由组织证据与陈述，避免临近截止日仓促提交。广东莞促知识产权代理事务所（普通合伙）扎根松山湖，围绕东莞专利申请中的审查意见答复、驳回复审与权利状态核查提供本地化服务，具体期限与费用以国家知识产权局现行规定为准。",
        "写在最后",
        "驳回不是终点，期限才是关键。把通知当作必须当日登记的事项，把答复建立在原始申请文本和公开规则之上，东莞专利申请才有可能在关键时刻把技术成果真正留住。",
    ],
    "news/n80.html": [
        "一家东莞智能装备企业准备申报高新技术企业认定，财务人员按当年研发投入占销售收入约3%报送材料，自认为已达到条件，初审却被提示比例不足。问题出在企业最近一年销售收入不足5000万元，适用的是5%而不是3%的档位。研发费用占比看似一个数字，背后却连着销售收入口径、费用归集范围与境内研发比例，任一环节偏差都会影响东莞高新技术企业认定的结果。",
        "一、三档比例与两个硬指标",
        "《高新技术企业认定管理办法》（国科发火〔2016〕32号）第十一条明确，企业申请认定时须满足的条件之一为：最近一年销售收入小于5000万元（含）的企业，研究开发费用总额占同期销售收入总额的比例不低于5%；最近一年销售收入在5000万元至2亿元（含）的企业，比例不低于4%；最近一年销售收入在2亿元以上的企业，比例不低于3%。同一条款还要求，在中国境内发生的研究开发费用总额占全部研究开发费用总额的比例不低于60%；企业从事研发和相关技术创新活动的科技人员占当年职工总数的比例不低于10%。这几项都是可核对的数量门槛。",
        "二、研发费用怎么归集",
        "《高新技术企业认定管理工作指引》（国科发火〔2016〕195号）对研发费用的归集范围作出细化，通常包括人员人工费用、直接投入费用、折旧费用与长期待摊费用、无形资产摊销费用、设计费用、装备调试费用与试验费用、委托外部研究开发费用以及其他相关费用。指引同时明确，其他相关费用一般不得超过研究开发总费用的一定比例，委托外部研发费用按实际发生额的一定比例计入。企业需要按项目建立辅助账，把人员工时、材料领用、设备使用与合同发票对应起来，不能用“研发投入”一个笼统科目代替明细。",
        "三、销售收入与境内比例容易被忽略",
        "比例的分母是同期销售收入总额，通常与经审计的财务报表、企业所得税年度纳税申报数据相互印证，不能只取主营业务收入而漏掉其他业务收入，也不能用合同额代替实际确认的收入。分子方面，境内研发费用占比不低于60%，意味着委托境外机构开展研发的费用要单独核算，不能与境内支出混在一起冲抵。三项数据共同决定比例是否达标：选错档位、缩小分母、扩大分子，都会在专家评审或后续核查中显现。",
        "四、现象、原因与影响：比例问题为何反复出现",
        "现象是，企业往往在申报季临近时才发现研发费用比例不足，临时补材料、调科目。原因在于研发项目管理与财务核算分属不同部门，立项书、工时记录与费用凭证没有按项目贯通；也有企业沿用往年口径，忽略销售收入跨档带来的比例变化。影响不仅是当年申报受挫，还可能波及高新技术企业资格有效期内年度发展情况报表的一致性。判断是，比例核算应当前移到日常：每季度按项目更新研发辅助账，年中预演销售收入分档，年度终了前完成一次科技人员占比与境内费用占比的交叉复核。",
        "五、东莞高新技术企业认定的适用场景与服务建议",
        "适用场景包括：首次申请高新技术企业认定前的条件自查；销售收入增长后重新判断适用档位；研发费用由多个部门承担、需要统一归集口径；以及资格期满重新认定前的差距分析。服务建议是：先按审计报告确认销售收入档位，再按项目梳理研发费用明细与凭证，最后核对科技人员名单、社保记录与境内研发比例，形成可追溯的材料链。广东莞促知识产权代理事务所（普通合伙）围绕东莞高新技术企业认定的知识产权布局与政策申报提供协同服务，方便有松山湖知识产权服务需求的企业就近对接，具体口径以主管部门现行文件为准。",
        "写在最后",
        "比例不是一个可以事后修饰的数字，而是研发管理与财务核算长期一致的结果。把档位、归集和境内比例三件事做扎实，东莞高新技术企业认定才有稳定通过的基础。",
    ],
    "news/n77.html": [
        "东莞松山湖一家智能装备企业，主营产品对应的发明专利已经授权三年，团队把证书装裱挂起，年费却由行政人员凭记忆缴纳。一次人员交接后漏缴，等发现时专利已被终止，正在推进的融资尽调因此卡住。企业负责人这才意识到，东莞专利申请拿到授权通知书只是确权的一半，另一半是把权利在漫长保护期内持续维持住。",
        "一、专利权的维持为什么靠年费",
        "《中华人民共和国专利法》第四十三条规定，专利权人应当自被授予专利权的当年开始缴纳年费；第四十四条进一步明确，没有按照规定缴纳年费的，专利权在期限届满前终止。《中华人民共和国专利法实施细则》第一百一十五条要求，授予专利权当年以后的年费应当在上一年度期满前缴纳。也就是说，年费不是可有可无的行政收费，而是专利权保持有效的法定条件。按国家知识产权局公开的办理规则，一旦年费与滞纳金未能在期限内缴足，权利失效并非即时公告，而是按固定程序逐步推进，这中间恰恰留有补救窗口。",
        "二、六个月滞纳期与五档滞纳金怎么算",
        "按国家知识产权局公开的缴费规则，专利权人未按时缴纳授权当年以后的年费或缴纳数额不足的，可以在年费期满之日起六个月内补缴；补缴时间超过规定期限但不足一个月的，不缴纳滞纳金。超过一个月的，滞纳金按未缴年费的一定比例分五档计收：超期一至两个月为5%、两至三个月为10%、三至四个月为15%、四至五个月为20%、五至六个月为25%。容易被误解的是，年费与滞纳金应当在所处滞纳金时段内一并缴足；若只补了滞纳金、没补年费，再次补缴时要按再次缴费日对应的更高档标准重新计算。滞纳期满仍未缴足的，自期满之日起两个月后发出专利权终止通知书，通知书发出四个月后予以公告，专利权终止日追溯到上一年度的期限届满日。",
        "三、专利权终止后还能不能挽回",
        "答案是有条件的可以。《中华人民共和国专利法实施细则》第六条规定，当事人因不可抗拒的事由延误期限导致权利丧失的，自障碍消除之日起两个月内、且自期限届满之日起两年内，可以请求恢复权利；因其他正当理由延误的，可以自收到国务院专利行政部门通知之日起两个月内请求恢复。恢复需要提交恢复权利请求书、说明理由，必要时附具证明文件，并办理权利丧失前应办手续。按公开的收费标准，恢复权利请求费为每件1000元；因年费或滞纳金逾期造成终止的，在恢复程序中除补缴年费外，还需补缴全额年费25%的滞纳金。两条期限中，不可抗力情形最长不超过两年，其他正当理由只有两个月，错过了就无法再办理恢复。",
        "四、现象、原因与影响：漏缴年费为何代价高昂",
        "现象是，不少制造企业把授权当成终点，年费靠人工记忆或单一岗位维系。原因有两层：一是专利分散在不同申请年份，缴费日各不相同，缺少统一台账；二是人员流动时交接不完整，提醒机制随人走。影响不止于权利终止本身：专利权终止后技术方案进入公有领域，任何人都可自由实施，正在进行的许可谈判、质押融资、侵权维权都会因权利状态不稳而受阻。由此判断，东莞专利申请后的年费管理应当从“凭记忆”转为“按台账”——把每件事的申请号、缴费日、金额录入清单，设置提前一个月的提醒，并在人员变动时强制交接。对松山湖知识产权服务需求集中的企业而言，把年费监控纳入日常知产托管，是成本较低的风险控制。",
        "五、东莞专利申请的适用场景与服务建议",
        "适用场景主要包括：企业手中专利数量较多、缴费节点分散；融资、并购或招投标需要提供有效的权利证明；发现年费漏缴、收到专利权终止通知书后需要判断是否还能恢复；以及准备对外许可或维权前的权利状态核查。服务建议是：先按申请号梳理全部专利的当前法律状态与下一缴费日，再对已经终止的个案评估恢复期限是否尚在、证据是否齐备，避免盲目缴费。广东莞促知识产权代理事务所扎根松山湖，围绕东莞专利申请后的年费监控、终止恢复与权利状态核查提供本地化服务，方便有松山湖知识产权服务需求的企业就近对接。具体期限与费用以国家知识产权局现行规定为准。",
        "写在最后",
        "授权决定权利的有无，年费决定权利能维持多久。把缴费节点写进台账、把恢复期限记在心上，东莞专利申请才能从一纸证书，转化为经营中长期可用的无形资产。",
    ],
    "news/n78.html": [
        "一家东莞制造企业准备申报高新技术企业认定，技术团队手里有一项发明专利，证书却登记在创始人个人名下。企业认为反正是自己公司的技术，应该能用；材料提交后被要求补充说明权属，申报节奏被打乱。类似的困惑在申报季反复出现：专利登记在个人名下究竟能不能用于高企申报？答案要从认定办法对知识产权权属的要求说起。",
        "一、政策要求：权属人必须是申请企业",
        "《高新技术企业认定管理办法》（国科发火〔2016〕32号）第十一条第（二）项明确，企业通过自主研发、受让、受赠、并购等方式，获得对其主要产品（服务）在技术上发挥核心支持作用的知识产权的所有权。这里的关键是“所有权”和“申请企业”两个限定。《高新技术企业认定管理工作指引》（国科发火〔2016〕195号）进一步说明，知识产权权属人应为申请企业；申请企业的法定代表人、股东或内部员工的知识产权，不能视为申请企业拥有的知识产权。也就是说，登记在个人名下的专利，即便由公司出资研发、长期由公司使用，也不能直接作为企业的知识产权用于申报。",
        "二、独占许可退出，转让成为主要路径",
        "2016年修订的认定办法取消了“独占许可”这一获得方式，企业不能再靠一份许可合同把他人的专利算作自己的知识产权。要用到个人名下的专利，通常的路径是先办理权利转让，把专利权人变更到申请企业名下，并取得相应的著录事项变更证明。转让需要提交申请、经过审查与公告，耗时以月计，因此临时补办往往赶不上申报窗口。需要提醒的是，知识产权有多个权属人的，在申请高企及资格存续期内，只能由一个权属人在高企申请时使用，共有各方应当提前协商确定由谁申报，避免同一件专利被重复计入。",
        "三、Ⅰ类与Ⅱ类：使用次数也有讲究",
        "高企认定对知识产权采用分类评价。发明专利（含国防专利）、植物新品种、国家新药、集成电路布图设计专有权等按Ⅰ类评价，实用新型专利、外观设计专利、软件著作权等（不含商标）按Ⅱ类评价。按公开的政策口径，Ⅰ类知识产权在有效期内可以重复使用，Ⅱ类知识产权按知识产权评分仅限使用一次，但仍可与研发项目、科技成果转化等材料关联。对企业来说，这意味着把核心发明尽早布局到公司名下，比堆砌若干件Ⅱ类专利更有利于长期申报安排。",
        "四、现象、原因与影响：权属问题为何集中在申报季暴露",
        "现象是，权属瑕疵往往在正式提交材料时才被发现，企业和代理机构被迫停下来补手续。原因在于创业早期图省事，专利以创始人名义申请，待企业要建立规范的知识产权体系时，历史遗留的登记主体已经固化。影响是双重的：轻则推迟申报、错失当年度窗口；重则因材料不实被认定机构复核，资格被取消后还要追缴已享受的税收优惠。按认定办法，高新技术企业资格有效期为3年，取得资格后还须按规定填报年度发展情况报表，权属与研发、收入数据的对应关系需要长期保持一致。由此判断，东莞高新技术企业认定中的知识产权权属，应当在申报前一到两年就开始梳理，而不是等到申报季补救。",
        "五、东莞高新技术企业认定的适用场景与服务建议",
        "适用场景主要包括：创始人或股东名下专利拟转让至企业；多项知识产权权属分散、需要确定唯一申报主体；企业首次申报高企，需要判断现有知识产权是否构成核心支持；以及资格复核或重新认定前的权属自查。服务建议是：先列出拟用于申报的知识产权清单，逐件核对权利人、类别、有效期与主要产品（服务）的对应关系，再决定哪些需要转让、哪些可以重复使用。广东莞促知识产权代理事务所提供东莞高新技术企业认定相关的知识产权权属梳理、转让办理与申报辅导服务，方便有松山湖知识产权服务需求的企业就近沟通。具体认定条件以科技、财政、税务主管部门现行规定为准。",
        "写在最后",
        "知识产权能不能用于申报，先看的不是技术多先进，而是权属是否清晰、是否属于申请企业。把权属理顺、把分类用对，东莞高新技术企业认定才能少走弯路，把政策红利真正落到企业账上。",
    ],
    "news/n75.html": [
        "一家松山湖制造企业发现市面出现与自己实用新型专利结构相同的产品，准备投诉时却被要求先提供专利权评价报告。企业负责人有些意外：专利证书已经拿到，为什么还要再证明一次？这要先从实用新型的授权方式说起。依据《中华人民共和国专利法》第四十条，实用新型和外观设计专利申请经初步审查没有发现驳回理由的，即授予专利权。初步审查主要核对文件格式与明显缺陷，不对新颖性、创造性作全面实质审查，因此授权时的权利稳定性与发明专利存在差别。",
        "一、专利权评价报告是什么，由谁作出",
        "专利权评价报告，是国务院专利行政部门对相关实用新型或者外观设计进行检索、分析和评价后作出的文件。它不是新的权利证书，也不改变专利权的效力，而是对专利是否符合授权条件给出初步判断，供法院、管理专利工作的部门以及当事人参考。《中华人民共和国专利法》第六十六条明确，专利侵权纠纷涉及实用新型或者外观设计专利的，人民法院或者管理专利工作的部门可以要求专利权人或者利害关系人出具评价报告，作为审理、处理纠纷的证据；专利权人、利害关系人或者被控侵权人也可以主动出具。",
        "二、哪些场景会用到评价报告",
        "评价报告的用途不止维权。企业在对外许可、质押融资或应对平台投诉时，对方往往先问一句权利是否稳定，一份评价报告比口头说明更有说服力。按公开办理规则，请求人提交报告请求后，主管部门完成检索分析并作出报告；对明显不符合授权条件的情形，报告会给出相应结论。报告结论不是终局决定，当事人有异议仍可通过无效宣告等程序解决稳定性争议。",
        "三、现象、原因与影响：为什么先核稳定性更划算",
        "现象是，部分企业拿到证书就以为高枕无忧，等到发现侵权或准备谈许可时才补做评价报告，白白错过窗口。原因在于把授权与可稳定主张混为一谈：证书解决权利有无，评价报告解决权利强弱。影响是，缺少报告时，法院或管理部门可能暂缓处理，平台投诉也可能因凭证不足难以推进；结论不理想的企业还能及时调整策略，避免投入过多成本。由此判断，评价报告应被视为东莞专利申请后的常规体检，而不是维权前的临时补救。",
        "四、需要注意什么：三个常见问题",
        "问：发明专利需要评价报告吗？答：一般不需要。专利法第四十条规定发明经实质审查后授权，评价报告制度针对实用新型和外观设计。问：报告结论不理想，专利是不是作废了？答：不是。评价报告不是无效决定，专利权在依法被宣告无效前仍然有效，但企业应据此调整维权与许可策略。问：什么时候申请最合适？答：准备投诉、起诉、许可谈判或融资质押之前提出申请，留出办理时间，比临近程序节点再补更稳妥。",
        "五、适用场景与服务建议",
        "适用场景包括发现疑似侵权后的行政投诉与诉讼准备、对外许可前的权利核验、质押融资与招投标中的权利证明，以及平台知识产权投诉的材料准备。服务建议是：先核对专利类型与剩余保护期，再判断是否需要评价报告；同时整理研发记录、设计图纸与申请文件，保证技术方案与权利要求相互对应。莞促知产扎根松山湖，围绕东莞专利申请后的评价报告准备、稳定性排查与维权路径提供本地化服务，方便有松山湖知识产权服务需求的企业就近对接。具体办理以国家知识产权局现行规定为准。",
        "写在最后",
        "证书解决的是权利起点，评价报告解决的是权利可用程度。把稳定性核查前移，东莞专利申请才能从一纸证书，变成经营中真正可用的凭证。",
    ],
    "news/n76.html": [
        "一家东莞制造企业搬迁到新园区后，把新地址印在包装和官网上，却没有向商标主管部门提出变更申请。两年后收到他人提出的撤销申请，才发现相关通知寄到了旧地址，险些错过答辩。这种情形并不少见：商标权拿到之后，真正容易出问题的是后续维护。东莞商标注册的价值，不在于证书到手那一刻，而在于多年后仍然稳定可用。",
        "一、地址变了为什么要办变更",
        "《中华人民共和国商标法》第四十一条规定，注册商标需要变更注册人的名义、地址或者其他注册事项的，应当提出变更申请。这条规定看似程序性，实际关系到权利通知能否送达。商标续展、异议、无效宣告、撤销三年不使用等程序中的通知书，通常按注册人登记地址寄送；登记地址失效，当事人可能迟迟收不到文件，等发现时答辩期限已经过去。企业搬迁、更名或主体调整后，把变更申请与工商登记同步安排，是成本最低的做法。",
        "二、三道期限要分清",
        "第一道是续展期限。商标法第四十条规定，注册商标有效期满需要继续使用的，注册人应当在期满前十二个月内办理续展手续；期间未能办理的，可以给予六个月宽展期，每次续展注册的有效期为十年。第二道是变更办理时间，法律未给出与续展相同的固定窗口，实务上宜在搬迁或更名完成后尽早提出，避免与续展、答辩等关键节点重叠。第三道是连续三年不使用的撤销风险，商标法第四十九条规定，注册商标没有正当理由连续三年不使用的，任何单位或者个人可以申请撤销。",
        "三、现象、原因与影响：为什么维护容易被忽视",
        "现象是，企业愿意为申请阶段投入预算，却把领证之后的维护当成行政琐事。原因在于把商标注册理解为一次性交付：证书进抽屉，地址留在旧厂房，续展时间无人记录。影响是，轻则收到通知时手忙脚乱，重则因未答辩导致权利被撤销，多年积累的品牌识别需要重新申请。判断是，商标维护应当像设备年检一样排进年度日历：地址变更随工商变更走，续展提前十二个月启动，使用证据按季度归集。对松山湖知识产权服务需求集中的制造企业来说，把这几件事写进台账，比临时找人补救更稳。",
        "四、需要注意什么：三个常见问题",
        "问：只变更地址，商标权还有效吗？答：变更登记不影响商标权效力，但未办理变更会带来文书送达风险，应按规定提出申请。问：续展忘了怎么办？答：六个月宽展期内仍可办理，具体材料与费用以主管部门现行规定为准；超过宽展期未续展的，商标将被注销。问：使用证据留哪些？答：带商标标识的合同、发票、产品照片、电商页面与广告投放记录都能形成证据链，关键是时间、标识与商品服务对应。",
        "五、适用场景与服务建议",
        "适用场景包括企业搬迁或更名后的变更申请、有效期届满前的续展准备、收到撤三通知后的证据梳理，以及品牌许可与转让前的权利状态核对。服务建议是：建立一份商标台账，逐件记录注册号、核定类别、有效期、注册地址与实际使用情况，每年核对一次。莞促知产提供东莞商标注册后的变更、续展与使用证据整理服务，可协助企业按主管部门要求准备材料，方便有松山湖知识产权服务需求的企业就近沟通。具体结论以商标主管部门现行规定为准。",
        "写在最后",
        "商标权的维持靠的是持续动作：地址及时变更，续展按时办理，使用留下痕迹。把这三件事做扎实，东莞商标注册才能从一次申请，变成长期有效的品牌凭证。",
    ],
    "news/n74.html": [
        "一家国内知名厨电品牌，在国内把商标织成细密保护网：核心商标覆盖数十个类别。但产品走向海外后，注册集中在少数市场和类别，与已进入的数十个国家和地区并不匹配。这说明：商标权有国界，商誉却无国界。对出海企业来说，把确权做在前面，是比渠道更基础的功课。",
        "一、国内驰名，为什么带不到海外",
        "商标权有严格的地域性。在中国注册的商标，排他效力只覆盖境内，不会自动在他国生效。多数国家实行申请在先原则，抢先提交品牌名称的主体，可能取得形式上的合法权利，反过来限制正宗品牌使用。驰名商标的跨地域保护也有门槛：需争议国法律认可、个案举证知名度与恶意，成本高、周期长。国内曾有品牌在欧洲被抢注，花六年、数十万欧元才赎回。",
        "二、几个容易忽略的风险关口",
        "其一是类别与译名缺口。商标按类别分别保护，只注册核心类别，门店、零售、加盟等关联类别仍可能被占据；只申请英文文字，忽略当地语言译名与图形商标，也会留下空档。其二是平台与海关联动：平台处理投诉先看权利凭证，争议未决时链接、账户可能先被限制。其三是马德里体系的中心打击：它覆盖一百三十多个国家和地区，但国际注册五年内依附国内基础商标，基础商标失效会影响各指定国。",
        "三、程序期限往往比法律理由更关键",
        "东南亚没有统一的商标授权与异议制度，公告期、异议期、答辩期由各国分别规定。有品牌被抢注后陷入多年诉讼，即便胜诉，市场与秩序受损也已持续数年；也有企业在公告阶段及时异议，直接阻断抢注。差别在介入早晚——发现越早，程序越多，成本越低。",
        "四、趋势判断：把确权前置到市场决策",
        "领先企业把检索与申请前置到市场调研阶段：在公开宣布出海、参加展会、开设店铺或投放本地广告之前，完成初步检索与核心申请。可以建一张“国家—标识—类别”三维矩阵：国家区分立即进入、三年计划与持续监测；标识覆盖中英文、图形及当地语言译名；类别区分主营、关联与防御。同时利用巴黎公约六个月优先权锁定申请日。",
        "写在最后",
        "商誉可以随产品出海，权利却不会自动跟上。把检索做在公开之前，把注册做在销售之前，把监测做成常态，才能把品牌优势带向全球。这门课早补远比晚补便宜。莞促知产扎根东莞松山湖，可协助企业梳理海外商标布局与排查。",
    ],
    "news/n72.html": [
        "企业花了成本研发、申请专利，拿证后却长期搁置，是不少制造企业常见的状态。一边是专利证书压在抽屉里，一边是同行想用却不知道找谁谈许可。专利开放许可制度正是为打通这种“闲置”与“需求”之间的通道而设。自2021年6月1日起施行的修改后的《中华人民共和国专利法》，新增第五十条至第五十二条，确立了开放许可的基本框架。对有东莞专利申请与成果转化需求的企业来说，理解这套规则，意味着多一条把技术变成收益、又不必逐一谈判的路径。",
        "一、什么是专利开放许可，它和普通许可有什么不同",
        "专利开放许可，指专利权人自愿以书面方式向国务院专利行政部门声明愿意许可任何单位或者个人实施其专利，并明确许可使用费的支付方式与标准，由国务院专利行政部门予以公告。普通许可是“一对一”协商，权利人自己挑对象、谈价格、签合同；开放许可则把条件公示在先，任何人只要认可公告条件，就能获得许可。两者差别不在法律效力，而在交易的组织方式：前者靠逐个谈判，后者靠公开挂牌。对数量众多的中小制造企业而言，开放许可显著降低寻找交易对象的时间成本。",
        "二、制度怎么落地：声明、公告与实施三步走",
        "按照专利法第五十条至第五十二条，流程可以拆成三步。第一步，专利权人提交书面声明，明确许可费支付方式与标准；如果声明针对的是实用新型或外观设计专利，还应当提供专利权评价报告。第二步，国务院专利行政部门对声明予以公告，社会公众可查询到开放许可的专利清单与许可条件。第三步，有意愿实施的单位或个人以书面方式通知专利权人，并依照公告的许可费支付方式、标准支付许可费后，即获得专利实施许可。这条路径把“找谁、多少钱”两个最费时的环节前置到公告阶段，交易结构变得清晰。",
        "三、需要注意什么：年费减免与不得独占两条边界",
        "开放许可有两项容易被忽略的规则。一是激励：开放许可实施期间，对专利权人缴纳专利年费相应给予减免，实质降低了长期维持专利的成本。二是限制：实行开放许可的专利权人可以与被许可人就许可费协商后给予普通许可，但不得就该专利给予独占或者排他许可。换言之，开放许可的本质是“广开门”，而非“独家授权”。此外，专利权人撤回声明须以书面方式提出并由主管部门公告，但撤回不影响在先已经给予的开放许可的效力——这一点对已经投入生产的被许可方尤为重要。",
        "四、从现象到判断：闲置专利为什么需要一条公开通道",
        "现象是，我国专利申请量与授权量长期居世界前列，但相当一部分专利授权后并未进入实际运用，高校院所的发明专利产业化率尤其偏低。原因在于转化链条不对称：权利人不知道谁需要，使用者不知道找谁谈，逐一对接的时间与沟通成本往往超过技术本身的价值。影响是，专利证书停留在“确权”层面，既没有产生许可收益，也没有形成产业价值。由此判断，开放许可这类公开挂牌式机制会成为成果转化的常规工具，尤其适合技术方案标准化、实施主体分散的场景。对东莞制造业集群里的中小企业，降低交易成本比追求单次高价许可更实际。",
        "五、适用场景与服务建议",
        "适用场景包括高校院所专利向中小企业转化、集团内部专利的跨公司实施、标准相关专利的普遍许可，以及企业闲置专利的盘活。需要说明的是，声明开放许可前应评估专利的稳定性与剩余保护期，实用新型和外观设计还要先备好专利权评价报告；同时把许可费标准写得可执行，避免公告后无人问津或纠纷丛生。莞促知产扎根松山湖，围绕东莞专利申请、专利评价报告准备与成果转化提供本地化服务，可协助企业梳理适合开放许可的专利清单并核对声明要件，方便有松山湖知识产权服务需求的企业就近对接。具体安排仍以主管部门现行规定和个案情况为准。",
        "写在最后",
        "开放许可不是把专利廉价处理，而是给闲置技术一条公开、可预期的转化通道。把声明条件写实、把评价报告备齐，东莞专利申请的价值才能从证书延伸到现金流。",
    ],
    "news/n73.html": [
        "一些企业在集中申请商标后收到驳回通知，理由既不是与在先商标近似，也不是缺乏显著性，而是“不以使用为目的的恶意商标注册申请”。这类驳回往往让申请人意外：商标还没用，怎么就与“恶意”沾边？事实上，自2019年4月23日修改的《中华人民共和国商标法》在第四条第一款写入“不以使用为目的的恶意商标注册申请，应当予以驳回”后，囤积式申请的空间被明显压缩。对有东莞商标注册需求的企业来说，弄清这条红线的边界，比事后补救更重要。",
        "一、什么是“不以使用为目的的恶意商标注册申请”",
        "按照《商标审查审理指南》的释义，它指申请人并非基于生产经营活动的需要而提交大量商标注册申请，缺乏真实使用意图，不正当占用商标资源、扰乱商标注册秩序的行为。国家知识产权局在解读中把商标恶意注册分为两类：一类是“傍名牌”“蹭热点”式的恶意抢注，核心是攀附他人商誉；另一类是“批量申请”“圈占资源”式的不以使用为目的的申请，核心是扰乱注册秩序。二者有关联但判断标准不同，本文讨论的是后者。",
        "二、规则怎么演进：从法条到审查指南",
        "这条红线的形成有三个可核对的时间点。2019年4月23日，商标法第四次修改在第四条第一款增加“不以使用为目的的恶意商标注册申请，应当予以驳回”。同年10月，国家市场监督管理总局发布《规范商标申请注册行为若干规定》（令第17号），细化了判断因素。2022年1月1日起施行的《商标审查审理指南》在下编第二章设专章，列举了十种属于“不以使用为目的的恶意商标注册”的情形，包括申请数量明显超出正常经营需求、大量复制摹仿他人在先商标、大量申请与他人字号域名相同或近似标志、大量申请后又大量转让等。规则从原则性条款走向可操作的审查标准。",
        "三、怎样算适量：两种例外与合理边界",
        "并非多申请几件商标就会被认定恶意。《商标审查审理指南》明确了两种不适用第四条的例外：一是申请人基于防御目的，申请与其注册商标标识相同或近似的商标，防止他人攀附或污损核心品牌商誉；二是申请人为具有现实预期的未来业务，预先适量申请商标。但指南同时强调，例外是有限度的——超出合理必要的大量申请，即便不以转让牟利为目的，仍可能被认定恶意。判断的关键在于申请数量是否与经营规模、使用能力相匹配，是否有真实使用意图。",
        "四、现象、原因与影响：为什么企业容易踩线",
        "现象是，部分企业把商标当成占位资源，一次性提交几十甚至上百件申请，涵盖与业务无关的类目和词汇。原因在于对注册取得原则的误读，认为先注册再说总不吃亏。影响是，申请被驳回、驳回复审徒增成本，情节严重还可能影响企业信用，真正想用的核心品牌反而被淹没在大量无关申请里。由此判断，东莞商标注册正从抢数量转向重质量，申请前做使用规划、按业务节奏分批申请，会比广撒网更稳。这也与近年审查标准持续收紧的方向一致。",
        "五、需要注意什么：三类常见问题",
        "问：防御性注册还能做吗？答：可以做，但要与核心品牌关联、数量适度，并保留正当防御的说明材料。问：商标没实际使用会不会被驳回？答：提交申请一般不要求提供使用证据或说明使用意图，规则针对的是大量申请、缺乏真实使用意图、扰乱秩序的行为，正常经营需要的申请不受影响。问：收到相关驳回怎么办？答：先核对驳回引用的是绝对理由还是相对理由，再评估是否存在真实使用意图与业务规划证据，必要时在法定期限内申请驳回复审。",
        "六、适用场景与服务建议",
        "适用场景包括企业品牌矩阵的总体规划、新业务线的商标预布局、防御性注册的边界判断，以及收到“不以使用为目的”驳回后的复核。实务建议是：申请前列一份“业务—类目—标识”对应清单，说明每件商标的使用场景；对防御性申请保留与核心品牌的关联说明；避免一次性提交与经营规模明显不符的大量申请。莞促知产提供东莞商标注册前的布局梳理与申请规划服务，可协助企业按真实使用需求设计清单、核对同类近似情况，方便有松山湖知识产权服务需求的企业就近对接。具体结论以商标主管部门现行审查标准为准。",
        "写在最后",
        "商标的价值在使用，不在数量。把申请计划建立在真实业务上，东莞商标注册才能从囤一堆证书变成护一个品牌。",
    ],

    "news/n70.html": [
        "研发人员带着技术资料离职，几个月后以个人名义提交专利申请，接着把专利权转到新公司——这类情形在制造企业里并不少见。对东莞专利申请实务而言，问题往往不在于技术是谁做出来的，而在于谁是法律意义上的申请人。权属一旦判断错误，后续许可、融资、维权都会失去基础。莞促知产结合法条与最高人民法院指导案例，把职务发明的边界和留痕方法讲清楚。",
        "一、什么是职务发明，判断依据是什么",
        "《中华人民共和国专利法》第六条规定，执行本单位的任务或者主要是利用本单位的物质技术条件所完成的发明创造为职务发明创造，申请专利的权利属于该单位；申请被批准后，该单位为专利权人。对于主要利用本单位物质技术条件的情形，单位与发明人订有协议约定权属的，从其约定。《中华人民共和国专利法实施细则》第十三条进一步把执行本单位任务细化为三种情形：在本职工作中作出的发明创造；履行本单位交付的本职工作之外的任务所作出的发明创造；退休、调离原单位后或者劳动、人事关系终止后1年内作出的，与其在原单位承担的本职工作或者原单位分配的任务有关的发明创造。判断标准是相关性，而非仅看申请时用的是谁的名字。",
        "二、指导案例158号释放了什么信号",
        "最高人民法院指导案例158号（深圳市卫邦科技有限公司诉李坚毅、深圳市远程智能设备有限公司专利权权属纠纷案）给出了具体尺度。该案中，李坚毅与卫邦公司于2013年4月17日解除劳动关系，同年7月12日申请一项涉及静脉用药自动配制设备的发明专利，后把专利权转移至其控股公司。法院查明，涉案技术方案与其在原单位参与研发讨论的工作内容相关。深圳市中级人民法院一审确认卫邦公司为专利权人，广东省高级人民法院二审维持，最高人民法院再审裁定驳回申请。裁判理由重审了上述法条，并强调离职后1年的规定是在原单位利益与人才合理流动之间作出的权衡。换言之，间隔时间短、主题与原任务相关，权属归原单位的可能性很高。",
        "三、现象、原因与影响：争议为什么总在离职后爆发",
        "现象是，权属纠纷常发生在核心研发人员流动之后，且多伴随新公司成立与融资节点。原因在于不少企业把研发管理等同于项目管理，立项书、任务分工、实验记录与版本迭代留痕不完整；员工离职交接时也没有对在研技术做书面确认。影响是，企业主张职务发明时缺少证据链，个人主张非职务发明时同样说不清技术来源，诉讼往往要靠间接材料推断。由此判断，随着制造企业技术密度提升，东莞专利申请中的权属审查会更依赖过程记录，而不是口头陈述或职位名称。",
        "四、需要注意什么：企业与个人各留三份记录",
        "企业侧建议留存三类材料：一是立项与任务文件，包括研发项目书、分工记录、会议纪要；二是过程证据，包括实验原始数据、设计版本、测试报告；三是离职交接材料，包括交接清单、保密协议与在研技术确认书。个人侧同样要留下三类记录：本职工作之外的任务来源、独立研发的时间线与设备资料来源、与原单位技术无关的证明。需要注意，主要利用本单位物质技术条件的发明，虽可通过约定安排权属，但约定必须书面且明确，事后补签往往难以覆盖已经完成的研发过程。",
        "五、适用场景与服务建议：把权属写进研发管理",
        "适用场景包括企业核心研发人员离职后的成果归属判断、技术骨干带项目加入新公司、校企合作中的成果分配、投融资尽调中的专利权属核查。莞促知产扎根东莞松山湖，围绕东莞专利申请前的权属梳理、发明人署名与申请人确认、研发留痕制度建设提供一对一服务，方便有松山湖知识产权服务需求的企业就近对接。需要强调的是，个案结论仍取决于具体技术内容与证据，本文仅作一般规则说明。",
        "写在最后",
        "职务发明不是对研发人员的限制，而是对研发投入的一种保护。把任务、过程与交接记录做实，东莞专利申请才能在确权阶段少走弯路，在后续运营与维权中站得住脚。",
    ],
    "news/n71.html": [
        "在审查意见答复中，创造性几乎是最难绕开的一关。一项技术方案可能具备新颖性，却因为与现有技术的差别被认定为显而易见而遭驳回。据公开审查实践，申请人若只强调产品卖得好、市场反馈好，往往难以说服审查员。莞促知产结合《中华人民共和国专利法》的创造性标准与三步法判断逻辑，讲清东莞专利申请答复审查意见时真正有用的三个着眼点。",
        "一、什么是创造性：先看三性门槛",
        "《中华人民共和国专利法》第二十二条规定，授予专利权的发明和实用新型，应当具备新颖性、创造性和实用性。其中，创造性是指与现有技术相比，发明具有突出的实质性特点和显著的进步，实用新型具有实质性特点和进步。现有技术指申请日以前在国内外为公众所知的技术。这里的关键词是“相比”——创造性不是孤立评价技术本身有多先进，而是评价它相对于已有技术方案是否非显而易见。这也是为什么同一项技术在不同检索报告下可能得到不同结论。",
        "二、判断怎么走：三步法把区别特征说清楚",
        "审查实践中常用的判断路径可以概括为三步。第一步，确定最接近的现有技术，通常是技术领域相同、解决的技术问题相近、公开技术特征最多的那份对比文件。第二步，确定发明的区别特征和实际解决的技术问题，即先找出差异，再由差异反推技术真正解决了什么问题。第三步，判断要求保护的技术方案对本领域技术人员是否显而易见，重点看现有技术是否给出把区别特征应用到最接近现有技术中的技术启示。三步法的价值在于把主观感受转成可争论的技术问题，答复时应当沿着这条路径组织意见陈述。",
        "三、答复审查意见的三个着眼点",
        "第一个着眼点是重新审视最接近现有技术的选择。如果审查员选定的对比文件与本申请技术领域或技术问题差距较大，可以提出更合适的对比文件，从源头改变比较基准。第二个着眼点是把技术效果写成可核验的内容。笼统写“效果好”没有意义，应给出参数、实验条件或可比较的数据，并说明区别特征与技术效果之间的因果关系。第三个着眼点是组合发明要说明为什么没有技术启示。当审查员认为多项现有技术可以简单拼接时，应当说明组合存在的障碍、技术方向的相反提示，或组合后无法达到本申请效果的原因。",
        "四、从现象到判断：布局逻辑要前移",
        "现象是，不少申请在实质审查阶段才第一次认真阅读对比文件，临时补充实验数据，答复空间很窄。原因在于前期撰写时只把技术方案写完整，没有同步检索并预埋区别特征与技术效果的证据。影响是，审查意见答复变成被动辩护，授权范围被反复压缩，甚至错过答复期限导致视为撤回。判断是，东莞专利申请的质量竞争正在前移到撰写阶段：申请前先做检索、把核心区别特征写进独立权利要求、把可比较的技术效果写进说明书，比事后补救更有效。",
        "五、需要注意什么：三个常见误区",
        "其一，把市场成功等同于创造性。市场表现可以佐证，但不能替代技术层面的非显而易见性论证。其二，把技术效果写成主观评价。缺少可核验数据的效果陈述，很难被采信。其三，忽略发明与实用新型的标准差异。两者在创造性要求上措辞不同，答复策略也应区分，不宜照搬同一套模板。此外，答复期限属于程序性要求，逾期未答复可能导致申请被视为撤回，时间安排同样重要。",
        "六、适用场景与服务建议",
        "适用场景包括收到审查意见后的答复策略制定、驳回后的复审准备、授权前的权利要求范围调整，以及研发立项阶段的专利检索与布局。莞促知产提供东莞专利申请、检索分析与审查意见答复服务，可协助企业对照对比文件梳理区别特征、组织技术效果证据，并结合松山湖知识产权服务需求提供就近对接。具体结论仍应以审查员意见和个案技术资料为准。",
        "写在最后",
        "创造性不是写作技巧问题，而是技术与证据的组织问题。把检索、撰写和答复放在同一条线上规划，专利才能从一纸申请变成稳定的权利。",
    ],
    "news/n68.html": [
        "2026年东莞高企申报已经收官。东莞市科学技术局转发《关于组织开展广东省2026年高新技术企业认定工作的通知》（粤科函产字〔2026〕903号）后明确，全年分3个批次申报，每家企业只能申报1次，省阳光政务平台提交截止日分别为6月26日、7月27日和8月27日。通知还提示，2023年通过认定的企业2026年资格期满须重新认定。窗口期集中、机会只有一次，临时拼材料的做法越来越难走通。",
        "一、硬门槛：知识产权所有权是一票否决项",
        "《高新技术企业认定管理办法》（国科发火〔2016〕32号）第十一条列了八项条件：注册成立一年以上；通过自主研发、受让等方式获得对主要产品（服务）起核心支持作用的知识产权所有权；技术属于《国家重点支持的高新技术领域》；科技人员占当年职工总数不低于10%；近三个会计年度研发费用占销售收入比例按规模分档，最近一年收入小于5000万元（含）不低于5%，5000万元至2亿元（含）不低于4%，2亿元以上不低于3%，且境内研发费用占全部研发费用不低于60%；近一年高新技术产品（服务）收入占总收入不低于60%；创新能力评价达标；申请前一年内无重大安全、质量事故或严重环境违法行为。《高新技术企业认定管理工作指引》（国科发火〔2016〕195号）明确，不具备知识产权的企业不能认定为高新技术企业。",
        "二、评分细项：东莞专利申请的类型与数量怎么算分",
        "创新能力评价满分100分，综合得分70分以上（不含70分）才符合，其中知识产权与科技成果转化能力各不超过30分，研发组织管理水平与企业成长性各不超过20分。知识产权项下，技术先进程度、核心支持作用、数量、获得方式分别不超过8分、8分、8分、6分。数量这一项，1项及以上Ⅰ类得7至8分，5项及以上Ⅱ类得5至6分，3至4项Ⅱ类得3至4分。发明专利、集成电路布图设计专有权等按Ⅰ类评价，实用新型、外观设计、软件著作权（不含商标）按Ⅱ类评价。Ⅰ类在有效期内可重复使用，Ⅱ类仅限使用一次；自主研发的得分高于仅有受让、受赠或并购的情形。",
        "三、为什么年年准备、年年卡在知识产权上",
        "现象是不少企业临近截止才转让几件专利充数。原因有三：一是Ⅱ类知识产权只能用一次，往年用过的今年不再计分；二是专利从发明人手里转到公司名下需要办理手续，时间不可压缩；三是专利与主营产品、研发项目对不上，核心支持作用这一项很难拿高分。影响是材料看似齐全，综合得分却卡在70分线附近。判断上，认定导向已经从有没有证，转向证书能否与产品、研发投入、收入结构相互印证。东莞2026年备案环节还要求填写服务机构名称，同样指向规范申报。",
        "四、下一轮准备：四件事按顺序做",
        "第一，先列主营产品对应的技术点，按Ⅰ类优先、Ⅱ类补位规划东莞专利申请，把支撑产品的技术及时确权；第二，核对权属，专利权人和软件著作权人应为申请企业，法定代表人的专利要先办理转让；第三，建立研发费用辅助账，按三档比例归集，确保境内研发费用占比达标；第四，把知识产权与研发项目、高新技术产品、成果转化材料逐项对应，避免各说各话。2023年通过认定、今年资格期满的企业，还要先完成名称或注册地变更和年报填报。",
        "写在最后",
        "高企认定正在从一次性资格变成持续合规：资格有效期内每年5月底前还要填报上一年度知识产权、科技人员、研发费用与收入等报表。对松山湖知识产权服务需求集中的科技企业来说，把知识产权布局当成年度经营动作，比对申报节点更稳妥。莞促知产扎根东莞松山湖，围绕专利挖掘布局、高新技术企业认定申报辅导与研发归集衔接提供一对一服务。具体条件与批次安排以主管部门当年度通知为准。",
    ],
    "news/n69.html": [
        "据世界知识产权组织公开信息，《专利合作条约》（PCT）目前有一百五十多个缔约国，商标国际注册马德里体系覆盖一百三十多个国家。制度通道已经铺开，但不少制造企业仍停留在产品先出海、权利以后补的阶段：等收到平台投诉或发现商标被抢注，才回头查目标国布局。两条通道规则不同、期限不同，选错一步，往往要付出额外的时间和费用。",
        "一、东莞专利申请之后：PCT解决多国专利布局",
        "中国于1994年1月1日加入PCT，国家知识产权局可作为受理局、国际检索单位与国际初步审查单位。申请人可用中文或英文提交一份国际申请，指定多个缔约国。向国外申请专利通常有两条路：巴黎公约途径要求自优先权日起12个月内分别向目标国提交申请；PCT途径则是在12个月内提交一份国际申请，并通常自优先权日起30个月内再决定进入哪些国家。国际阶段会出具国际检索报告和书面意见，申请人可据此判断授权前景、修改申请文件，再决定是否投入各国费用。国际公布一般在优先权日起18个月进行，授权仍由各国专利局依本国法律独立决定，检索报告没有约束力；外观设计不能走PCT途径。",
        "二、马德里商标：一份申请对应多个缔约方",
        "马德里体系由世界知识产权组织国际局管理，法律框架由1891年《商标国际注册马德里协定》和1989年《商标国际注册马德里协定有关议定书》（1995年生效）构成；中国于1989年加入协定、1995年加入议定书。申请人以国内基础注册或基础申请为前提（在中国通常为商标注册证或商标受理通知书），用一种语言提交一份申请、缴纳一组费用，即可指定多个缔约方；国际申请的图样、类型、颜色及商品范围不得超出基础申请。据公开资料，体系覆盖一百三十多个国家，国际注册有效期10年、可续展；指定缔约方12至18个月内未发驳回通知的，商标自动获得保护。但要留意中心打击：国际注册之日起5年内，若基础注册被撤销、无效或基础申请未获核准，效力将及于所有指定缔约方。部分东南亚、非洲国家不在体系内，需逐一国家注册。",
        "三、为什么路径选择容易踩空",
        "现象是专利和商标常被当成一套流程来办，原因在于两条体系的底层逻辑不同：PCT提供一段国际阶段的缓冲期，让企业有时间拿检索报告做决策；马德里体系以国内基础商标为根，基础不稳，多国权利会一起受影响。影响是期限一旦错过就难以补救——优先权12个月、国家阶段30个月、中心打击5年，都是硬约束。判断上，涉外知识产权布局的思路应从哪里申请方便，转向市场与竞争在哪里发生：先确定目标市场，再倒推路径。",
        "四、按目标市场做组合：四步可执行清单",
        "第一步，列出目标市场清单，包括现有出口国、计划开拓的市场、竞争对手所在地和贸易中转地；第二步，技术成果在完成东莞专利申请后评估走PCT还是巴黎公约途径，注意12个月优先权期限与30个月决策窗口，外观设计另走渠道；第三步，品牌先在国内夯实基础注册，再评估马德里指定范围，同时排查中心打击风险，体系外国家采用逐一国家注册；第四步，把海外权利与海关备案、电商平台品牌备案衔接，并建立年费与续展台账。",
        "写在最后",
        "涉外知识产权布局正在从出海后的补救动作，变成出货前的必答题。对东莞制造企业而言，把专利与商标两条线分开规划、按目标市场倒推路径，比事后救火更划算。莞促知产扎根东莞松山湖，围绕涉外商标布局、PCT申请衔接与出海前风险排查提供一对一服务，方便有松山湖知识产权服务需求的企业就近对接。条约成员范围与办理流程以世界知识产权组织及主管部门最新公布为准。",
    ],
    "news/n65.html": [
        "一份涉外纠纷报告披露了一组反差数据：上半年中国企业涉美新增知识产权案件达一千零一十二件，同比增长37.31%；同期美国整体诉讼量却下降6.93%。别人的案子在减少，中国企业的在增多——这个信号，值得每个把产品卖到海外的东莞企业认真看待。",
        "一、案件在涨，风险点在哪里",
        "数据背后有几个典型场景。其一是专利纠纷：去年9月，一家中国消费级三维打印企业在美国被陪审团认定侵犯对方四项专利，裁定支付两千七百六十万美元补偿性赔偿。值得注意的是，涉案专利涉及清料塔、路径生成等应用层技术，并非底层核心工艺。这说明采用成熟技术路线，不等于没有专利风险，产品的一个结构或功能细节都可能落入他人权利要求。",
        "其二是商标抢注。地方知识产权部门的预警显示，九成以上中国出海企业遭遇过商标海外抢注。今年二月，十二个中国知名酒类品牌在印度尼西亚被同一主体批量抢注；此前还有一百二十多家广东礼品玩具企业商标在智利遭批量抢注。品牌还没站稳，名字先被人占了。",
        "二、跨境卖家面对的三重风险",
        "报告还提到一种常见模式：部分权利人通过集中列名多家电商店铺提起诉讼，并申请临时限制令与资产冻结。有卖家直到收到平台资金限制通知，才发现自己已被卷入海外诉讼。两起缺席判赔案例中，金额分别约为三百八十八万和三百九十一万美元。这足以提醒卖家：删除商品、关闭店铺，并不等于风险归零。",
        "三、事前排查：把功课做在出海之前",
        "产品进入目标市场前，应结合具体产品与目标国专利开展检索，必要时做自由实施分析，重点核查结构、功能、工艺与关键技术特征是否落入他人专利。核心品牌要尽早申请海外商标，续展与权利状态同样要盯。产品包装、宣传图片、说明书、平台展示素材涉及的著作权问题，也不能遗漏。",
        "四、事后应诉：沉默不是解决方案",
        "一旦收到起诉或资金限制通知，先固定证据，再判断案件性质，评估是否答辩、能否申请解封、应抗辩还是和解，不能只凭平台通知下结论。",
        "写在最后",
        "从37.31%的增长到九成以上的抢注比例，趋势很清楚：出海的门槛不只在市场，更在规则。把事前排查与事后应诉两道防线建起来，企业才谈得上掌握主动。莞促知产扎根东莞松山湖，可协助企业梳理海外商标布局与出海前的风险排查。",
    ],
    "news/n66.html": [
        "最高人民法院近期发布的一批反不正当竞争典型案例释放了清晰信号：对恶意侵权，司法正在加大惩戒力度。几起案件的赔偿数字与裁判逻辑放在一起看，企业能读出比数字本身更重要的东西。",
        "一、技术秘密案：四千四百五十八万元只是补偿基数",
        "一起侵害技术秘密纠纷中，最高法二审认定，某工程公司违反保密协议，披露并使用他人技术秘密承揽项目。法院认为，技术秘密侵权直接决定了该项目商业机会，技术提供方在项目中的取酬数额可视为技术秘密商业价值的反映，据此将补偿性赔偿确定为四千四百五十八点四九万元。因侵权恶意明显、情节严重，再适用两倍惩罚性赔偿。关键在于：技术秘密的价值，可以用侵权人的获利来衡量。",
        "二、重复侵权案：换个马甲也躲不掉",
        "另一起商标侵权案中，网店经营者在按摩器、筋膜枪等数十款商品链接里突出使用他人品牌字样。此前他已因同类侵权达成和解、承诺停止，随后却变更主体、设立新公司继续侵权。法院按侵权获利二点四万元为基数，适用二点六倍惩罚性赔偿，连同开支共判赔七万余元。依据今年五月起施行的司法解释，和解承诺后再犯可直接认定侵权故意，倍数也可以不是整数。",
        "三、字号仿冒案：规范使用全称也不能免责",
        "最高法再审的一起案件中，某珠宝公司将与知名商标近似的标识作为企业字号登记使用。二审曾认为规范使用全称不构成不正当竞争，最高法再审纠正：将近似标识登记为字号，即使规范使用仍不足以避免混淆的，应认定构成不正当竞争，“傍名牌”的空间进一步收窄。",
        "四、趋势判断：维权的关键在证据",
        "三起案件串起来看，有两个共同点。一是赔偿计算越来越看重侵权获利证据——技术秘密案用项目取酬认定获利，商标案用侵权获利作基数；二是重复侵权、换壳再犯、违反承诺都被视为故意的重要信号。对企业而言，启示很实在：平时把权属证书、保密协议、往来记录、侵权线索固定好，维权时才有可用的证据；经营中则要避开仿冒混淆，别把近似标识登记成字号。",
        "写在最后",
        "惩罚性赔偿不是偶发案例，而是持续强化的司法导向。对东莞企业来说，一边管好自己的合规边界，一边把证据意识建立起来，才是应对这一趋势的正确姿势。具体的法律适用以司法机关公布的裁判为准。",
    ],
    "news/n67.html": [
        "知识产权的价值，正在从“拿到证书”转向“用出效益”。近期披露的两组数据把这个趋势摆得很清楚：沉睡的专利在被唤醒，企业的数据开始能换钱。对习惯把知识产权当作成本项的企业来说，这是一次值得重新认识的转变。",
        "一、专利转化：一百四十五点八万次背后的变化",
        "第十五届中国国际专利技术与产品交易会上披露，专利转化运用三年专项行动期间，全国专利转让许可备案达一百四十五点八万次，较专项行动前增长48%。高校、科研机构发明专利产业化率分别达到10.1%和17.2%，提升六点二和三点九个百分点。数字说明两件事：转化通道在变顺畅，但高校专利产业化率仍偏低——既提醒高校提升成果质量，也意味着企业与合作方之间的许可、转让空间还很大。",
        "二、数据资产：从车间里走出来的新证书",
        "另一组数据来自广东。截至今年十月，全省数据知识产权累计申请八千六百九十九件，颁发证书五千九百一十四件；落地质押七十单，融资约十三亿元；促成交易、保险、证券化金额两千四百三十七点九六万元。清远清新区一家陶瓷企业用销售分析数据集做质押，拿到了当地首笔数据知识产权质押贷款；揭阳一家中药企业围绕炮制与质量检测形成十八件数据证书，把过去靠经验掌握的火候与辅料用量，变成了可追溯的依据。",
        "三、两个趋势判断",
        "第一，确权只是起点，运用才是价值兑现的环节。专利要能对应产品与市场，数据要能清晰界定权属与来源，才谈得上许可、转让或融资。第二，中小企业也有机会。检测数据、销售数据、产业数据都可能成为资产；高校院所大量待转化的专利，也为企业提供了获取技术的现实路径。",
        "四、企业当下可以做什么",
        "一是梳理存量专利，分清哪些是核心、哪些可许可或转让，避免维护费花在已无价值的文件上；二是把研发、检测、销售环节形成的数据集盘点一遍，评估确权与合规使用的可能；三是结合融资、申报、合作等场景，提前规划权利清单。",
        "写在最后",
        "从接近五成的转化增长到十三亿元的质押融资，知识产权正在变成可交易、可融资的经营资产。莞促知产扎根东莞松山湖，围绕专利布局、知识产权托管与转化运用提供一对一服务，帮助企业把确权成果真正用起来。具体政策与数据以主管部门发布为准。",
    ],
    "news/n60.html": [
        "广东近日发布知识产权保护和运用十五五规划，提出到2030年知识产权强省建设取得决定性进展。对东莞企业来说，规划里的一组量化目标值得认真读懂，因为它们直接指向未来几年知识产权工作的重心：不再只看数量，而是看质量、看运用、看出海。",
        "一、每万人口高价值发明专利：从32.2件到45件以上",
        "规划提出，力争每万人口高价值发明专利拥有量由32.2件提高到45件以上。高价值发明专利强调技术含量与市场价值，不是简单堆数量。对制造企业而言，这意味着专利布局要围绕核心技术和主力产品来做，把真正能形成竞争力的技术及时确权，而不是为凑数申请一批用不上的专利。",
        "二、PCT国际专利累计申请量：瞄准44.6万件以上",
        "截至今年9月底，广东累计PCT国际专利申请量已达35.2万件，占全国总量的43%。规划提出，十五五末累计申请量提高到44.6万件以上。东莞外向型企业多，产品销往海外，海外专利布局是绕不开的一课。出口市场在哪里、竞争对手在哪里，专利保护就应该跟到哪里，避免产品出海后才发现技术没有当地保护。",
        "三、专利密集型产业占比：提高到19.5%以上",
        "规划还提出，专利密集型产业增加值占地区生产总值比重提高到19.5%以上。这一指标衡量的是知识产权与产业融合的深度。对企业来说，专利不只是拿证，更要能支撑产品、支撑市场、支撑融资。把专利嵌入研发、生产、销售的链条，才能让创新真正变成资产。",
        "四、转让许可超80万次，让知产真正流动起来",
        "规划提出，十五五期间全省专利转让许可总数超80万次，知识产权服务业收入超150亿元，社会满意度提升到84.5分以上。这组数字释放的信号很明确：知识产权要促进中小企业发展，要通过许可、转让、质押融资等方式盘活。企业与科研机构之间的成果转化、高校专利的开放许可，都会成为新的机会点。",
        "写在最后",
        "从32.2到45件、从35.2万到44.6万件、从19%到19.5%，数字变化的背后是一条清晰的路径：创造要更精、保护要更严、运用要更活。东莞企业不妨对照这几个方向，梳理自己的专利存量、海外布局与成果转化计划，把规划的方向变成企业自身的行动表。",
    ],
    "news/n61.html": [
        "工业和信息化部、国家网信办、税务总局、国家知识产权局等四部门近日联合印发通知，部署进一步防范不良中介机构影响优质中小企业培育认定。通知从认定管理、服务引导、数据核验、联合执法、创新管理机制五个方面入手，持续擦亮专精特新金字招牌。企业在申报高企、专精特新等项目时，有几条底线要守住。",
        "一、审核更严：双随机加专利前端排查",
        "通知明确，在专精特新中小企业和专精特新小巨人企业认定中，省级主管部门要按双随机方式组织专家审核，不得把审核工作委托给从事相关申报中介服务的机构。同时加强与知识产权、税务等部门协同，研究建立专利前端排查机制，对专利异常情况排查、对专利质量进行评价，并探索用人工智能、大数据提高审核能力。",
        "二、数据要真：指标异常将被重点核查",
        "通知要求严格落实实地核查，防范数据材料包装和造假，对指标异常、数据矛盾、突增突减等情况重点核查。这意味着临时拼凑专利、突击补材料、包装财务数据的做法风险很高。企业的知识产权数量、研发投入、财税数据之间要能相互印证，平时就要把台账做扎实，而不是申报前临时抱佛脚。",
        "三、红线清楚：造假将被取消认定",
        "通知提出，对存在数据材料造假情形的企业，取消认定且三年内不得再次申报；不良中介机构的典型案例将在优质中小企业梯度培育平台通报。对采取欺诈、诱骗、恐吓、威胁等不正当手段获客的中介，鼓励企业依法报案。这条规定提醒企业，选择服务机构要看资质与口碑，不能被保证结果的承诺牵着走。",
        "四、对企业的三点提醒",
        "第一，把功夫下在平时，知识产权按经营节奏持续布局，不搞申报前突击；第二，认真核对申报材料，确保所有数据真实、可追溯、彼此一致；第三，选择依法设立、规范执业的服务机构，明确服务边界，任何机构都不能对认定结果作出保证性承诺。",
        "写在最后",
        "政策收紧的方向，是让认定回归企业的真实实力。对东莞企业而言，与其担心审核变严，不如借此把知识产权管理、研发归集与财务规范做扎实。扎实的基本功，才是应对各类申报最稳妥的底气。具体申报条件与要求以当年度官方通知为准。",
    ],
    "news/n62.html": [
        "第23届上海知识产权国际论坛在上海开幕，主题是新兴领域知识产权保护。论坛上披露的一组数据引起不少企业关注：国家知识产权局已上线大模型检索与人工智能学术助手、法律助手，借助多模态大模型进行近似图形商标智能比对，检索准确率提升近25%；加拿大在工业品外观设计审查中部署人工智能图像检索工具后，平均检索时间从80分钟缩短到32分钟。",
        "一、审查工具升级，带来什么变化",
        "过去商标近似比对主要依靠审查员人工判断，图形是否近似、构图是否接近，多少带有主观成分。智能比对上线后，图形要素的相似度可以被更系统地扫描和比对。对企业来说，这意味着过去靠改动一两笔、换个颜色就想绕开在先商标的做法，空间明显变小，注册前的风险排查更应该认真做。",
        "二、注册前查询要做得更扎实",
        "商标注册前的近似查询，不再是走过场。建议企业从三个层面入手：一是文字商标的音、形、义比对，二是图形商标的整体构图与显著部分比对，三是文字与图形组合后的整体印象比对。对核心品牌，还要在主要类别和相关类别上都做检索，避免只查一个类别留下空白。",
        "三、留意规则本身也在更新",
        "论坛还释放了制度层面的信号。新修订的商标法新增动态标志作为可注册商标要素，以适应数字化传播需求，将于2027年1月起施行；修订后的专利审查指南明确计算机程序产品可直接申请专利；集成电路布图设计保护条例把光子芯片、量子芯片纳入保护范围。规则在扩容，企业的品牌与技术布局也要跟上节奏。",
        "四、工具再强，判断仍靠人",
        "需要提醒的是，智能比对提高的是检索效率与准确率，最终的权利边界仍要依据法律规则判断。对企业而言，工具越强大，越需要专业的人把规则讲清楚：哪些要素显著性弱、哪些类别必须覆盖、哪些近似风险需要提前规避。把专业判断放在前面，才能减少后面的驳回与异议。",
        "写在最后",
        "从近25%的准确率提升到80分钟缩短到32分钟，人工智能正实实在在地进入审查环节。对打算注册商标的企业来说，最务实的应对就是把注册前的查询做扎实、把类别布局想清楚。莞促知产扎根东莞松山湖，可协助企业开展商标查询、类别规划与注册申报，把风险挡在申请之前。",
    ],
    "news/n63.html": [
        "《西安市知识产权保护和促进条例》自2026年12月1日起正式施行。这是西安知识产权领域首部综合性地方性法规，全文共31条，贯通创造、运用、保护、管理、服务全链条，标志着知识产权治理从实践探索迈入法治定型新阶段。条例虽是地方立法，其中体现的思路对企业布局与合规管理有普遍启示。",
        "一、八大客体全覆盖，保护范围更广",
        "条例覆盖作品、专利、商标、地理标志、商业秘密、植物新品种、集成电路布图设计、数据知识产权八大客体，针对每个领域设置差异化保护规则。版权领域探索区块链存证，专利领域深化产业专利导航，商标领域引导海外布局并严打恶意注册，数据领域探索确权登记与风险防控。全覆盖意味着企业要保护的资产类型越来越多样。",
        "二、数据看创新：每万人发明专利101.49件",
        "截至2026年7月底，西安有效发明专利拥有量13.4万件，每万人发明专利拥有量101.49件，每万人高价值发明专利拥有量40.85件。在世界知识产权组织2026年全球百强创新集群榜单中，西安排名由上一年的第29位上升到第23位。数据是城市创新活力的体现，也说明高价值专利正在成为衡量创新能力的核心指标。",
        "三、建立知识产权承诺制度",
        "条例有一项值得企业留意的制度：自然人、法人参加政府投资或政府采购项目、申请财政资金补助、参评政府表彰奖励，涉及知识产权内容的，应提交未侵犯他人知识产权的书面承诺；承诺不实的，可取消资格并追回资金、撤销奖励。这提示企业在参与各类政府项目时，要先理清自身的知识产权权属与风险。",
        "四、纠纷化解有了更多路径",
        "条例构建了调解、仲裁、行政裁决、诉讼有机衔接的多元纠纷解决机制，并固化技术调查官制度，健全涉外知识产权服务与海外维权专家库。对企业来说，遇到纠纷时有了更多可选路径，可以根据成本和效率选择更合适的方式解决争议。",
        "写在最后",
        "从八大客体全覆盖，到承诺制度与多元化解，地方立法传递的信号是：知识产权正在从鼓励创造走向全链条治理。东莞企业不妨对照这些方向，梳理自身的权利类型、权属状态与合规承诺，把管理做在前面。具体的政策要求以当地官方发布为准。",
    ],
    "news/n64.html": [
        "国家知识产权局条法司在第23届上海知识产权国际论坛上介绍，新修订的商标法新增动态标志作为可注册商标要素，新修改的集成电路布图设计保护条例把光子芯片、量子芯片纳入保护范围，修订后的专利审查指南明确计算机程序产品可直接申请专利。几项规则陆续落地，软件与科技企业的布局思路也需要相应调整。",
        "一、计算机程序产品可直接申请专利",
        "修改后的专利审查指南明确，计算机程序产品可以作为专利保护客体。过去很多软件企业只能把算法写成方法或装置，保护范围受限；现在可以把程序本身作为一个整体来主张。对企业而言，这是实实在在的机会：核心算法、工业软件、嵌入式程序，都可以重新评估是否具备申请条件，把技术成果写成更稳定的权利。",
        "二、能申请不等于能授权",
        "需要提醒的是，客体放宽只是打开了一扇门，授权条件并没有降低。新颖性、创造性、实用性依然要逐项满足，说明书要写清楚技术方案，权利要求要清楚简要。审查规则同时强调，对解决技术问题没有贡献的特征通常不会带来创造性，靠堆砌非必要特征凑创造性的做法行不通。涉及人工智能伦理的方案，还要把合规性写进申请文件。",
        "三、几项变化串起来看",
        "把时间表排开：2026年1月起计算机程序产品可申请专利，2026年10月起光子、量子芯片布图设计纳入保护，2027年1月起动态标志可作为商标要素注册。这些变化共同指向新兴领域：技术迭代越快，越要在商业价值的窗口期内把保护落地。企业若等到产品上市、竞争加剧才想起确权，往往已经错过最佳时机。",
        "四、软件企业当下可以做什么",
        "第一，梳理手上的算法与软件成果，判断哪些适合走专利、哪些适合软件著作权登记，形成组合保护；第二，技术交底书写清技术问题、方案与效果，配合必要的流程图，帮助代理人准确撰写；第三，对核心程序评估程序产品这一新客体的适用可能；第四，结合出海计划，同步考虑海外布局。",
        "写在最后",
        "制度在为新产业打开通道，机会留给提前准备的企业。莞促知产扎根东莞松山湖，围绕专利挖掘、布局与撰写提供一对一服务，帮助软件与科技企业把技术成果写成保护范围清晰、经得起审查的权利。具体规则以国家主管部门正式发布的文件为准。",
    ],
    "news/n57.html": [
        "人工智能、虚拟现实、大数据等新兴领域的品牌，正在成为商标注册的新热点。主管部门在近期审查规划中也提出，要研究新兴领域的商标注册需求，做好相关商品分类工作。对准备入局的企业来说，名字怎么起、类别怎么选，比过去更考验前瞻性。莞促知产按流程讲清要点。",
        "一、新兴领域商标为什么更复杂",
        "新兴领域的品牌往往同时涉及软件、平台服务、硬件设备和数据处理，业务边界不像传统行业那样清晰。一个人工智能产品可能既涉及程序本身，又涉及在线服务、数据分析和智能硬件。如果注册时只覆盖一个类别，业务扩展后就容易出现保护空档。",
        "二、类别选择要跟着业务链条走",
        "选类别的核心不是跟风，而是贴合实际经营。企业可以先列出当前主营业务和近期规划：提供软件工具的，关注计算机软件与相关服务类别；做平台与在线服务的，关注线上服务与广告宣传类别；涉及智能设备的，还要覆盖产品本身。核心类别之外，再沿业务链条补充关联类别。",
        "三、命名要兼顾显著性与可注册性",
        "新兴领域常见的命名误区，是把行业通用词直接当作商标，例如直接用“智能”“算法”“云”等描述性词汇。这类名称显著性弱，容易被人用于描述产品本身，注册和保护都有难度。更稳妥的做法是创造具有识别度的品牌名，再配合图形或设计形成整体识别。",
        "四、注册前的检索要更早做",
        "新兴领域申请活跃，名称撞车的概率不低。建议在确定品牌名之前就做近似查询，而不是等产品上线、宣传材料印好之后再补。检索时既要查相同或类似商品上的相同商标，也要关注读音、含义相近的标志，并准备备选名称。",
        "五、提交与后续管理",
        "材料准备包括主体证明、商标图样、类别与项目清单，委托办理的还需代理委托书。提交后留意审查意见与公告动态，注册成功后留存使用证据、关注续展节点。对计划出海的企业，还要尽早评估目标国家的注册路径。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业开展新兴领域的商标近似查询、类别规划、命名评估与注册申报，并结合人工智能、虚拟现实等业务场景给出保护建议。有相关品牌布局需求的企业，欢迎与我们交流。",
        "写在最后",
        "新兴领域的变化快，但商标注册的基本逻辑没变：名字要有识别度，类别要覆盖业务，检索要做在前面。把这些基础工作做扎实，品牌才有稳定的保护。",
    ],
    "news/n58.html": [
        "很多企业注册完商标、申请完专利，就以为知识产权工作结束了。实际上，年费、续展、监测、许可管理这些后续事项琐碎却关键，一旦漏掉，权利可能悄然失效。知识产权托管就是把这些事交给专业机构持续打理。莞促知产讲清托管到底管什么、哪些企业适合。",
        "一、托管的本质是把节点管起来",
        "知识产权权利有生命周期：申请、授权、维持、运用、保护。每个阶段都有时间节点和材料要求。托管服务的核心，是建立台账、跟踪节点、提醒办理，让企业不会因为忙碌而错过关键动作。它不是替代企业决策，而是把执行层面的事务做扎实。",
        "二、商标托管通常包含什么",
        "商标方面，常见内容包括续展提醒与办理、名义与地址变更、许可备案协助、近似商标监测、使用证据归档等。对企业名下有多件商标的情况，统一梳理类别与项目，避免保护出现空档，也是托管的重要工作。",
        "三、专利托管通常包含什么",
        "专利方面，常见内容包括年费监控与缴纳提醒、权利状态跟踪、专利侵权线索监测、文件与证书归档等。对拥有多项专利的企业，还会按产品线梳理专利组合，看清哪些是核心专利、哪些需要补强，避免维护费用花在已经没有价值的文件上。",
        "四、哪些企业适合做托管",
        "适合的企业通常有几种情况：权利数量较多、内部没有专门人员管理；业务扩张快，商标与专利持续增加；有融资、申报或出海计划，需要清楚的权利清单；曾经因为漏办年费或续展吃过亏。权利越少、越简单的企业，可以先用自己的台账管理。",
        "五、选择托管服务要看什么",
        "一看台账是否清晰，能否按类别、产品线、时间节点查看；二看提醒是否及时，重要事项有没有人跟进；三看服务是否覆盖确权之后的运用与维权，而不只是代缴费用；四看保密措施是否到位。企业可以要求服务机构演示管理流程，而不是只听承诺。",
        "六、莞促知产的托管服务",
        "莞促知产扎根东莞松山湖，围绕商标、专利、版权等权利提供台账管理、节点提醒、状态监测与后续事务办理，并结合企业业务给出布局与运用建议。对有多条产品线、多项权利的企业，我们会先做一次梳理，再制定管理方案。",
        "写在最后",
        "知识产权的价值在确权之后才开始。把日常管理这件小事做稳，权利才不会在关键时刻掉链子。有托管需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n59.html": [
        "知识产权服务好不好，往往不只看专业能力，还要看企业找不找得到人、沟通顺不顺、响应快不快。莞促知产扎根东莞松山湖，围绕本地企业的经营场景组织服务，把确权、维权、申报与运营串成一条线，让企业在需要的时候能找到身边的专业支持。",
        "一、为什么强调本地服务",
        "东莞企业的业务场景很具体：产品要出海、平台要上架、项目要申报、品牌要推广。这些场景对应的知识产权需求往往交织在一起。本地机构能够面对面沟通，更快理解企业的产品与业务，减少来回解释的成本，也更便于跟进长期服务。",
        "二、一对一顾问对接",
        "莞促知产采用一对一顾问对接的方式，由顾问了解企业的业务方向、产品结构和市场计划，再协调内部专业资源。对企业来说，不用在多个部门之间反复说明情况；遇到问题时，也能找到明确的对接人。",
        "三、确权与维权并行",
        "确权是基础，维权是保障。莞促知产的服务覆盖专利、商标、版权的申请与布局，也覆盖侵权监测、线索核查、证据整理和争议应对。两条线放在一起考虑，企业才能在发现问题时迅速判断该走哪条路径。",
        "四、申报与运营衔接",
        "知识产权不只是证书，还能服务于企业经营。高新技术企业认定、知识产权贯标、许可转让、质押融资这些事项，都建立在清晰的权利基础之上。莞促知产把申报辅导与权利运营衔接起来，帮助企业把知识产权用起来。",
        "五、服务流程怎么走",
        "从需求沟通开始，依次是方案梳理、资料准备、服务实施与交付跟进。每个节点都有对应的沟通与确认，企业可以随时了解事情进展。流程看似简单，关键在于每一步都有人负责、有记录可查。",
        "六、莞促知产与莞促集团",
        "莞促知产是莞促集团旗下专注知识产权与科技申报的机构，与集团在财税、企业服务、数字科技等板块形成协同。企业在成长过程中遇到的关联需求，也可以通过集团体系获得衔接支持。",
        "写在最后",
        "专业服务能力，加上看得见的响应速度，才是企业真正需要的支持。莞促知产扎根东莞松山湖，欢迎企业到访交流，也欢迎通过官网联系我们栏目提出具体需求。",
    ],
    "news/n52.html": [
        "世界知识产权组织近期发布的《世界知识产权指标》报告显示，全球创新主体提交的专利申请量再创新高，中国申请量继续保持领先地位。对东莞企业来说，这组数字既是好消息，也是提醒：申请量领先之后，更该关心专利质量和海外布局。莞促知产把报告里的关键信息梳理出来，结合公开统计讲清企业该看什么。",
        "一、全球专利申请再创新高",
        "报告显示，全球创新主体提交的专利申请量保持增长，增速为近年来较快水平。这一趋势说明，无论技术周期如何缩短，专利仍是企业确认创新成果、参与市场竞争的重要工具。申请总量的增长，也意味着审查资源和权利稳定性的竞争更加激烈，粗放式申请的空间正在变小。",
        "二、中国申请量继续位居前列",
        "公开信息显示，中国国家知识产权局受理的专利申请量约占全球总量的近一半，中国申请人的专利授权量也保持领先，有效专利保有量连续多年位居全球首位。从数量看，中国已经是名副其实的专利大国。但数量领先不等于每一件专利都能形成有效保护，企业真正需要关心的是手中的专利能不能覆盖核心产品、经得起争议检验。",
        "三、商标领域的数字同样值得关注",
        "报告显示，全球商标申请总量保持庞大规模，中国申请量位居首位。商标申请活跃，反映品牌意识在中小企业中快速普及。与此同时，近似查询、类别规划、使用证据留存这些基础工作的重要性也在上升——申请得多，意味着撞名的概率更高，前置检索的价值更大。",
        "四、从数量到质量，三个信号要看懂",
        "第一个信号是审查导向转向质量。国家知识产权局近期部署的审查规划明确提出质量第一，新兴领域审查规则也在持续完善，靠堆数量占用资源的做法不再划算。第二个信号是新兴领域成为竞争焦点，人工智能、大数据、绿色低碳等方向的专利布局正在加速。第三个信号是海外布局成为必选项，报告专门提到中国申请人在国外的专利申请量持续增长。",
        "五、东莞企业的应对思路",
        "对东莞制造业企业来说，可以从三件事做起：一是把研发成果按技术价值分级，核心方案重点撰写、做实权利要求，普通改进量力而行；二是围绕主力产品做组合布局，而不是零散申请；三是有出口计划的企业，尽早规划目标国家的专利和商标路径。莞促知产扎根东莞松山湖，可协助企业做专利检索、布局规划与海外申请衔接，把数据里的趋势转化为可执行的动作。",
        "写在最后",
        "全球数据讲的是宏观格局，企业要做的是微观决策。申请量领先的大背景下，更要把每一件专利、每一件商标做扎实。想结合自身业务做一次布局梳理，欢迎与莞促知产交流。",
    ],
    "news/n53.html": [
        "对于准备在海外申请专利的企业来说，审查周期长是常见痛点。近期，中国与新西兰之间的专利审查高速路试点宣布继续延长，多个国家的审查机构也在扩充加快审查的通道。这些机制到底能帮企业省什么？莞促知产按流程讲清楚。",
        "一、什么是专利审查高速路",
        "专利审查高速路可以理解为审查结果的互认机制。申请人如果已经在一个国家的专利局获得可授权意见，可以据此向另一个国家的专利局提出加快审查请求，对方参考已有的检索与审查结论推进案件。它的价值在于减少重复劳动，让同一技术在不同国家的审查节奏更协调。",
        "二、中新试点延期带来什么",
        "中国国家知识产权局与新西兰知识产权局宣布，专利审查高速路试点继续实施，提交请求的条件与流程保持不变。对有新西兰市场计划的企业来说，这意味着在先申请形成可授权意见后，可以让后续申请走得更快，减少海外权利空窗期。需要注意的是，高速路加快的是审查流程，并不会降低授权标准。",
        "三、其他国家的加快通道也在变化",
        "多国审查机构正在扩充优先审查的适用范围，一些经济体把人工智能、机器人、青年创业企业等纳入快速通道；也有审查机构引入人工智能图像检索工具，把外观设计检索时间压缩到更短。这些变化说明，审查提速正在成为全球趋势，企业如果能提前准备材料，就有机会更快拿到权利。",
        "四、哪些企业适合使用这类机制",
        "适合的企业通常有几个特征：同一技术方案已在多个国家布局；有明确的产品上市或融资时间表；在先申请已经取得积极的审查意见；具备规范的技术资料和翻译能力。如果技术方案本身还不稳定、权利要求需要大改，急着走快速通道反而容易暴露问题。",
        "五、申请前的准备要点",
        "先核对在先审查意见与目标国家的请求条件，再准备对应文件与翻译材料，确保技术方案表述前后一致；同时评估费用与时间安排，把加快审查纳入整体布局节奏。企业还要留意不同国家的规则差异，避免把一套材料原样套用到多个国家。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业判断是否符合加快审查条件、梳理在先申请与海外布局的衔接、准备相关材料，并在涉外专利与商标申请环节提供专业支持。对有出海计划的企业，我们会把审查路径与市场节奏放在一起考虑。",
        "写在最后",
        "审查提速的价值，不在于快本身，而在于让权利与市场节奏对上。有海外布局需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n54.html": [
        "商标注册是一件高频发生的事。公开统计显示，商标申请量、注册量与有效注册量都保持在较大规模。但很多企业只关心“能不能注册”，很少看懂这几组数字之间的关系。莞促知产结合近期统计数据，讲清数字背后的注册逻辑。",
        "一、三组数字分别说明什么",
        "商标申请量反映的是市场主体的品牌申报活跃度；注册量反映最终获准注册的结果；有效注册量则反映累计积累下来、仍然有效的商标总量。三者口径不同，不能简单互相替代。申请量高，说明品牌意识强；注册量与申请量之间的差距，则提醒企业注册并非百分百成功。",
        "二、申请与注册之间的差距意味着什么",
        "从公开数据看，申请量与注册量之间存在明显差距。这些落差通常来自近似驳回、材料补正不及时、异议争议、主动撤回等多种情况。对单个企业而言，最可控的是前期检索和类别规划：名字想得好，不代表能注册；先把近似排查做扎实，才能减少无效投入。",
        "三、有效注册量增长带来的启示",
        "有效注册商标存量持续增长，意味着市场上已被占用的名称越来越多，新品牌起名和检索的难度在上升。企业不能只盯着一个心仪的名称，最好准备备选方案，并在核心类别之外评估关联类别和防御类别，避免业务扩展后被人抢注。",
        "四、广东数据里的东莞视角",
        "从地区统计看，广东的商标申请量、注册量和有效注册量都位居前列，这与本地制造业和电商产业活跃密切相关。对东莞企业来说，品牌保护尤其要跟上经营节奏：产品上线、店铺开设、渠道扩张之前，先把商标注册和类别规划做完，避免后期被迫改名或高价回购。",
        "五、给企业的三点建议",
        "一是把检索放在起名阶段，而不是提交之前；二是按主营业务确定核心类别，再沿业务链条补充关联类别；三是注册成功后建立台账，留存使用证据并关注续展节点。把这三步做成固定流程，商标才能真正成为资产。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业开展商标近似查询、类别规划、注册申报和后续监测，并结合东莞企业的经营场景给出保护建议。有品牌确权需求的企业，欢迎与我们交流。",
        "写在最后",
        "数据反映的是整体趋势，落到企业身上就是一次具体的注册决策。看懂数字，少走弯路。有商标注册疑问的企业，欢迎与莞促知产交流。",
    ],
    "news/n55.html": [
        "第23届上海知识产权国际论坛日前举行，新兴领域知识产权保护成为核心议题。当人工智能能够参与创作甚至参与发明，现行的权利边界受到追问。莞促知产梳理论坛释放的信号，结合企业实际布局讲清这些变化意味着什么。",
        "一、技术周期变短，制度需要跟上",
        "论坛上有一个观点被反复提及：传统创新周期以年甚至十年计算，而数字经济的创新周期已经缩短到数月乃至数周。如果保护无法在技术仍有商业价值的窗口期内落地，创新者可能转向商业秘密，专利制度促进公开与传播的功能就会被削弱。这也是多国审查机构推进提速改造的原因。",
        "二、人工智能生成内容的权利边界",
        "关于人工智能生成的内容能否获得著作权保护，论坛上的讨论较为克制。有学者指出，著作权法保护的作品必须源于人类创作，核心在于人是否直接决定了作品的表达性要素。仅靠提示词影响生成方向，通常不足以当然认定为用户创作的作品。对企业而言，这意味着使用生成内容做宣传素材时，不能想当然地认为拥有完整权利。",
        "三、训练数据的合理使用争议",
        "未经许可使用受版权保护的作品训练模型是否构成合理使用，是另一个焦点。论坛观点普遍认为，不能因为使用主体从人变成模型，就把大规模复制直接认定为合理使用。企业若开发或使用相关工具，需要关注数据来源的合法性与授权链条。",
        "四、审查机构正在用技术提升效率",
        "多国审查机构已经在引入人工智能辅助工具，用于近似图形商标比对、文献检索与审查辅助。公开信息显示，图形商标检索准确率有提升，外观设计检索时间也在缩短。对企业来说，审查效率提高意味着授权节奏可能加快，但文件质量不过关仍会被补正，前期准备不能省。",
        "五、企业该怎么应对这些变化",
        "第一，涉及算法和计算机程序产品的技术方案，应及时评估是否适合申请专利，并做好技术交底；第二，使用生成内容参与品牌传播时，注意素材来源与授权，避免权利瑕疵；第三，关注新兴领域的分类和审查规则变化，及时调整商标与专利布局；第四，对核心技术保留完整的研发记录，便于在争议中说明权利来源。",
        "六、莞促知产的观察",
        "莞促知产扎根东莞松山湖，长期关注专利、商标与版权规则的新变化。对东莞企业来说，人工智能不是遥远话题，而是已经进入产品设计、内容生产和研发流程的现实工具。我们会结合企业具体业务，给出确权、检索与风险排查方面的建议。",
        "写在最后",
        "技术变化越快，越需要把权利基础做稳。关注新兴领域的规则动向，是为了让创新成果真正落到企业名下。有相关布局需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n56.html": [
        "为便于企业及时掌握知识产权政策与行业数据变化，莞促知产官网将持续发布数据解读类内容，把公开统计、政策文件和行业报告中的关键信息，整理成通俗易懂的说明，帮助企业看清趋势、做好决策。现将有关事项公告如下。",
        "一、新增内容的主要方向",
        "新增内容将围绕三个方向展开：一是知识产权宏观数据解读，包括专利申请、商标注册、有效权利量等公开统计；二是政策文件要点梳理，重点覆盖审查规则、审查协作机制和新兴领域保护要求；三是面向企业经营场景的分析，把数据变化转化为可执行的布局建议。",
        "二、内容呈现方式",
        "每篇内容将结合公开数据与图表说明，尽量用通俗语言讲清数字含义，避免堆砌术语。涉及统计数字的，会标明数据口径与来源性质，便于读者理解适用范围；涉及具体业务的，会结合注册、申请、维权等实际流程给出提示。",
        "三、数据使用说明",
        "相关内容引用的数据来自国家主管部门公开统计、国际组织公开报告与权威媒体公开报道，仅供知识分享与趋势参考。不同统计口径之间存在差异，具体办理要求以国家主管部门现行规定和官方文件为准。",
        "四、查询与阅读方式",
        "企业可通过官网“新闻资讯”栏目进入政策速递与知产课堂查看相关内容，也可通过网站地图快速定位。对特定数据或政策有疑问的，欢迎通过官网“联系我们”栏目提交咨询，我们会结合实际情况进行说明。",
        "五、后续安排",
        "莞促知产将根据政策更新和数据发布情况，持续补充解读内容，并结合企业反馈调整选题方向。欢迎企业关注官网更新，也欢迎提出关心的问题，我们会把高频问题纳入后续内容安排。",
        "写在最后",
        "数据不是目的，帮助企业看懂趋势、保护创新才是。莞促知产扎根东莞松山湖，提供专利、商标、版权、涉外知识产权与科技项目申报等专业服务，欢迎企业交流咨询。",
    ],
    "news/n47.html": [
        "企业买下一件商标，或把闲置的商标转出去，听起来只是签一份协议、付一笔费用。但商标权属于需要登记的权利，只有按规定完成手续，受让人才能真正把权利拿到自己名下。现实中因为漏查权利状态、材料不全、近似商标未一并处理而引发纠纷的情况并不少见。莞促知产把商标转让的办理顺序讲清楚。",
        "一、先弄清转让的是什么",
        "商标转让是注册人将商标专用权转移给他人的行为，转让完成后，受让人成为新的权利人。它与商标许可不同：许可只是授权他人在约定范围内使用，权利主体不变；转让则是权利主体的变更。转让可以发生在企业之间，也可以发生在自然人与企业之间，但都必须按规定办理手续，私下约定不能替代官方登记。",
        "二、第一步：核查商标权利状态",
        "交易前先做尽调：商标是否有效、是否处于续展或争议程序；核定使用的类别和项目是否覆盖受让方的实际业务；是否存在质押、查封、冻结等权利负担；是否存在与他人近似的在先商标；转让人名下是否还有近似商标需要一并处理。权利状态不清，谈得再好的价格也可能落空。",
        "三、第二步：签好转让协议",
        "协议应写明商标注册号、类别、图样、转让范围、价款与支付方式、双方权利义务、权利瑕疵担保、违约责任以及配合办理手续的义务。特别要约定转让人配合签署文件、提供材料的具体责任，避免后续出现拖延。涉及共有商标的，还需要共有人一致同意。",
        "四、第三步：提交申请与审查",
        "转让申请通常由双方共同提出，需提交转让申请书、受让方主体资格材料、商标注册证明以及委托手续等文件。受理后会进入审查环节，审查通过后予以核准并公告，受让人自公告之日起享有商标专用权。期间如收到补正通知，应按规定及时答复。",
        "五、近似商标要一并处理",
        "商标制度强调避免混淆。如果转让人在相同或类似商品上还注册有与转让商标近似的商标，通常会被要求一并转让。这也是为什么尽调阶段要把转让人名下的相关商标一并梳理，而不是只看待交易的那件。对企业来说，把关联商标一起纳入交易，反而能拿到更完整的保护。",
        "六、几个容易踩的坑",
        "一是只看商标名称不看核定项目，买回来发现业务用不上；二是忽略商标是否已经许可给第三方，导致权利受限；三是只看价格不看是否存在撤销、无效等程序；四是认为付款后就万事大吉，没有跟进核准公告。把这些问题在协议和办理环节处理清楚，交易才安稳。",
        "七、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业核查商标权利状态、梳理转让材料、把控协议与申报环节，并对交易后的类别补充、规范使用与监测提出建议，让商标真正成为可用的品牌资产。",
        "写在最后",
        "商标转让的核心是“查清楚、写明白、办到位”。权利状态、协议条款和官方手续缺一不可。有商标交易需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n48.html": [
        "有些企业突然收到通知，才知道自己注册多年的商标被人提出了撤销申请。对方理由是这件商标连续不使用，企业一时拿不出像样的使用证据，答辩非常被动。商标不使用可能面临被撤销的风险，这不是危言耸听，而是日常管理中容易被忽略的环节。莞促知产讲清应对顺序。",
        "一、先理解这类撤销是怎么回事",
        "商标的价值在于使用。若注册商标没有正当理由长期不使用，任何人都可以按规定提出撤销申请。这类程序通常被称为“撤三”。注册人需要在规定期限内提交使用证据，或说明不使用的正当理由。能否保住商标，关键看证据是否真实、充分、能对应到指定商品和服务。",
        "二、第一步：核对通知涉及的范围",
        "收到通知后先看清几件事：被申请撤销的是哪件商标、涉及哪些核定项目、答辩期限到什么时候、对方提交了哪些材料。有时申请只针对部分项目，并非整件商标，答辩策略会因此不同。把范围和时间核对准确，再安排后续工作。",
        "三、第二步：盘点使用证据",
        "有效的使用证据通常要能体现四个要素：商标标识、使用的商品或服务、使用时间、使用主体。常见的材料包括带有商标的产品包装与实物照片、销售合同与票据、平台店铺页面与订单记录、广告宣传物料、展会资料等。证据之间要能相互印证，形成连续使用的链条，而不是零散几张图片。",
        "四、第三步：组织答辩材料",
        "按通知要求整理证据目录和说明，逐项对应核定使用的商品或服务。如果只在部分项目上使用，要如实说明，并考虑是否需要就未使用项目作出取舍。答辩材料应逻辑清楚、标注明确，让审查人员能快速看到商标在实际经营中的使用情况。",
        "五、没有充分证据怎么办",
        "如果确实使用不足，不要临时制作不实材料。可以如实说明情况、提供存在正当理由的证明，并评估商标是否还有保留价值。必要时可考虑通过补充布局、重新申请等方式重建保护。诚实应对，往往比勉强凑证据更稳妥。",
        "六、平时怎么预防",
        "把证据留存做成习惯：每次印刷包装、发布广告、参加展会、签订销售合同时，留存带商标的样品、合同、票据和照片，并按年份归档。对多类别注册的商标，要确认每个核定项目都有对应的使用材料。定期盘点，比收到通知再找材料从容得多。",
        "七、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助分析撤销理由、梳理证据清单、组织答辩材料，并帮助企业建立商标使用证据的留存机制，把品牌资产管理纳入日常经营。",
        "写在最后",
        "商标撤三的应对功夫在平时。证据链完整、答辩及时，商标就能稳稳留住。遇到撤销通知的企业，欢迎与莞促知产交流，由专业顾问结合商标使用情况提供初步评估。",
    ],
    "news/n49.html": [
        "不少企业有了技术想法，第一反应是赶紧提交申请，生怕被别人抢先。但在提交之前，还有一件更有价值的事：先搞清楚这项技术在现有方案中处于什么位置。专利检索就是回答这个问题的工具，它能帮企业判断要不要申请、怎么申请。莞促知产把检索要点讲清楚。",
        "一、检索能解决什么问题",
        "专利检索的核心作用有三点：一是了解现有技术，判断技术方案是否具备新颖性与创造性；二是发现相近的已有专利，避免重复投入或落入他人权利范围；三是为权利要求的撰写提供参考，帮助把保护范围界定得更稳。检索做得扎实，申请的成功率和权利质量都会更高。",
        "二、什么时候做检索",
        "最佳时机是在技术方案公开之前。产品发布、展会展示、论文发表、招投标材料外传，都可能构成公开，进而影响后续申请。另一个重要节点是在研发立项或投入量产之前——先看看是否已有相同或相近方案，可以避免把资源投进没有保护空间的方向。",
        "三、提取检索要素",
        "检索前先把技术方案拆解：要解决什么问题、关键结构或步骤是什么、使用了哪些材料或参数、带来什么技术效果。同时列出可能的同义表述、上下位概念与行业术语。要素提取越准确，检索结果越有参考价值；只拿一个宽泛的产品名称去搜，往往找不到真正相关的文件。",
        "四、选择渠道并执行检索",
        "可以利用国家知识产权局的公开检索系统，也可以结合行业数据库、专利分类体系进行检索。检索时先做初步查询，再根据结果调整关键词与分类号，逐步缩小范围。对核心技术方案，建议分几轮检索：先查高度相关文献，再查相近技术领域的方案，最后关注同申请人的系列申请。",
        "五、如何读懂对比文件",
        "找到相似文件不等于不能申请。要逐项比对：对方是否公开了全部技术特征、区别在哪里、这些区别是否带来技术效果。如果区别明显且有有益效果，仍可能有申请空间；如果差别只是简单替换，则需要重新评估。判断需要结合技术背景，不能只看标题或摘要。",
        "六、把检索结果用在申请上",
        "检索结论应反馈到申请策略：调整技术方案的侧重点、突出真正的创新点、合理确定发明或实用新型的类型，并据此撰写权利要求。对于风险较高的方案，也可以考虑先做改进再申请。检索不是流程上的装饰，而是决定申请质量的前置工作。",
        "七、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业梳理检索要素、开展专利检索与对比分析、解读检索结果，并给出申请类型与保护范围的建议，帮助东莞企业把研发成果保护在起步阶段。",
        "写在最后",
        "专利申请之前先做检索，花的是小功夫，省的是大成本。有技术想法或准备提交申请的企业，欢迎与莞促知产交流。",
    ],
    "news/n50.html": [
        "专利拿到了，并不代表永远稳固。企业可能在维权时遇到对方提出无效宣告，也可能想通过程序挑战一项妨碍自己经营的专利。无效宣告看起来专业门槛高，但其实有清晰的推进顺序。莞促知产讲清流程和应对思路。",
        "一、先弄清无效宣告是什么",
        "无效宣告是针对已经授权的专利，认为其不符合授权条件而启动的程序。请求由当事人向国家主管部门提出，经审查作出决定。专利被宣告无效后，专利权视为自始不存在，但对已经执行的判决、已履行的许可合同等通常设有例外安排。它是专利争议中常见的一项程序。",
        "二、常见的无效理由",
        "常见思路包括：技术方案不具备新颖性或创造性；说明书公开不充分；权利要求不清楚、得不到说明书支持或者超出原始记载；外观设计与已有设计相同或近似等。理由必须结合具体专利文件和证据来提，笼统地说“专利不该授权”很难成立。",
        "三、请求方要准备什么",
        "先取得目标专利的公告文本，逐项审查权利要求，再围绕选定理由收集证据——可以是专利文献、产品资料、公开出版物、销售记录等。证据要能证明申请日之前的相关事实，并形成完整的论证链条。请求书的理由组织是否清楚，直接影响审查效率。",
        "四、专利权人怎么应对",
        "收到无效宣告请求后，先核对请求理由与证据是否成立，再评估专利文件的稳定程度。企业可以在规定期限内提交答辩意见和反证，必要时对权利要求作修改。应对的关键是围绕争议焦点逐项回应，而不是泛泛陈述专利的价值。",
        "五、与侵权纠纷如何衔接",
        "在侵权诉讼或投诉中，被诉方提出无效宣告是常见策略。此时要同时考虑两条线的节奏：无效程序的结论可能影响侵权案件的事实基础，但侵权程序并不当然中止。企业应提前准备证据、统一陈述口径，并评估是否需要申请中止或调整诉讼策略。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助分析无效理由、整理证据材料、组织答辩意见，并在专利稳定性评估、侵权纠纷应对与程序衔接方面提供专业支持，帮助企业把争议处理与专利布局放在同一张图上。",
        "写在最后",
        "专利无效宣告看似复杂，本质是理由与证据的对抗。无论是提出请求还是应对挑战，都要把工作做在期限之前。有相关需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n51.html": [
        "企业把商标授权给经销商、合作方或代工厂使用时，常常认为签一份合同就够了。合同当然重要，但商标许可还有备案、质量监督、范围控制等一系列后续动作。忽略这些环节，轻则出现使用混乱，重则影响权利稳定。莞促知产把许可备案的要点讲清楚。",
        "一、先分清许可与转让",
        "许可是商标权人允许他人在约定范围内使用商标，权利主体仍然是注册人；转让则是权利主体变更。许可可以是排他许可、独占许可或普通许可，不同方式决定权利人自己能否继续使用、能否再许可他人。企业应根据合作模式选择合适的方式，而不是笼统写一句“授权使用”。",
        "二、备案有什么作用",
        "备案不是许可合同生效的前提，但好处很实际：一是让商标登记记录与实际使用状态一致，便于对外表明权利关系；二是有助于对抗善意第三人；三是在后续维权、融资或交易时，许可关系更清晰。对企业而言，备案是把授权纳入规范管理的一步。",
        "三、合同要写清楚什么",
        "许可合同应明确许可方式、使用的商品或服务范围、地域范围、期限、使用费及支付方式、标识使用规范、质量监督安排、商标标识的提供方式、侵权责任承担以及合同解除后的处理。尤其要写清超出范围使用的后果，避免合作结束后对方仍在继续使用。",
        "四、办理流程怎么走",
        "通常由许可人与被许可人共同办理，准备许可合同、商标注册证明、双方主体资格材料及委托手续，向商标主管部门提交备案申请。审查通过后完成备案。合同中的商标信息、主体名称应与登记记录一致；如名称已变更，先办理变更再备案更顺畅。",
        "五、备案之后还要管什么",
        "权利人对被许可人的商品质量负责，应监督其在核定范围内规范使用商标，避免擅自改变图样、超范围使用或做出损害品牌声誉的行为。建议建立定期检查机制，留存样品与沟通记录。合同期满或提前解除时，要及时办理相关手续并通知对方停止使用。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业判断许可方式、规范合同条款、准备备案材料，并对备案后的质量管理与风险防控提出建议。对同时涉及多类别、多主体的企业，也可协助梳理整体授权体系。",
        "写在最后",
        "商标许可不是一签了之。选对方式、写好合同、办妥备案、管住使用，授权才能成为生意的助力而不是隐患。有商标许可需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n44.html": [
        "商标续展这件事，平时很少被想起，真到需要时却容易手忙脚乱。有的企业忙着换包装、扩渠道，把续展节点错过了；有的企业提交申请后才发现主体名称与登记信息不一致，来回补正。商标是有期限的权利，想继续用下去，就要按规定办理续展。莞促知产把办理顺序和常见注意点讲清楚。",
        "一、先弄清续展是什么",
        "商标注册成功后，专用权有法定的有效期限。期限届满前，注册人可以按程序申请续展，经核准后继续享有商标专用权。续展不是重新申请一件新商标，而是延长原有注册的权利期限，因此通常与原注册号、原核定类别和项目直接对应。企业应把续展视为品牌资产管理中的固定动作，而不是临时补救。",
        "二、第一步：提前核对权利状态",
        "办理前先做一次核对：商标注册证上的主体名称、地址是否与当前营业执照一致；核定使用的类别和项目是否覆盖现在实际经营的业务；是否存在地址变更、名义变更尚未登记的情况；是否收到过异议、无效或撤销相关通知。信息不一致会影响续展受理，类别项目不足则意味着某些实际使用并未被覆盖，可以借续展契机一并规划补充注册。",
        "三、第二步：准备申请材料",
        "通常需要提交续展注册申请书、申请人身份证明材料；委托代理机构办理的，还需提供代理委托书。申请信息要与商标局登记记录保持一致，尤其是注册人名称和地址。如果企业名称已经变更但商标记录未同步，应先办理变更手续，再办续展，避免申请被要求补正。",
        "四、第三步：提交与审查",
        "材料准备齐全后，按规定渠道提交申请。受理后会进入审查环节，审查通过后予以核准并公告，企业取得续展证明。实务中要留意通知信息，收到补正要求时按要求及时修改。把主体信息、类别项目和送达方式提前核对好，通常能减少来回修改，让续展顺利落地。",
        "五、常见的退回与补正原因",
        "比较常见的情况有：申请书填写的注册信息与登记记录不一致；主体名称变更后未先办变更；委托手续不完整；遗漏需一并办理的类别；联系方式失效导致通知收不到。这些问题大多源于前期核对不细，而不是续展本身复杂。按清单逐项对照，基本都能避开。",
        "六、续展之后还要做什么",
        "拿到续展证明，建议与商标注册证一并归档，并在品牌台账中更新权利期限。同时留存实际使用证据，如带有商标的产品包装、销售凭证、广告宣传材料，这些材料在日后应对撤销或侵权争议时很有价值。对业务已经扩展的企业，还可以借机评估关联类别、防御类别是否需要补充布局。",
        "七、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业梳理商标权利状态、核对主体与类别信息、准备续展材料，并在商标变更、补充注册、监测与维权等方面提供持续支持。对企业名下多件商标的情况，也可以建立统一台账，把续展节点管理起来。",
        "写在最后",
        "商标续展的关键是提前核对、按序办理、留好凭证。品牌做起来不容易，别让权利期限成为被忽略的缺口。有续展或商标管理需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n45.html": [
        "企业花精力研发出来的技术，投放市场后发现别人也在生产类似产品，甚至卖得比自己还快。这时候最怕两种反应：一是凭感觉认定对方侵权，匆忙投诉；二是觉得维权太麻烦，干脆不了了之。专利维权有它的判断逻辑和推进顺序。莞促知产按流程讲清楚，帮企业把第一步走对。",
        "一、第一步：核查自己的权利是否稳固",
        "维权之前先向内看：专利是否有效、年费是否按规定缴纳、权利状态有没有终止或质押等异常；更关键的是看权利要求的保护范围是否清楚、是否经得起无效宣告的检验。如果专利本身稳定性不足，贸然发起投诉或诉讼，反而可能被对方反制。把权利底牌摸清，是维权的基本功。",
        "二、第二步：做侵权比对",
        "判断他人产品是否落入保护范围，要把被诉产品与专利权利要求逐项比对。发明和实用新型通常看技术方案是否覆盖了权利要求的全部技术特征；外观设计则看整体视觉效果是否近似。比对时要针对具体产品、具体型号，而不是凭宣传图或口头描述下结论。技术细节复杂的，可借助专业人员出具比对意见。",
        "三、第三步：把证据固定下来",
        "专利维权的证据通常包括被诉产品实物、购买凭证、网页与店铺页面、宣传资料、生产与销售规模线索等。线上销售建议完整保存链接、页面和交易记录，必要时通过可信方式保全；线下购买要注意过程记录和实物封存。证据固定越及时、越完整，后面的协商、投诉与诉讼越有支撑。",
        "四、第四步：选择维权路径",
        "常见选择包括：与对方协商许可或停止侵权；向电商平台提交专利侵权投诉，要求下架相关链接；向管理专利工作的部门请求行政处理；向人民法院提起侵权诉讼，主张停止侵权与赔偿。几条路径可以组合使用，例如先平台投诉止损，再通过行政或诉讼解决赔偿问题。选哪条，要看证据强度、对方规模和企业目标。",
        "五、留意对方可能的抗辩",
        "被诉方常见主张包括：技术属于现有技术、自己享有先用权、产品具有合法来源、与专利技术方案并不相同，或者对专利提出无效宣告。企业应在行动前预判这些抗辩方向，准备好相应材料。提前做过专利检索与无效风险评估的产品，应对起来会从容许多。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业核查专利权利状态、开展侵权比对分析、整理证据清单、制定维权路径，并在专利无效应对、行政处理与诉讼衔接等环节提供专业支持。对尚未建立保护体系的企业，也会同步给出专利布局与监测建议。",
        "写在最后",
        "专利维权的顺序是：先核查权利，再做比对，然后固定证据，最后选择路径。把这几步做扎实，维权才有胜算。发现疑似侵权行为的企业，欢迎与莞促知产交流，由专业顾问结合技术方案和证据情况提供初步评估。",
    ],
    "news/n46.html": [
        "外观专利看起来门槛不高，实际提交的图片五花八门：有的背景杂乱、有的角度缺失、有的把商标和文字一起拍进图里。结果不是补正，就是授权后保护范围模糊，别人稍作改动就绕开了。外观专利保护的是产品外形，图片就是权利边界本身。莞促知产讲清图片和材料的准备要点。",
        "一、先明确外观专利保护什么",
        "外观设计保护的是产品的形状、图案、色彩或者其结合所作出的富有美感并适于工业应用的新设计。它不保护产品的功能、技术效果，也不保护品牌名称。因此申请前应确认：真正想保护的是产品外形，还是技术方案或品牌标识。三者对应的申请路径不同，选错方向会浪费时间和预算。",
        "二、视图要成体系，不能只给一个角度",
        "申请通常需要提交能够清楚显示设计要点的成套视图，一般包括正、背、左、右、顶、底等角度的视图以及立体图。哪些角度必须提交，取决于产品类型和设计要点所在。如果设计要点集中在某一面，就要保证该面清晰完整；如果产品是立体造型，各视图之间要相互对应、前后一致。缺角度或视图相互矛盾，是常见的补正原因。",
        "三、拍摄与绘制的规范要求",
        "图片应清晰、背景干净、光线均匀，避免阴影、反光和透视变形；产品边缘轮廓要完整，不要被道具遮挡。图中不宜出现与外观无关的商标、文字、水印或价格标签，除非这些元素本身就是设计要点并已说明。提交彩色图片的，色彩要真实稳定；不要求保护颜色的，应按规定提交相应图样。缩放比例也要合适，缩小后仍能看清设计细节。",
        "四、设计要点与简要说明怎么写",
        "简要说明用于解释图片、指明设计要点，并说明是否存在色彩保护、是否请求保护某一局部等事项。写法要客观克制，与图片显示的内容一致，不要用宣传性语言描述产品效果。设计要点应当指向具体的形状或图案特征，而不是笼统写“造型美观”。一份清楚的简要说明，能帮助审查员和后续实施方准确理解保护范围。",
        "五、提交前的自查清单",
        "逐项核对：视图是否覆盖必要角度；各视图是否一致；图片是否清晰、背景是否干净；是否带入无关标识；简要说明与图片是否对应；申请人信息是否与证照一致；委托手续是否完整。涉及成套产品的，还要确认是否应作为一件申请提出。把这些细节做好，申请过程会顺畅很多。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业判断产品是否适合申请外观专利、梳理需要提交的角度、规范图片与简要说明的表述，并在专利检索、申请提交和后续维权环节提供专业支持。对同时涉及结构创新与外形设计的产品，我们会从发明、实用新型与外观组合保护的角度给出建议。",
        "写在最后",
        "外观专利的图片不是随便拍几张就能用，它直接决定保护范围是否清楚。提前按规范准备，授权后的权利才扎实。有外观专利申请需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n41.html": [
        "在电商平台上看到自家商标被人用在相似商品上，或在线下门店发现包装、店招“长得几乎一样”，很多企业的第一反应是生气，第二反应是不知道该从哪一步开始。商标维权不是发一封律师函就结束，而是一套从判断、取证到路径选择的工作。莞促知产把常见流程讲清楚，帮企业少走弯路。",
        "一、先判断：这是不是商标意义上的侵权",
        "发现相似标识，先别急着下结论。判断通常看几件事：对方使用的标识与你的注册商标是否相同或近似；使用的商品或服务是否相同或类似；这种使用是不是作为商标来识别商品来源；会不会让相关公众产生混淆。此外还要留意对方是否提出在先使用、正当使用等抗辩。把这几项逐一对照，才能确定值不值得投入维权资源。",
        "二、第一步：把证据固定下来",
        "维权的基础是证据。网页、店铺链接、商品页面、宣传物料、交易记录、发货单、票据，都应系统保存。线上侵权建议对页面完整截图并记录访问路径，必要时通过可信方式保全，避免对方下架后无据可查。线下发现侵权商品，应注意购买过程与实物封存，保留销售凭证。证据越完整，后面的投诉、答辩和索赔越有底气。",
        "三、第二步：看清自己的权利底牌",
        "维权前先核对商标注册证：核定使用的类别和项目是什么、商标图样是否与实际使用一致、登记的主体名称与地址是否有变更、续展是否办理。权利状态有瑕疵，会直接影响案件走向。如果企业实际使用的标识与注册图样差别较大，还要评估该标识本身的保护力度。",
        "四、第三步：选择适合的维权路径",
        "常见路径有几条：与对方协商，要求停止使用并赔偿；向市场监督管理部门投诉，借助行政力量查处；向电商平台提交知识产权投诉，要求下架链接；向人民法院提起侵权诉讼，主张停止侵权与赔偿。几条路径并不互斥，实务中经常是平台下架、行政投诉与民事诉讼相互衔接。选哪条，取决于侵权规模、证据强度、对方态度和企业目标。",
        "五、第四步：行政投诉与诉讼怎么衔接",
        "行政投诉的优势是处理节奏较快，适合制止正在发生的侵权行为；诉讼的优势在于可以主张赔偿、形成具有执行力的结果。需要注意，行政程序中形成的调查材料、询问笔录、查处决定，往往可以成为后续诉讼的重要证据。企业若计划两条路一起走，应提前统一事实陈述与证据口径，避免前后不一致。",
        "六、企业容易忽略的几个问题",
        "其一，只盯着仿冒成品，忽略生产源头与销售渠道，治标不治本。其二，把维权当成一次性行动，没有把监测做成常态，过一段时间又出现新链接。其三，索赔主张缺乏依据，没有提前整理销售数据、许可费、维权支出等材料。其四，忽视对方可能提出的合法来源抗辩，导致策略被动。这些问题在起诉之前就应该想清楚。",
        "七、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业核查商标权利状态、分析侵权线索、整理证据清单、制定维权路径，并在商标监测、行政投诉、异议无效与侵权应对等环节提供专业支持。对尚未完成布局的企业，也会同步给出补充注册与类别完善的建议，把维权和布局放在一张图上考虑。",
        "写在最后",
        "商标维权的顺序很重要：先判断是否构成侵权，再把证据固定好，然后核对自身权利，最后选择路径。顺序对了，投入才不会白费。如果发现市场上存在仿冒线索，欢迎与莞促知产交流，由专业顾问结合具体情况提供初步评估。",
    ],
    "news/n42.html": [
        "软件写完、产品上线，很多科技企业第一件事是申请软著。有人觉得它只是一张证书，有人直到融资、投标或发生纠纷时才发现，当初没登记会带来麻烦。软件著作权登记怎么做、材料怎么准备，看似流程简单，实际常因为源代码和文档不规范被反复补正。莞促知产把常见要点讲清楚。",
        "一、先弄清登记的是什么权利",
        "软件著作权属于著作权的一种，保护的是软件作品本身。登记是对权利归属的一种初步证明，有助于企业在融资、项目申报、软件上架、维权举证时提供权利凭证。需要区分的是，著作权自作品完成之日起产生，登记并非权利产生的前提，但登记证书在证明归属方面具有实际价值。此外，软件的思路、算法本身与代码表达是不同层面的问题，登记不替代专利保护。",
        "二、准备材料：源代码、文档与主体信息",
        "办理登记通常需要准备源代码、软件说明书或设计文档、申请人身份材料以及登记表。源代码要前后连续、逻辑完整，能体现软件的实际内容；文档要说明软件的功能、运行环境、主要模块与使用方式，与代码相互对应。以公司名义申请的，主体信息要与营业执照一致；委托办理的，还需签署委托书。材料之间的名称、版本号应保持一致。",
        "三、办理流程：从提交到领证",
        "实务中大致是：先确定软件名称、版本号与开发完成日期，再整理源代码和文档，随后通过规定渠道提交申请，受理后进入审查环节，审查通过后发放登记证书。若材料存在格式、内容或信息一致性问题，会收到补正要求，企业按要求修改后继续审查。把前期整理做细，通常能减少来回修改。",
        "四、源代码与文档最容易被退回的地方",
        "常见问题包括：源代码只截取片段、前后不连贯；代码中出现与申请主体无关的其他公司或第三方信息；文档描述过于简单，无法看出软件功能与结构；软件名称与文档标题、页面显示不一致；版本号填写随意，后续版本管理混乱。这些问题看似细节，却直接影响审查效率，也影响证书在后续使用中的说服力。",
        "五、登记之后还要做什么",
        "拿到证书不是终点。企业应建立版本管理记录，保存开发过程文档、需求说明与测试记录，形成完整的权利证据链。软件发生实质性变更、权利人名称变更或需要许可他人使用时，要按规定办理相应手续。发现他人未经许可复制、传播或销售软件时，登记证书与开发过程材料一起，才能构成有力的维权基础。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可协助企业判断软件是否需要登记、梳理材料清单、规范源代码与文档的表述、核对主体与版本信息，并在版权布局、权利管理和侵权应对方面提供专业建议。对同时涉及专利、商标与软著的产品，我们会从整体保护角度给出组合方案。",
        "写在最后",
        "软件著作权登记的关键，在于把代码、文档和主体信息整理成一套互相印证的材料。企业提前把版本与归档做规范，办理会顺畅很多。有登记或版权保护需求的科技企业，欢迎与莞促知产交流。",
    ],
    "news/n43.html": [
        "东莞企业做外贸、跨境电商或在海外设点，常常先把货发出去、店铺开起来，才想起商标还没在当地注册。等到产品卖顺了，却发现品牌名已被他人抢注，改包装、换店名、谈回购，代价往往远高于当初注册的成本。海外商标到底怎么布局，莞促知产把常见路径和判断思路讲清楚。",
        "一、国内注册不等于海外受保护",
        "商标权具有地域性。在中国核准注册的商标，并不会自动在境外产生权利。企业要在某个国家或地区获得商标保护，通常需要按照当地制度提出申请并取得注册。即使通过电商平台销售，平台处理侵权投诉时往往也要求提供对应国家或地区的权利证明。这一点是出海企业最容易踩的坑。",
        "二、常见路径：单一国家、马德里体系与地区注册",
        "第一条路径是单一国家申请，直接向目标国家的商标主管机构提交，适合目标市场明确、数量不多的企业。第二条是通过马德里体系办理国际注册，以基础注册或申请为前提，指定多个成员国，便于后续统一管理。第三条是地区性注册，在部分区域通过一次申请获得多个成员国的保护。三种路径在前期成本、后续管理、指定范围上各有特点，需要结合企业市场计划选择。",
        "三、目标市场怎么选",
        "不要凭感觉列国家。建议按业务实际来排：先看货物主要销往哪些国家，再看生产、仓储、展会和电商站点设在哪些地方，接着考虑供应链与代理商所在区域，最后预留未来一两年可能开拓的市场。核心市场优先完成注册，再逐步扩展。对贴牌加工企业，还要确认品牌归属与委托方安排，避免替他人做了嫁衣。",
        "四、注册前要做的功课",
        "确定目标市场后，先做当地近似查询，判断拟用标识是否与在先权利冲突；再核对商品或服务项目的表述，不同国家分类习惯与译文要求存在差异，翻译不准确可能影响保护范围；同时确认申请主体信息、委托书等文件要求。商标图样、文字语种、音译与意译方案最好一并规划，避免进入市场后发现当地不能使用。",
        "五、东莞企业常见的三个误区",
        "一是先卖后注，以为销量起来再补注册也来得及，结果被抢注后被动谈判。二是只注册中文或只注册英文，忽略当地消费者实际使用的称呼和拼写方式。三是注册后不管续展和使用证据，权利形同虚设。海外商标不是一次性动作，而是需要随市场变化持续维护的资产。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，是莞促集团旗下专注知识产权与科技申报的机构。我们可协助企业梳理目标市场优先级、比较不同注册路径、开展前期查询与材料准备，并在国内商标布局、马德里国际注册后续管理、海外侵权应对等环节提供专业支持，让国内与海外的品牌保护衔接起来。",
        "写在最后",
        "出海之前，先把商标的地域边界画清楚：市场到哪里，保护就先跟到哪里。路径没有绝对优劣，关键是匹配企业自身的销售计划与预算。有海外商标布局需求的企业，欢迎与莞促知产交流。",
    ],
    "news/n40.html": [
        "最近，酱香白酒市场上的“创始王”品牌受到关注。围绕它的话题，常被简化成“谁才是正宗”的争论。但如果把镜头拉近，这场持续多年的争议真正涉及的，是两件容易被混为一谈的事：历史能不能讲，商标能不能用。对做品牌的企业来说，这条边界比单纯的输赢更值得研究。",
        "一、品牌故事：从荣太和烧房到创始王",
        "公开史料记载，清光绪五年（1879年），茅台镇人王立夫（字泽履）与石荣霄、孙全太在杨柳湾合股开办“荣太和烧房”，后因股东变更更名为“荣和烧房”，所产酒被称为“荣和茅酒”，也就是后来俗称的“王茅”的由来。民国四年（1915年），荣和烧房与成义烧房选送的酒以“茅台造酒公司”名义参加巴拿马万国博览会并获奖。",
        "二十世纪五十年代初，国家陆续收购荣和烧房等三家烧房，组建国营企业，“王茅”商标随之进入国营酒厂体系，王家后人不再使用该标识。此后，王家第五代传人王宗德在政策放开后恢复传统酿造，技艺在家族内部延续。到第七代传人王诗琳，注册成立贵州创始王茅酿酒（集团）有限公司，推出“创始王”品牌——按品牌方的解释，三个字指向“王茅的创始人”。",
        "二、纷争焦点：一句话引发的诉讼",
        "争议并非始于酒本身，而是始于表述。王家后人在宣传中讲述家族与荣和烧房的渊源，使用“茅台酒创始人之一”“茅酒起源”等说法。据公开信息，贵州茅台方面认为这类表述构成虚假宣传与不正当竞争并提起诉讼；贵州省高级人民法院作出（2022）黔民终564号终审判决，认定王立夫（字泽履）是“荣和烧房”创立人、茅台酒创始人之一，并认为有史料支撑的相关历史陈述不构成虚假宣传或不正当竞争，撤销一审判决、驳回诉讼请求。",
        "这里需要看清判决的准确含义。它解决的是“历史表述是否虚假、是否构成不正当竞争”的问题，并没有重新分配“王茅”“茅台”等注册商标的权属，也没有给任何一方随意使用他人注册商标的许可。网络上把它解读成“夺回商标”“品牌归谁”，实际上超出了裁判本身的范围。",
        "三、莞促知产分析：商标专用权与历史叙事权是两条线",
        "在莞促知产看来，这个案件最有价值的提示，是把两条边界画清楚了。第一条线是商标专用权。注册商标用于识别商品来源，权利人依法享有排他使用的权利；他人把相同或近似标识用在相同或类似商品上，突出使用、攀附商誉、容易导致混淆的，就可能落入商标侵权或不正当竞争的争议范围。",
        "第二条线是客观叙事权。历史不属于某一家企业的私有资产。家族后人依据族谱、地方志、档案资料，平实地讲述先辈创业与工艺传承，属于对客观事实的叙述。这类表述是否正当，关键看有没有事实依据、表达方式是否克制、是否借历史之名指向商品来源。判决确认的是这一叙述空间，而不是商业标识的共用空间。",
        "四、企业最容易踩的三条线",
        "第一条线，是把历史称谓写成商品名称。讲“祖上做过什么”，与把这段历史直接做成酒名、店招、包装主视觉，是性质不同的两种使用。一旦历史称谓被当作识别商品来源的标记，就从叙述滑向了商标性使用。",
        "第二条线，是表述从客观变成攀附。有史料支撑的“创始人之一”是事实陈述；如果把同一句话放进与知名品牌的对比广告，再配上近似包装、暗示授权或联名，表达的性质就变了。判断时看的不是孤立的一句话，而是它所在的整体语境。",
        "第三条线，是以为赢了名誉官司就拿到了商标使用权。诉讼中确认历史事实，与能否注册、使用某个商标，属于不同程序、不同审查标准。企业若要使用特定标识，仍要走近似查询、注册申请、异议与无效等确权路径。",
        "五、给企业的实操建议",
        "先做确权，再做传播。品牌名确定之前，先做近似检索，判断与在先商标的冲突风险；核心类别、关联类别与防御类别一并规划，别等宣传做大了才发现名字用不了。",
        "给历史表达做一次合规体检。把官网、包装、短视频脚本、直播话术里的历史表述逐条过一遍：有没有史料支撑、有没有绝对化用语、有没有让人误以为与某个品牌存在授权或关联。留存史料出处，比事后解释更有说服力。",
        "发现争议要及时固定证据。宣传物料的发布时间、修改记录、销售与传播数据、对方的沟通函件，都应系统留存。面对异议、无效宣告或侵权主张，证据链完整才有答辩与谈判的基础。",
        "把商标管理做成长期机制。注册成功不等于一劳永逸，续展、实际使用证据留存、近似商标监测、及时异议，都是守住品牌资产的日常动作。",
        "写在最后",
        "创始王事件提醒我们：尊重历史事实与尊重注册商标秩序并不矛盾。企业可以骄傲地讲清自己从哪里来，但要把“讲历史”和“用商标”分开。莞促知产扎根东莞松山湖，围绕商标注册、近似查询、异议无效、品牌布局与维权提供专业服务，欢迎有品牌确权需求的企业与我们交流。",
    ],
    "news/n37.html": [
        "在东莞申请专利，很多企业不是输在技术不够好，而是栽在材料准备上：技术交底写得笼统、附图不清楚、申请人信息对不上，来回补正耽误不少时间。材料是专利申请的地基，地基打不牢，后面写得再漂亮也稳不住。莞促知产就把东莞专利申请需要准备的材料和常见要点讲清楚。",
        "一、先确定申请主体与发明人信息",
        "专利申请要写明申请人是谁。以公司名义申请的，准备营业执照信息；以个人名义申请的，提供身份信息。同时要列明发明人——即对技术方案作出创造性贡献的实际人员。申请人可以不是发明人，两者不要混为一谈；姓名、地址等信息要与证照一致，避免形式审查时被要求补正。",
        "二、技术交底书：最关键的一份材料",
        "技术交底书是代理人撰写申请文件的基础。要写清要解决的技术问题、采用的技术方案以及带来的有益效果，并配合附图或实验数据说明。交底越具体，代理人越能准确把握发明点，权利要求也写得越准。只写一句“提升了效率”，往往支撑不起一份有保护力的申请。",
        "三、按专利类型准备对应材料",
        "发明专利侧重技术方案本身，需要充分公开技术细节并说明创造性；实用新型专利保护产品的形状、构造及其结合，要提供能体现结构特征的附图；外观设计专利保护产品外形，需提交清晰的外观图片或照片，必要时说明设计要点。不同类型要求不同，准备前先明确要申请哪一种。",
        "四、附图与图纸要求",
        "涉及结构或外观的申请，附图直接决定保护范围是否清楚。图纸要线条清晰、标记规范、各视图一致，避免出现模糊、涂改或前后矛盾的情况。外观设计图片还要注意背景干净、角度完整，让审查员和实施方都能准确理解设计要点。",
        "五、委托代理的授权材料",
        "委托专利代理机构办理的，需要签署代理委托书，明确委托事项与权限。同时建议与代理机构签订保密协议，对技术资料、交底文件做好保密约定。东莞企业在委托前，可核验机构是否具备合法执业资质。",
        "六、提交前的自查清单",
        "提交前逐项核对：申请人信息是否与证照一致、发明人是否列全、技术交底是否写透、附图是否清晰规范、委托书是否签署完整。企业也可以先做一次专利检索，判断技术方案是否具备新颖性，避免盲目提交。把这些基础工作做扎实，审查流程会顺畅很多。",
        "写在最后",
        "东莞专利申请的材料准备，核心是把技术讲清楚、把信息填准确、把附图做规范。前期多花一点功夫，后面少很多返工。莞促知产扎根东莞松山湖，为企业提供专利检索、技术交底指导、申请撰写与审查答复等专业服务，欢迎与我们交流。",
    ],
    "news/n38.html": [
        "东莞企业在办专利申请时，经常听到“预审”这个词：有人说东莞专利申请走预审能加快审查，有人说要先备案才能用。到底东莞专利申请的预审怎么办、企业怎么才能用上？莞促知产按办事指南的思路，把备案和申请两个环节讲清楚，帮企业判断自己适不适合走这条通道。",
        "一、什么是东莞专利申请预审",
        "专利预审是知识产权保护中心为备案主体提供的前置审查服务。企业通过保护中心提交专利申请，保护中心对符合要求的申请进行预审，预审通过后，申请人再向国家知识产权局正式提交，可以缩短东莞专利申请的审查周期。预审服务本身通常不收取费用，对符合条件的企业是一项实实在在的便利。",
        "二、先判断企业是否符合备案条件",
        "要使用东莞的预审服务，企业一般需要先完成备案。备案通常要求登记注册地在东莞、属于保护中心服务的产业领域，并具备一定的知识产权管理基础。东莞保护中心的服务领域和具体备案条件以当期公布的规定为准，企业申请前应先对照官方要求自查。",
        "三、备案大致要走哪些环节",
        "从实务看，东莞专利申请预审的备案一般包括：在保护中心指定平台注册用户、提交备案申请表及营业执照等材料、由保护中心审核、审核通过后纳入备案主体名单。材料要真实完整，产业领域、主营业务等信息要如实填报。备案通过后，还要注意按要求参加年审或信息更新，保持备案资格有效。",
        "四、预审申请怎么提交",
        "成为备案主体后，企业通过保护中心的专利预审系统提交申请材料。保护中心对申请文件、技术领域、发明人信息等进行预审，符合要求的出具相关意见，申请人据此向国家知识产权局正式提交申请。需要注意，预审只是前置环节，最终的授权仍由国知局依法审查决定。",
        "五、哪些情况不适合走预审",
        "如果企业不属于服务领域、技术方案与备案领域关联度低，或者申请文件质量不高，东莞专利申请走预审可能难以通过。此时不如按普通途径申请，先把文件质量做扎实。对技术交底不清、权利要求不规范的申请，无论走哪条通道，都容易在实质审查中遇到障碍。",
        "六、莞促知产能提供哪些帮助",
        "莞促知产扎根东莞松山湖，可以协助企业判断是否符合备案条件、准备备案材料，并在专利检索、技术交底撰写、预审申请文件准备等环节提供专业支持。对不适合预审的技术方案，也会给出更合适的申请路径建议。",
        "写在最后",
        "东莞专利预审是一项对符合条件企业很有价值的服务，但前提是要先搞清楚备案条件和办理流程。企业不妨先对照官方要求自查，再决定是否申请备案。莞促知产欢迎有需求的企业与我们交流，一起把专利布局这条路走稳。",
    ],
    "news/n39.html": [
        "东莞企业要找知识产权代理机构，打开搜索一搜，满屏都是“专业代理”“高通过率”，很难分辨谁更靠谱。代理机构的选择，直接影响申请质量、权利稳定性和后续维权效果。莞促知产站在企业视角，讲清楚选择东莞知识产权代理机构时应该看什么。",
        "一、先看资质是否正规",
        "选择代理机构，第一关是资质。专利代理机构应依法取得执业许可，商标代理机构应符合相应备案要求。企业可以通过国家主管部门的公开渠道核验机构资质，避免遇到没有资质的“二传手”。资质是底线，过不了这一关，其他承诺都不用考虑。",
        "二、看是否懂你的行业和技术",
        "知识产权服务专业性强，不同行业的技术、不同类别的商标，规则细节差异很大。好的代理机构会先听懂企业的业务——技术是什么、产品卖到哪、品牌怎么用，再谈方案。如果一上来就报价、包授权，却问不清技术背景，往往做不出贴合业务的保护方案。",
        "三、看流程是否透明",
        "很多企业抱怨“交了钱就没人管”。判断机构是否可靠，可以问清楚：受理、审查、公告、授权这些节点会不会主动同步？遇到补正或审查意见怎么处理？材料清单是不是一次讲清？流程透明的机构，让企业随时知道事情办到哪一步，合作起来更放心。",
        "四、看服务是否覆盖确权之后的环节",
        "知识产权的价值在确权之后才开始：专利能不能用于高企认定、商标能不能质押融资、遇到侵权怎么维权。只管申请、不管后续的机构，很难帮企业把权利用起来。选择时可以问问对方是否提供布局规划、风险排查、维权应对和后续管理等服务。",
        "五、看保密与诚信做得实不实",
        "知识产权服务接触的是企业最核心的技术和商业秘密。靠谱的机构会主动签订保密协议、限定资料接触范围，并且如实说明成功率、不夸大承诺。那些张口就“保证授权”“包过”的说法，反而值得警惕。",
        "六、结合本地服务与长期陪伴",
        "对东莞企业来说，选择熟悉本地产业、能够面对面沟通的机构，沟通成本更低、响应更快。企业业务会成长，知识产权需求也会变化，能长期陪伴、定期回访、把续展年费等节点管起来的机构，更值得托付。",
        "写在最后",
        "选东莞知识产权代理机构，不用看广告打得响不响，重点看资质、专业匹配度、流程透明度、服务链条、保密诚信和本地服务能力。把这几点问清楚，基本就能筛出靠谱的合作伙伴。莞促知产扎根东莞松山湖，是莞促集团旗下专注知识产权与科技申报的机构，欢迎企业前来了解与交流。",
    ],
    "news/n34.html": [
        "在东莞办商标注册，很多人第一反应是先想名字，等到真正要提交时才发现材料没备齐，来回补件耽误不少时间。材料准备看似琐碎，却直接关系到申请能不能顺利受理。莞促知产就把东莞商标注册通常需要准备的材料和常见注意点讲清楚，帮企业少走弯路。",
        "一、先确定申请主体身份材料",
        "商标注册的第一步，是明确以谁的名义申请。以公司名义申请的，需要准备营业执照复印件并加盖公章；以个体工商户名义申请的，需提供营业执照及经营者身份证明；以个人名义申请的，则需要个人身份证复印件和相应的经营范围证明。主体信息要与营业执照或身份证件完全一致，名称、地址任何一个字对不上，都可能被要求补正。",
        "二、准备商标图样",
        "商标图样是申请的核心材料。需要提供清晰、规范的标志图样，如果是文字商标，按标准字体提交；如果是图形或图文组合商标，要保证图样清晰、边界完整。指定颜色的，要提交彩色图样并说明；不指定颜色的，提交黑白图样即可。图样的清晰度直接影响后续审查与公告，建议提前处理好。",
        "三、确定商品或服务类别与项目",
        "商标注册是按类别保护的，申请时要写明使用商标的商品或服务类别及具体项目。企业应根据自身主营业务和未来发展，选准类别、选全项目。类别选择不当，会导致保护范围与业务不匹配——这一点比材料本身更值得花时间。不确定的，可先做类别梳理再提交。",
        "四、准备代理委托材料（如委托办理）",
        "委托商标代理机构办理的，需要签署代理委托书，明确委托事项与权限。自行办理的，则由申请人直接向商标局提交材料。对流程不熟悉的申请人，委托专业机构可以帮忙核对材料、规范填报，减少因形式问题被补正的情况。",
        "五、核对联系方式与送达地址",
        "申请书中的联系人、电话、地址等送达信息务必准确有效。审查过程中的补正通知、审查意见、公告信息等都要靠这些信息送达。联系方式失效或地址错误，可能错过答复期限，影响申请进程。地址发生变更的，也要及时办理变更手续。",
        "六、提交前的自查清单",
        "提交前建议逐项核对：主体身份材料是否齐全并与证照一致、商标图样是否清晰规范、类别与项目是否匹配业务、委托书是否签署完整、联系方式是否有效。把这些检查一遍，能大幅减少补件返工。东莞企业在注册前，也可以先通过专业渠道做一次近似查询，降低因冲突被驳回的风险。",
        "写在最后",
        "东莞商标注册的材料并不复杂，关键在于细致和对得上——主体信息对得上、图样规范清晰、类别匹配业务、送达信息有效。把这些基础工作做扎实，后面的审查流程会顺畅很多。莞促知产扎根东莞，为企业提供商标查询、材料核对、注册申报等专业服务，欢迎与我们交流。",
    ],
    "news/n35.html": [
        "在东莞注册商标，几乎每个企业都会遇到同一个问题：我这个商标到底该注册哪几个类别？类别选少了，保护不到位；选多了，成本又上去了。类别选择是商标注册里最考验判断力的环节之一。莞促知产结合实务经验，讲清东莞商标注册时该如何选类别。",
        "一、先弄懂：商标为什么要按类别注册",
        "商标保护不是全类别通用的，而是按商品和服务的类别划分。申请人应当在商标局公布的商品服务分类中，选择与自己业务相关的类别进行注册。也就是说，注册商标只在核定使用的类别和项目上受保护，超出这个范围，保护作用就大打折扣。理解这一点，是选类别的前提。",
        "二、以当前主营业务为核心类别",
        "选类别首先要覆盖当下正在经营的产品或服务。企业做什么、卖什么、提供什么服务，对应的类别就要优先注册。比如生产销售类企业，要覆盖产品本身的类别；提供服务类企业，要覆盖服务对应的类别。核心类别是保护的底座，不能遗漏。",
        "三、围绕业务链条补充关联类别",
        "只看当前主营业务还不够。企业的业务往往是一条链条，从生产、销售到推广、服务，涉及多个环节。莞促知产通常会建议企业沿着业务链条梳理：产品制造、销售渠道、线上平台、广告宣传、售后服务等环节，是否涉及应当保护的类别。把关联类别一并考虑，才能形成较完整的保护。",
        "四、为未来业务预留空间",
        "商标的价值随企业发展而增长。企业计划拓展的新产品、新市场、新业务方向，如果与现有品牌密切相关，可以提前在相应类别布局。等到品牌做大了才发现核心类别被他人抢注，维权和回购的成本往往远高于提前注册。预留不等于盲目多注，而是有依据地规划。",
        "五、留意容易忽视的类别",
        "有些类别常被企业忽略，比如与线上经营、广告推广、品牌管理相关的服务类别。对做电商、做连锁、做品牌授权的企业来说，这些类别与主营业务同样重要。建议在专业检索的基础上，对照企业实际的经营场景逐一排查，避免留下保护空白。",
        "六、类别选择要和近似查询结合",
        "类别确定后，还要在目标类别中做近似查询，看看拟注册标志是否与他人已注册或在先申请的商标构成冲突。类别选择和近似查询是前后衔接的两步：先选对类别，再查清风险。跳过任何一步，都可能让注册效果打了折扣。",
        "写在最后",
        "东莞商标注册选类别，本质是让商标保护范围与企业的业务版图对齐。以主营业务为核心，沿业务链条补充关联类别，为未来预留空间，再结合近似查询确认可行性——按这个思路选，保护才扎实。莞促知产扎根东莞，提供商标类别规划、近似查询与注册申报服务，欢迎与我们交流。",
    ],
    "news/n36.html": [
        "很多东莞企业在注册商标时会纠结一个问题：这个商标是用公司名义申请，还是用老板个人名义申请？看上去只是填一个申请人，实际上会影响权利的归属、使用和后续处置。莞促知产就把两种申请主体的差异讲清楚，帮企业结合实际作出选择。",
        "一、个人与公司都能申请商标注册",
        "按照商标法的规定，自然人、法人或者其他组织都可以申请注册商标。也就是说，个人名义和公司名义都是合法可行的申请方式，不存在哪种一定更好的绝对答案。关键要看哪种方式更匹配企业的实际情况和长期安排。",
        "二、公司名义申请：权利归属清晰",
        "以公司名义申请，商标权归公司所有，与企业经营和品牌使用主体一致。这样做的好处是权属清晰，便于企业进行品牌运营、授权、质押融资和资产评估；融资、尽调或上市时，知识产权归属也更经得起核查。对有规范经营和长期发展规划的企业，公司名义通常是更稳妥的选择。",
        "三、个人名义申请：灵活但要注意归属",
        "以个人名义申请，操作相对灵活，适合一些个体经营或品牌尚未完全公司化的情形。但要特别注意：商标权归个人所有，如果实际由公司使用，应当通过许可或转让等方式把使用关系约定清楚。否则企业做大后，商标却在个人名下，容易在股权变动、合作或融资时产生归属争议。",
        "四、结合经营主体和发展阶段来选",
        "选择申请主体，应从实际出发：如果业务已经由公司统一经营、品牌属于公司资产，就以公司名义申请；如果目前是个体经营、未来可能成立公司，可以先以个人名义注册，并在公司成立后及时办理转让或许可手续。无论哪种，都要让权利主体与实际使用主体保持一致。",
        "五、材料要求有所不同",
        "两种主体提交的材料不同：公司名义需提供营业执照并加盖公章；个人名义需提供身份证及相应经营证明；个体工商户则按其特定要求提供。材料的准确与完整，直接关系申请能否顺利受理，提交前要按对应主体的要求逐一核对。",
        "六、别忽略后续的许可与转让手续",
        "如果商标权人和实际使用人不是同一个主体，务必把许可或转让手续办规范：签订书面协议，明确使用范围、期限，必要时办理备案或变更登记。把这些手续做在前，能避免日后在品牌使用、维权或资产处置时出现权属扯皮。",
        "写在最后",
        "东莞商标注册用个人还是公司名义，没有标准答案，但有一个判断原则：让商标权与实际经营主体一致，让权属经得起长期使用和交易的检验。结合企业现阶段情况和未来规划来选择，必要时把许可、转让关系提前约定清楚。莞促知产扎根东莞，提供商标申请、权属规划与转让许可等专业服务，欢迎与我们交流。",
    ],
    "news/n31.html": [
        "国家知识产权局日前印发《专利和商标审查“十五五”规划》，明确了下一阶段专利和商标审查工作的目标、任务和专项工程。对企业和代理机构来说，这份规划不只是一份工作部署，更传递出一个清晰信号：审查正在从“求快”转向“求稳、求质”，申请的门槛会更加看重质量。莞促知产结合规划内容，谈谈它对企业知识产权布局的实际影响。",
        "一、规划讲了什么",
        "规划围绕专利审查、商标审查、审查业务国际合作、审查能力建设四个方面部署重点任务，并设立了新兴领域专利审查规则完善、商标审查质量提升、“人工智能+”审查等专项工程。总体思路是坚持质量第一、改革创新、服务发展、系统协同与技术赋能，推动专利和商标审查提质增效。",
        "二、信号一：审查质量优先，申请不能只求数量",
        "规划多次强调“全面提升审查质量”“提升商标审查质效”。这意味着，靠大量低质量申请占位的做法，空间会越来越小。对企业来说，与其追求申请数量，不如把每一件申请做扎实：技术交底写充分、权利要求布局合理、商标标志有显著性且经过检索。质量过硬的申请，在审查中更顺畅，权利也更稳定。",
        "三、信号二：新兴领域规则在完善，科技企业要跟上",
        "规划提出完善大数据、人工智能、基因技术等新兴领域的专利审查标准，研究人工智能辅助发明、人工智能生成发明、人工智能使用声明制度等。对从事人工智能、数据业务的东莞企业来说，这些领域的技术成果如何申请专利、如何界定发明人、使用人工智能工具是否需要声明，都值得提前关注并咨询专业意见。",
        "四、信号三：审查更智能，材料规范更重要",
        "规划部署“人工智能+”审查工程，推动多模态大模型等技术应用于审查环节。智能工具能提升检索和比对的效率，也意味着申请文件中的表述、引用和格式会更加规范地被核验。企业提交材料时，更要注意逻辑清晰、表述准确、前后一致，减少因形式问题被补正。",
        "五、信号四：支持海外布局，出海企业有政策支撑",
        "规划在审查业务国际合作方面提出，支持创新主体、经营主体提升海外专利和商标布局水平。对有出海计划的企业，这是一项利好：通过专利合作条约、马德里体系等途径进行海外布局，可以借助政策与专业服务，让权利在目标市场提前到位，避免产品出海后才发现商标被抢注、专利未覆盖。",
        "六、企业现在可以做什么",
        "面对这些变化，企业不妨做三件事：一是对现有知识产权做一次盘点，剔除与业务脱节的低质量申请，把资源集中到核心技术；二是在人工智能、数据等新兴领域，及早咨询专业机构，明确申请策略；三是把海外布局纳入出海计划，在产品进入市场前完成商标和专利的先行布局。",
        "写在最后",
        "审查规划的调整，本质上是引导创新主体把知识产权做实、做精。对愿意长期投入的企业来说，这是更有利的环境。莞促知产扎根东莞松山湖，持续跟踪专利与商标政策变化，为企业提供高质量申请、新兴领域布局与海外知识产权服务，欢迎与我们交流。",
    ],
    "news/n32.html": [
        "国家知识产权局、海关总署联合印发《关于强化知识产权协同保护的意见》，提出推动知识产权管理部门与海关在保护工作中形成合力，构建“严保护、大保护、快保护、同保护”的工作格局。这份意见与进出口企业关系密切——对东莞这样外向型经济活跃的城市，海关环节的保护是否到位，直接关系到企业的货物和品牌安全。莞促知产为你解读其中的企业关切。",
        "一、意见的核心：两个部门打通协作",
        "过去，知识产权保护和海关执法分属不同体系，信息、标准和办案资源相对分散。这次意见从信息共享、调查协助、业务支撑、重点领域保护、会商调研等方面作出部署，让知识产权管理部门与海关之间能够互相提供数据、协助调查、统一判断标准，形成全链条保护。",
        "二、对企业最直接的影响：海关备案更有价值",
        "意见明确提出，知识产权管理部门鼓励有驰名商标确认记录、作为地理标志注册的集体商标与证明商标、光伏等重点产业企业的权利人积极向海关申请知识产权备案，海关对相关备案申请依法审核，备案后结合产业政策和风险分析加强保护。",
        "换句话说，把商标、专利在海关做备案，权利人就多了一道进出口环节的防线。没有备案，海关在口岸发现疑似侵权货物时，往往难以主动采取保护措施；完成备案后，海关能够更及时地依职权对嫌疑货物进行扣留和调查。",
        "三、海关备案要准备什么",
        "企业办理知识产权海关备案，通常需要准备权利证明文件、权利人身份与联系方式、货物和包装图样、合法进出口企业情况等材料。委托专业机构办理的，顾问会协助核对材料、规范填报，减少因信息不全导致的补正。备案不是一劳永逸，权利发生变更、续展或失效时，也要及时办理变更或注销。",
        "四、发现进出口侵权，救济渠道更顺畅",
        "意见强化了调查协助：知识产权管理部门处理涉及进出口货物的商标、专利侵权案件，可请求海关协助；海关对被扣留的侵权嫌疑货物进行调查，也可请知识产权管理部门提供协助，对技术性较强的专利侵权案件，还可推荐技术调查官等专家。对企业来说，遇到进出口环节的侵权纠纷，维权时部门之间的衔接会更顺畅，举证和认定也更有依据。",
        "五、判断标准趋于统一，维权预期更稳定",
        "意见提出，海关办案遇到同种商品、类似商品、相同商标、近似商标、专利侵权等认定问题，可以征求同级知识产权管理部门意见，后者应及时出具专业意见。这意味着商标近似、专利侵权的判断不再因部门不同而口径差异过大，企业的维权结果更可预期。",
        "六、外向型企业现在该做什么",
        "建议做三件事：一是核查自有商标、专利是否已办海关备案，重点品牌优先考虑；二是建立进出口环节的侵权监测，发现疑似仿冒货物及时固定线索并向海关反映；三是把海关备案纳入知识产权台账，与续展、变更等事项同步管理。",
        "写在最后",
        "协同保护意见让知识产权保护从申请端延伸到口岸端。对做外贸、做跨境的企业，海关备案是一道成本低、作用实的保护措施。莞促知产扎根东莞松山湖，提供商标与专利申请、海关备案、侵权维权等一站式服务，欢迎有进出口业务的企业与我们交流。",
    ],
    "news/n33.html": [
        "国家知识产权局、国家数据局联合印发《关于加强知识产权数据资源开发利用的意见》，这是两部门首次就知识产权数据资源开发利用出台专门意见。与此同时，数据知识产权登记试点持续推进，全国统一登记平台也在建设之中。对手里积累着大量数据的企业来说，数据能不能确权、怎么确权、确权后有什么用，正在从概念变成现实问题。莞促知产结合政策，梳理企业关心的要点。",
        "一、两份政策分别在解决什么问题",
        "两部门意见从制度、标准、基础设施、共享开放、信息服务、企业创新六个维度作出部署，目标是让知识产权数据成为数字经济发展的基础资源。数据知识产权登记试点则解决另一头的问题：企业经过加工形成的数据集，如何通过登记获得权属公示凭证。前者打通数据流通，后者明确数据归属，两者共同构成数据资产化的基础。",
        "二、什么是数据知识产权登记",
        "数据知识产权，指的是依法依规获取、经过一定规则处理、具有实用价值的数据集合，通过登记确认数据处理者相应权益的一种制度。它不是给原始数据发证书，而是对经过创造性加工、具备独立价值的数据集予以确权。登记证书可以作为持有相应数据的初步证明，用于数据流通交易、收益分配和权益保护。",
        "三、登记大致要走哪些环节",
        "从各试点地区的实践看，数据知识产权登记一般包括登记申请、登记审查、登记公示、登记公告等环节。申请人需要提交申请人情况、数据来源、处理规则等材料，上传样例数据并签署声明承诺书，对数据来源合法性和处理过程合规性作出承诺。审核通过的申请会进行公示，公示无异议或异议不成立的，登记机构签发登记证书并公告。具体流程和要求，以所在地区登记机构的规定为准。",
        "四、登记之后有什么用",
        "登记证书的价值主要体现在几个方面：一是作为数据权属的初步证明，在合作、交易中减少权属尽调成本；二是用于数据资产入表、质押融资，帮助企业把数据资源转化为可计量的资产；三是在发生争议时作为举证材料，支撑权益保护。对科技型、平台型企业来说，这相当于给核心数据资产办了一张“身份证”。",
        "五、企业现在该怎么做",
        "首先，梳理自有数据：哪些是原始采集、哪些经过加工处理、哪些具有独立应用价值，先分清楚。其次，确认数据来源合法、处理过程可追溯，留存采集授权、清洗规则、加工记录等证据。再次，关注所在地区是否已纳入登记试点、有没有对应的申请指引，符合条件的可尽早尝试登记。涉及数据跨境的，还要同步关注相关合规要求。",
        "六、需要注意的边界",
        "数据知识产权与专利、版权、商业秘密是不同制度，不是所有数据都适合走同一条路径。技术上具备创新性的方案，可能更适合考虑专利；具有独创性的表达，可以考虑版权；不适合公开的核心数据和经营信息，商业秘密保护往往更稳妥。企业应根据数据性质选择合适的保护组合，而不是盲目跟风登记。",
        "写在最后",
        "数据正在成为企业的重要资产，而确权是资产化的第一步。随着政策推进和平台完善，尽早把数据家底盘清、把合规基础打牢的企业，会在未来的数据流通和竞争中占据主动。莞促知产扎根东莞松山湖，持续关注数据知识产权等新兴领域规则，为企业提供确权路径咨询与知识产权布局服务，欢迎与我们交流。",
    ],
    "news/n28.html": [
        "品牌注册走到一半收到驳回通知书，很多创业者会一下子慌了神，以为这个名字彻底用不了了。其实在商标审查中，驳回是很常见的一种结果，它并不意味着申请走到终点。关键在于先读懂驳回的理由，再判断下一步该怎么走。莞促知产就把驳回之后的流程和思路讲清楚。",
        "一、先分清是全部驳回还是部分驳回",
        "商标驳回通常分两种情形：一种是全部驳回，即申请标志在指定商品或服务上都被认为不符合注册条件；另一种是部分驳回，即部分商品或服务项目可以初步核准，另一部分被驳回。两种情形的处理思路不同。收到通知后，第一步是看清楚驳回的范围，确认哪些项目还有机会、哪些需要重新考虑。",
        "二、读懂驳回通知书里的理由",
        "驳回通知书会写明审查意见和引用的在先权利。常见理由包括与在先商标构成近似、缺乏显著性、属于不得注册的标志等。企业要逐条对照：如果是因为近似，就要看冲突的是哪个在先商标、自己是否真的难以避让；如果是因为显著性不足，就要判断能否通过实际使用证据来说明。理由不同，后续的应对方向完全不同。",
        "三、判断值不值得提出驳回复审",
        "不是每一种驳回都适合复审。如果驳回理由是绝对障碍，比如使用了法律禁止的标志，复审成功的空间往往有限；如果是因为在先近似，而自己的标志有独特来源、在先使用事实或可以争取权利人理解，复审就有讨论的价值。企业可以结合品牌对该名称的依赖程度、重新设计的成本，权衡是复审还是换名重来。",
        "四、驳回复审要准备哪些材料",
        "决定复审后，材料准备是核心环节。通常需要围绕驳回理由逐一回应：主张标志不近似的，可以从读音、字形、含义、整体印象等角度说明差异；主张在先使用的，要提供使用时间、范围与知名度的证据；涉及在先权利冲突的，可以提交与在先权利人协商后取得的结果。材料越能直接回应审查意见，说服力越强。",
        "五、复审请求的提交与审查流程",
        "驳回复审要在法定期限内提出，逾期未申请，申请就会失效。复审申请提交后，审查机构会重新审查，企业可能需要按要求补充证据或作出说明。整个过程要保持材料一致、理由聚焦，避免东拉西扯。委托专业机构办理的，顾问会同步关键节点，帮助企业及时应对补正。",
        "六、复审未获支持还有哪些后续途径",
        "如果驳回复审没有获得支持，企业仍可以根据具体情况考虑其他途径：比如对引证的在先商标提出异议或无效宣告，从权利基础上排除障碍；或者调整标志设计、更换类别重新申请。同时，也可以先以未注册状态使用品牌，积累使用证据，为后续再次申请做准备。",
        "写在最后",
        "商标被驳回并不可怕，可怕的是不看理由、放弃救济，或者盲目复审。读懂驳回通知、理性判断价值、按流程准备材料，才是把品牌保住的正确方式。莞促知产扎根东莞松山湖，为企业提供商标近似查询、驳回复审、异议与无效等专业服务，如果您的品牌遇到了驳回难题，欢迎与我们交流。",
    ],
    "news/n29.html": [
        "专利申请被驳回，是不少企业和发明人都会遇到的情况。很多人把它理解为“这项技术没法保护了”，实际上驳回只是审查过程中的一种结果，后面还有答复、复审等救济途径。关键是先弄清楚驳回发生在哪个环节、理由是什么，再决定下一步。莞促知产就按流程把几种救济途径梳理一遍。",
        "一、先弄清驳回发生在哪个阶段",
        "专利申请的不同阶段，对应的救济方式不一样。一种是在审查过程中，审查员发出审查意见，指出新颖性、创造性或文件格式等方面的问题；另一种是经审查后直接作出驳回决定。前者还有答复和陈述意见的机会，后者则要启动复审程序。先看清楚通知的类型，才能选对应对方式。",
        "二、审查意见答复：把问题说清楚",
        "收到审查意见后，申请人可以在规定期限内提交答复。答复的核心是针对审查意见逐条回应：认为审查员对技术方案理解有偏差的，可以结合原始申请文件说明技术要点；认为对比文件不足以否定新颖性或创造性的，可以从区别技术特征和有益效果角度论证。必要时可以对权利要求作适当修改，但修改不能超出原始公开的范围。",
        "三、驳回决定后的复审请求",
        "如果申请最终被驳回，申请人可以在法定期限内提出复审请求。复审请求要写明不服驳回的理由，通常围绕技术方案是否具备新颖性、创造性，以及审查程序是否存在问题展开。复审请求提交后，由专门机构重新审查，申请人可能需要进一步陈述意见或修改权利要求。",
        "四、复审不成的后续途径",
        "复审请求未获支持的，申请人还可以根据具体情况寻求进一步救济，比如依法提起行政诉讼。是否走这一步，要结合专利对本企业的重要程度、争议焦点和成本来权衡。对多数企业而言，更现实的做法是同步调整技术方案，选择另一条申请路径。",
        "五、驳回后如何调整申请策略",
        "驳回往往暴露出原申请文件的问题：权利要求写得过宽、技术交底不够充分、对比文件检索不到位等。企业可以借此重新梳理技术方案，考虑改为实用新型、拆分申请或补充实验数据后再申请。把这些经验反馈到下一次申请中，命中率会明显提高。",
        "写在最后",
        "专利申请被驳回，不是终点，而是一次重新审视技术方案的机会。看懂通知、分清阶段、按流程答复或复审，很多申请仍有挽回空间。莞促知产扎根东莞松山湖，为企业提供专利检索、申请撰写、审查意见答复与复审等专业服务，如果您遇到了专利驳回问题，欢迎与我们交流。",
    ],
    "news/n30.html": [
        "每年到了高新技术企业认定申报的时候，不少企业才发现：专利、软著这些材料临时准备已经来不及。知识产权是高企认定的重要支撑，但它考量的不是“有没有证书”，而是权利与企业的技术创新、主营业务是否真正匹配。莞促知产就把高企认定中知识产权相关的关注点梳理清楚。",
        "一、高企认定为什么看重知识产权",
        "高新技术企业认定的核心，是判断企业是否具备持续的自主创新能力。知识产权是这种能力的直接证据：它记录了企业做了什么研发、形成了什么成果、成果如何转化为产品。因此，审查关注的不只是权利数量，更看重权利与研发活动、主营产品的对应关系。",
        "二、知识产权要与主营产品高度关联",
        "企业用于认定的知识产权，应当能够支撑主营业务收入对应的产品或服务。如果拿一项与主营产品毫无关系的专利去申报，即便权利真实有效，也很难说明企业的创新能力。稳妥的做法是围绕核心产品和技术，梳理出一条从研发到专利、再到产品的清晰链条。",
        "三、权属清晰是最基本的前提",
        "用于认定的知识产权，权属必须清楚：专利证书上的权利人应当是企业本身，或者与被认定主体一致；通过受让取得的，要完成著录项目变更并留存手续；合作研发形成的成果，要通过合同把权属约定明确。权属不清的材料，在认定中很难被采信。",
        "四、权利要处于有效状态",
        "知识产权必须在有效期内并按规定缴纳费用，失效、终止或被宣告无效的权利不能作为有效支撑。企业应在申报前对自有权利做一次全面盘点，确认状态、核对信息，发现地址或名称变更未同步的，及时办理手续，避免材料在审核环节被卡。",
        "五、提前规划，把布局做在日常",
        "高企认定考查的是企业长期的创新积累，临时突击申请很难体现持续性。更合理的做法是把知识产权规划嵌入日常研发：研发立项时同步考虑专利挖掘，成果形成后及时申请，产品迭代时补充布局。这样到了申报时，材料自然齐备，也经得起核查。",
        "写在最后",
        "知识产权不是高企认定的“敲门砖”，而是企业创新能力的外在体现。把布局做在平时，让权利与业务真正对应，申报不过是水到渠成的事。莞促知产扎根东莞松山湖，为企业提供专利挖掘、申请布局、软著登记与高企认定申报的一站式服务，如果您正在准备认定，欢迎与我们交流。",
    ],
    "news/n27.html": [
        "一字之差，可能就是一场千万级的教训。近期，上海市闵行区人民法院审结了一起“山寨”汉堡品牌的商标侵权案：把知名品牌的商标换掉一个字去注册、加盟，签下1300家门店，最终被判赔偿经济损失500万元及维权开支6万余元。这起案件在2026年11月披露后引发广泛关注，也为企业商标注册与品牌保护敲响了警钟。",
        "案情并不复杂，但其中的法律逻辑和经营启示值得每个做品牌、做加盟的企业认真看一看。",
        "一、案情回放：一个近似商标，撑起1300家门店",
        "某餐饮公司是“塔斯汀”系列注册商标的权利人，这个主打“中国汉堡”的品牌在快餐市场拥有较高知名度。2021年，与他人品牌仅一字之差的“塔某汀”商标获准注册。此后，某运营公司受让该商标，与三家推广公司分工合作，把它用于授权许可、广告宣传和加盟招商，在全国多地开出“塔某汀汉堡”门店，招商手册记载签约门店达1300家，其中一家推广公司通过网络平台售卖相关产品金额600余万元。",
        "权利人发现后，向国家知识产权局提出无效宣告请求。2024年8月，国家知识产权局以“塔某汀”与“塔斯汀”构成近似为由，裁定宣告该商标无效。随后，权利人诉至法院，要求停止侵权并赔偿500万元及合理开支。",
        "二、法院为什么全额支持500万赔偿",
        "庭审中，侵权方辩称：“塔某汀”是合法注册的商标，使用时商标仍有效，属于正当使用，没有侵权故意。法院没有采纳这一说法，理由主要有三层。",
        "第一，一字之差构成近似侵权。商标侵权并不要求完全照抄。把他人注册商标中的显著部分替换成读音相似、字形相近的字，在同一种服务上突出使用，足以让公众误认服务来源的，就构成侵权。",
        "第二，注册过不等于合法。根据商标法第四十七条，被宣告无效的注册商标，其专用权视为自始即不存在。也就是说，这张注册证不能当作侵权行为的“护身符”，无效之后，此前的注册状态并不能为攀附行为提供正当性。",
        "第三，主观故意明显。经营方作为同业者，对在先品牌的知名度属于“应知或明知”，却没有合理避让；在权利人已经提起无效宣告、权利状态明显存在瑕疵的情况下，仍继续对外授权、开展加盟、大量销售，主观过错明显。法院据此认定侵权获利和权利人损失已超过500万元，全额支持赔偿请求，二审也维持了原判。",
        "三、教训一：商标注册前，务必做深度近似检索",
        "这起案件最值得记住的一点，是“注册成功不等于安全”。“塔某汀”确实拿到过注册证，但因为与在先品牌构成近似，最终被宣告无效，还带来了巨额赔偿。",
        "对企业来说，品牌创立之初就应该树立合规意识，通过专业渠道做充分的近似检索，把读音、字形、含义相近的标识一并排查，从源头避开“擦边”和模仿。等到被无效宣告、被起诉时才补救，代价往往远高于前期做检索的成本。",
        "四、教训二：别把注册证当成侵权的护身符",
        "不少经营者有一个误区：只要我注册下来了，怎么用都行。这个案子明确否定了这种想法。商标权的基础是诚实信用，如果你明知在先品牌已有较高知名度，仍受让近似商标、大规模招商加盟、刻意攀附商誉，就不属于值得保护的善意信赖。",
        "换句话说，注册只是一个起点，权利的稳定性取决于它是否正当。企业在品牌推广、加盟授权过程中，也要持续关注权利状态，一旦发现瑕疵或争议，及时调整，避免损失扩大。",
        "五、教训三：加盟商要擦亮眼睛，查验权利基础",
        "这起案件里，加盟商也付出了代价。法官特别提醒：有些商标在招商时形式上处于“有效注册”状态，但可能是恶意抢注、囤积的商标，权利基础并不稳定，一旦被宣告无效，加盟商就会面临门店关停、强制改名的风险，前期投入也可能打了水漂。",
        "意向加盟者在考察项目时，务必保持理性，通过官方渠道核实特许经营资质，仔细查验商标注册证与授权文件，不要被“低门槛、高回报”的承诺冲昏头脑。选对品牌，才是守住钱袋子的第一步。",
        "六、给权利人：发现仿冒，要及时固定证据、主动维权",
        "从权利人角度，这起案件也提供了可借鉴的维权路径：先是针对近似商标提出无效宣告，从权利基础上釜底抽薪；再通过诉讼主张赔偿，并围绕侵权规模、持续时间、获利情况举证，最终获得全额支持。",
        "对遭遇“傍名牌”“搭便车”的企业来说，商标监测、证据固定和及时维权同样重要。放任仿冒不管，市场混淆只会越来越严重。",
        "写在最后",
        "一字之差，看似聪明，实则代价高昂。这起案件传递的信号很明确：商标竞争的底色应当是创新与服务，而不是混淆与攀附。无论是创立品牌、申请注册，还是招商加盟，把知识产权的功课做在前面，才是最稳的经营之道。",
        "莞促知产扎根东莞松山湖，为企业提供商标近似查询、注册布局、无效宣告与侵权维权等专业服务。如果您的品牌也遇到了近似仿冒或权利争议，欢迎与我们交流。",
    ],
    "news/n26.html": [
        "近日，英伟达的一则人事公告引发广泛关注：董事会一致投票决定，恢复黄仁勋公司总裁、首席执行官及董事职务。消息公布后，公司股价明显上涨。一家科技企业创始人的去与留，能在市场上掀起如此波澜，本身就说明了一个问题——创始人的个人影响力，早已不只是一段职业经历，而是企业价值中真实存在的一部分。",
        "这件事从一个侧面提示我们：当创始人的个人形象、声誉与企业的品牌深度绑定，并且这种绑定通过知识产权的方式被确认和保护下来，它对企业和创始人本人，都会产生实实在在的价值。本文就从商标与知识产权的角度，谈谈这种“人与品牌融合”背后的商业逻辑。",
        "一、个人IP的本质：一组可以被“注册”的权利",
        "很多人把个人IP理解成知名度、粉丝量，其实从法律角度看，它是一组具体权利的复合体：姓名、肖像、声音属于人格要素；与创始人相连的专业声誉、价值理念、创业故事，则构成抽象的商业认知资产。这些内容一旦与商业经营结合，就可以通过商标、著作权等方式被固定下来，成为能够授权、转让、计量的权利。",
        "换句话说，个人IP不是虚的。它既可以停留在“个人光环”的状态，也可以被转化为一项权属清晰的企业资产。这两种状态的差别，就是知识产权工作要解决的问题。",
        "二、好处之一：信任背书，让品牌自带识别度",
        "用创始人名字做品牌，最大的优势是天然的可信度。消费者看到一个真实的人名，会本能地联想到“有人在为这个品牌负责”，从而更容易建立信任。对于律师、设计师、咨询顾问、手作匠人这类高度依赖个人专业能力的领域，名字本身就是最好的介绍信。",
        "这种信任感能显著降低市场沟通成本——企业不必从零开始“教育”市场记住一个陌生品牌，创始人的名字和声誉，就是现成的传播入口。",
        "三、好处之二：人与品牌互相成就，形成增值飞轮",
        "个人IP与品牌深度绑定后，会产生一种正向循环：创始人的专业能力和信誉为品牌背书，推动品牌成长；品牌影响力扩大之后，又反过来提升创始人的知名度。两者互相赋能，像飞轮一样越转越快。",
        "我们熟悉的李宁、董明珠等名字，早已超越个人本身，成为一个商业符号。这种“人即品牌、品牌即人”的深度融合，是单纯依靠广告投放难以建立的竞争壁垒。",
        "四、好处之三：关键时刻，成为企业的“信用锚”",
        "回到开头那则新闻。创始人复职的消息公布后，市场用真金白银作出了反应。这背后折射出的，正是公众把创始人的个人能力、声誉与企业前景紧紧绑定在一起——创始人的个人IP，已经成了企业信用的重要组成部分。",
        "当企业遇到波动或关键时刻，一个稳定、正面的创始人形象，能够稳住客户、合作伙伴和市场的信心。这种“信用锚”的作用，是品牌资产中最难被复制的部分。",
        "五、好处之四：从个人光环，变成可计量的企业资产",
        "这是知识产权发挥核心作用的地方。当创始人的姓名、昵称、肖像等被注册为商标，相关创意内容做了版权登记，个人IP就从模糊的“个人影响力”，变成了权属清晰、可以授权和转让的资产。",
        "企业可以与创始人签订知识产权许可协议，明确使用范围、期限与对价，把个人IP合法、稳定地纳入公司体系。这样做有三重价值：对外，它是可以计入企业价值的无形资产；融资时，清晰的权属能减少估值上的不确定性；未来创始人退出或发生股权变动时，品牌也能依据事先约定平稳延续，不至于陷入漫长的归属争议。",
        "六、好处之五：让创始人与企业的长期利益更一致",
        "当个人声誉与企业命运深度绑定，创始人会更珍视企业的长期价值——因为企业的每一次失信、每一次失误，都会直接反映到自己身上。这种利益与名誉的双重绑定，本身就是一种内在的约束和激励，推动创始人把企业往更稳、更远的方向带。",
        "七、话说回来：绑定要用知识产权“做实”",
        "当然，深度绑定是一把双刃剑。个人如果出现负面事件或离开企业，风险也可能直接传导到公司。但这恰恰说明，绑不绑定不是关键，关键是用知识产权把绑定关系规范化：该注册的注册，该登记的登记，该签的许可协议、退出机制提前约定清楚。",
        "把模糊的“个人光环”转化为清晰的“制度安排”，才能既享受绑定带来的红利，又为可能的变化留好出口。这正是专业知识产权服务能够创造价值的地方。",
        "写在最后",
        "黄仁勋复职事件让我们看到，创始人的个人IP早已不是锦上添花的装饰，而是企业核心竞争力的一部分。把这份资产用商标、版权和许可协议固定下来，让它既属于创始人，也能稳定地服务于企业——这是每一家有远见的企业都值得及早考虑的事。",
        "莞促知产扎根东莞松山湖，为企业提供商标注册、版权登记、知识产权布局与风险排查等一站式服务。如果您也在思考如何把创始人或品牌的价值转化为受法律保护的资产，欢迎与我们交流。",
    ],
    "news/n25.html": [
        "企业为什么需要一家知识产权公司？这个问题看似简单，答案却常常被误解。不少企业把知识产权服务理解为“帮我把证办下来”，于是比价格、比速度，证一到手，合作也就结束了。但知识产权真正的价值，从来不在那张证书本身，而在于它能不能成为企业竞争中的护城河、融资时的筹码、维权时的依据。从这个角度看，一家好的知识产权公司，应该是能陪企业把权利“用起来”的公司。",
        "如果我是莞促知产的负责人，我会从以下几个方面，把这件事做实。",
        "一、先听懂企业，再谈方案",
        "知识产权服务最容易犯的错，是上来就推产品。企业说要申请专利，有些机构不问技术背景就报方案，结果保护范围与业务对不上，授权了也用不上。",
        "我会要求团队接案先做诊断：企业处在什么发展阶段，核心技术是什么，主要市场在哪，眼下的保护重点和长期布局分别是什么。把这些问清楚了，再谈申请策略。对企业来说，多的这几次沟通，换来的是方案真正贴合业务；对机构来说，前期慢一点，后面少很多返工。",
        "二、把流程做透明，让每一步都看得见",
        "“交了钱就没人管了”，是很多企业找代理机构时的顾虑。申请材料交上去之后，受理了没有、审到哪一步了、还要补什么，客户往往一无所知。",
        "我会把流程节点做成明确的同步机制：材料清单一次讲清，避免反复补件；受理、审查、公告、授权等关键节点主动告知；遇到补正或审查意见，第一时间说明情况和应对办法。让客户随时知道事情办到哪一步，比任何承诺都更能建立信任。",
        "三、专业的事交给专业的人，对口服务",
        "专利、商标、版权、涉外、维权、科技项目申报，每一项都有自己的专业门槛和规则细节。一个顾问包打天下，看似方便，实际上容易在细节上出问题。",
        "我会按业务类型匹配对应团队：专利由熟悉技术的代理人处理，商标由熟悉审查实务的顾问跟进，涉外和维权这类复杂业务交给有专项经验的同事。同时坚持一对一顾问全程对接，客户认准一个人，不用在不同部门之间来回跑。",
        "四、不止于确权，更要想着运用和保护",
        "很多企业拿到证书就觉得事情结束了，但权利的价值恰恰在确权之后才开始。专利能不能用于高企认定、商标能不能做质押融资、遇到侵权该怎么维权，这些问题才是企业真正关心的。",
        "我会把服务链条往后延伸：在确权阶段就考虑企业未来的申报与运用需求，把高新技术企业认定、知识产权贯标、质押融资、侵权维权这些环节打通，让知识产权从“一张证书”变成“一项能产生效益的资产”。",
        "五、守住底线：保密与诚信",
        "知识产权服务接触的是企业最核心的技术和商业秘密。这份信任，是行业立身的根本。",
        "我会把保密作为硬要求：与客户签订规范的保密协议，内部严格限定资料接触范围，技术交底材料专人管理。同时坚持诚信执业，能做到的才承诺，做不到的如实说明，不夸大授权概率，不承诺不切实际的结果。短期看可能会“丢单”，长期看换来的是客户的放心和转介绍。",
        "六、长期陪伴，把后续事项管起来",
        "知识产权不是一锤子买卖。商标注册后有续展，专利授权后有年费，企业名称、地址变更要及时办理手续。这些后续事项一旦遗漏，权利就可能失效。",
        "我会为每一家客户建立服务档案，把续展、年费、变更这些时间节点纳入日常提醒，定期回访了解企业新的需求。企业成长到不同阶段，遇到的问题不一样，服务机构也应该跟着一起往前走。",
        "写在最后",
        "一家好的知识产权公司是什么样？规模大不大、价格低不低，都不是最关键的。关键是当企业在确权、维权、申报上遇到问题时，第一个想到的是“找他们，我放心”。",
        "莞促知产扎根东莞松山湖，作为莞促集团旗下专注知识产权与科技申报的机构，想做的正是这样一家公司——把专业做深，把服务做细，陪企业走得更远。",
    ],
    "news/n24.html": [
        "提到知识产权，很多企业最先想到的是申请一个专利，或者注册一个商标。但真正等到需要用的时候才发现：单独的一纸证书，往往解决不了问题。知识产权的价值，不在于零散地拥有几项权利，而在于把它们组织成一套与业务匹配的布局，并配上相应的风险管理。",
        "作为扎根东莞的知识产权服务机构，莞促知产想借这篇文章，用通俗的方式讲清楚两件事：企业到底该怎么做好知识产权布局，又该如何把风险管起来。",
        "一、先弄明白：什么是知识产权布局",
        "布局不是多申请。它指的是企业围绕自身的产品、技术和市场，有目的、有先后、有侧重地安排专利、商标、版权等权利的取得与维护，让它们相互配合，形成一张能覆盖核心业务的保护网。",
        "打个比方，单点申请像是买了一件雨衣，下雨时才想起来穿；而布局像是提前修好屋顶、装好排水系统。前者被动，后者主动。理解了这个区别，才能明白为什么布局要走在业务前面。",
        "二、布局要跟着业务走，而不是跟着清单走",
        "企业常见的误区，是照着别人的清单办：别人申请专利我也申请，别人注册商标我也注册。但每家企业的核心技术、主销产品、目标市场都不一样，合适的布局自然不同。",
        "正确的做法是从业务出发：核心技术在哪里，专利就重点布在哪里；品牌名字用在哪些产品和服务上，商标就覆盖哪些类别；产品卖到哪些地方，权利就延伸到哪些地域。让知识产权的版图和业务的版图对齐，布局才真正有用。",
        "三、把几类权利组合起来用",
        "专利、商标、版权各有各的用处，单靠一种往往不够。专利保护技术方案和产品外形，商标保护品牌和商誉，版权保护软件、设计图和创作成果。成熟的企业会把它们组合起来：用专利守住产品，用商标守住品牌，用版权守住内容，彼此互为补充。",
        "比如一款自主研发的产品，造型可以申请外观设计专利，核心技术可以考虑发明专利，配套软件可以做软件著作权登记，产品名和品牌名则通过商标保护。这样的组合，比单独申请一项权利要牢固得多。",
        "四、风险管理：先看清风险从哪里来",
        "布局解决的是保护自己，风险管理解决的则是别出事、出事能应对。企业的知识产权风险主要有几类：一是侵犯他人权利的风险，比如选品、宣传时无意用了别人的专利或图片；二是自己的权利被侵害，比如被仿冒、被抢注；三是内部管理风险，比如人员流动带来的技术泄密、合同里没有约定清楚权属。",
        "把这些风险点梳理出来，才知道该在哪里设防。风险管理不是等纠纷上门才启动，而是体现在日常的每个环节里。",
        "五、把风险管理嵌进日常经营",
        "有效的风险管理，靠的是制度和习惯。莞促知产通常会建议企业做好几件事：在产品上市、对外宣传之前做侵权排查，避免无意侵权；与员工、合作方签订规范的保密与权属约定，把技术成果的归属写清楚；建立商标、专利的监测机制，发现近似申请或侵权行为及时应对；妥善保存研发记录、设计底稿等证据，一旦发生纠纷拿得出材料。",
        "这些做法看起来琐碎，但正是它们决定了企业在关键时刻是被动挨打，还是从容应对。",
        "六、布局和管理都要动态调整",
        "企业的业务在变，知识产权也不能一成不变。新产品推出、新市场开拓、业务方向调整，都会带来新的布局需求；权利的续展、维持、放弃，也需要定期梳理。把知识产权当成一次性工作，往往几年后就和现实业务脱节了。",
        "比较稳妥的做法，是为知识产权建立台账，把各项权利的状态、期限、覆盖市场统一管理，并定期回顾。业务有变化时，同步评估布局是否需要补充或调整。",
        "写在最后",
        "知识产权布局和风险管理，本质上是一件事的两面：布局是把权利建设好，风险管理是让这些权利真正安全、能用。对成长中的企业来说，早一点建立意识、早一点动手规划，成本更低，效果也更好。",
        "莞促知产扎根东莞松山湖，为企业提供从专利、商标、版权申请，到布局规划、风险排查与维权应对的一站式知识产权服务。希望这篇科普，能帮您把企业的知识产权这件事想清楚、做扎实。",
    ],
    "news/n23.html": [
        "跨境电商有个和其他贸易方式很不一样的特点：上架快、铺货多、平台规则说了算。一个爆款做起来，可能很快冒出一批跟卖；一个投诉进来，链接说下就下，货款还可能被冻结。很多卖家吃过亏之后才明白——在这条赛道上，知识产权不是“有了更好”，而是“没有不行”。",
        "如果我是莞促知产的负责人，我会帮跨境电商企业把知识产权布局嵌进经营的每个环节，而不是等出事了再补救。具体会做下面这几件事。",
        "一、选品阶段先把侵权风险排掉",
        "很多卖家的选品逻辑是看销量、看利润，却很少先看权利。等货备好了、图片拍好了，才发现产品外观有专利、品牌名称已被注册，或者图上用了别人的作品，前面的投入全打了水漂。",
        "我会把侵权排查前置到选品环节：核对产品是否涉及他人的外观设计专利、发明或实用新型专利，确认拟用的品牌名、关键词是否与他人商标近似，检查产品图片、包装图案是否可能侵犯他人著作权。排查清楚再决定上不上，比上架后被投诉下架要划算得多。这一步看着慢，其实是在给后面的销售省麻烦。",
        "二、商标是品牌备案的钥匙，先注册再开卖",
        "跨境电商做品牌，绕不开平台的品牌备案。而备案的前提，是你在目标市场要有合法的商标权利。没有商标，就无法完成品牌备案，也难以享受平台的品牌保护工具，被跟卖时更是缺少有力的维权依据。",
        "我会建议企业把商标注册放在开店之前：根据主要销售市场确定注册国家和类别，核心市场优先、重点类别全覆盖；同时按平台要求准备规范的商标注册证明，确保能顺利完成备案。对已经开卖但还没商标的卖家，尽快补注册，越早拿到权利，越早掌握主动。",
        "三、产品本身要有专利护城河",
        "爆款最怕被仿。产品卖得好，仿品很快跟上，价格被压、评价被摊薄，前期打市场的投入替别人做了嫁衣。",
        "我会根据企业产品的特点来设计专利布局：造型、结构有独创性的，考虑申请外观设计专利和实用新型专利；核心技术有门槛的，考虑发明专利。对重点市场，还要结合当地规则做好海外专利布局。让专利真正成为拦住仿品的护城河，而不是抽屉里一张用不上的证书。",
        "四、图片、文案与店铺设计，版权也要管",
        "电商侵权里有一类特别容易被忽视：图片和文案。随手从网上找的产品图、参考文献里的技术描写、照搬别家的详情页设计，都可能埋下著作权侵权的隐患，一旦被投诉，同样会被下架甚至追责。",
        "我会提醒企业建立内容使用的规范：产品图片尽量自主拍摄，委托设计的作品约定清楚著作权归属，引用的文字、素材确认授权或属于合理使用范围。把版权管理做成日常习惯，避免因为一张图、一段文案毁掉一个链接。",
        "五、多平台多站点，权利覆盖要跟上",
        "不少卖家一开始只做一个平台、一个站点，做起来之后迅速铺开多个平台、多个国家。但商标和专利都是有地域范围的，在一个国家注册的权利，管不到另一个国家的市场。",
        "我会帮企业按业务扩张的节奏同步扩展权利：每进入一个新的国家或平台，先核对当地是否已有相应商标与专利保护，需要补的及时补上。让知识产权的版图和销售版图同步扩大，不留下一块“卖得出去却护不住”的市场。",
        "六、被跟卖、被投诉，要有现成的应对预案",
        "跨境电商的纠纷往往来得突然：被恶意跟卖、被竞争对手投诉侵权、链接被下架、资金被冻结。临时找人、临时准备材料，通常会错过最佳处理时机。",
        "我会帮企业提前备好应对机制：整理完整的权利证明和授权链条，熟悉各平台的投诉与申诉流程，准备好规范的反应材料。做到平时有准备、出事能快速响应，把每一次纠纷对经营的影响降到最低。",
        "七、把知识产权纳入日常运营",
        "知识产权布局不是做一次就结束了。商标要续展、专利要维持、新品的权利要跟着上、平台的规则也在不断变化。",
        "我会为电商企业建立知识产权台账，把各项权利的状态、期限、覆盖市场统一管理，定期跟进平台规则和目标市场的政策变化，在新品上架、开拓新站点之前提前给出布局建议。让知识产权成为运营的一部分，而不是出事时才翻出来的救火工具。",
        "写在最后",
        "跨境电商的竞争，表面看是选品、运营和价格的竞争，往后拼的是规则的掌控力。谁把知识产权布局做在前面，谁就少踩坑、走得稳。",
        "莞促知产扎根东莞松山湖，为企业提供从商标专利布局、平台备案支持到侵权维权的一站式知识产权服务。我们想做的，就是跨境电商路上那个懂平台、懂规则的知识产权伙伴——让企业安心铺货、放心出海。",
    ],
    "news/n22.html": [
        "东莞是制造业外向度很高的城市，越来越多企业把产品卖到海外、把品牌带到海外。但出海这条路，机遇之外还有一道容易被忽视的门槛——知识产权。商标在目标市场被抢注、产品在海关被扣押、收到海外侵权投诉，这些情况一旦发生，往往让企业措手不及，前期投入的市场成果也可能一夜清零。",
        "知识产权不是出海之后才要考虑的事，而应该在出发之前就布局好。如果我是莞促知产的负责人，我会从以下几个方面，帮企业把出海路上的知识产权这道关口守牢。",
        "一、出海之前，先做一次知识产权体检",
        "很多企业的习惯是先把货发出去、把渠道铺开，等做大了再补知识产权。这个顺序其实很危险：市场未动、权利先行，才是出海的正确打开方式。",
        "我会要求团队在企业出海前先做一次系统的知识产权体检：梳理企业现有的专利、商标、版权状况，核对权利的地域覆盖范围与目标市场是否匹配，排查是否存在权利空白或权属不清的问题。同时结合企业要进入的国家与产品方向，评估侵权风险，判断哪些技术需要先做自由实施分析。体检清楚了，后续布局才有依据，不至于花了钱却保护不到点子上。",
        "二、商标先行，把品牌名字先占住",
        "品牌出海最常见也最痛的坑，是商标被抢注。等到企业在海外市场做出名气，才发现商标早已被他人注册，轻则高价回购、重则被迫改名，多年积累毁于一旦。",
        "我会建议企业把商标布局前置：根据目标市场数量和预算，选择合适的注册路径——通过马德里体系做多国覆盖，或对重点市场逐一单独申请。核心类别要注册，关联类别和防御性类别也要一并考虑。同时提醒企业做好商标监测，一旦发现近似申请及时提出异议，把风险挡在萌芽阶段。",
        "三、专利跟着市场走，布局要算清楚账",
        "专利布局不是申请得越多越好，而是要和产品、市场节奏对得上。产品主销到哪里，专利就要覆盖到哪里；产品迭代到哪一代，保护就要跟到哪一代。",
        "我会帮助企业结合海外市场的销售规划确定专利策略：重点市场通过 PCT 途径或巴黎公约途径进入国家阶段，把核心技术、外观设计和实用新型按照各地规则分别布局。同时做好申请时机的把控，避免因公开过早或错过期限而丧失权利。让每一笔专利投入，都真正服务于企业的海外市场保护。",
        "四、提前备好纠纷应对机制",
        "出海企业遇到知识产权纠纷的概率远高于本土经营，可能是平台上的侵权投诉，也可能是海关的查验扣货，还可能是竞争对手的诉讼。临时抱佛脚，往往被动又昂贵。",
        "我会协助企业提前建立应对机制：办理知识产权海关备案，让权利在口岸就具备保护基础；整理好权利证明与授权链条，做到有备可查；针对电商平台的投诉与申诉，准备好规范的应对材料。一旦发生纠纷，专业团队能够快速响应，帮企业把损失控制在最小范围。",
        "五、把合规与运营一并做进去",
        "知识产权出海不只是申请两个字，还涉及目标市场的法律规则、数据合规、许可转让、关税与认证环节的知识产权要求。这些细节处理不好，同样会给企业带来麻烦。",
        "我会把服务延伸到确权之后：协助企业梳理不同市场的合规要求，做好专利商标的许可备案、权属变更与年费维持，帮助企业把海外知识产权作为资产进行管理和运营。让知识产权既能保护产品，也能在融资、合作、转让时创造价值。",
        "六、做长期陪伴的知识产权顾问",
        "企业的海外市场是逐步铺开的，知识产权布局也应该跟着节奏走。今天进入一个市场，明天多一条产品线，遇到的新问题会不断变化。",
        "我会为出海企业建立专门的知识产权档案，把各地权利的期限、范围、状态统一管理，定期跟进海外政策与规则变化，在企业进入新市场、推出新产品时提前给出布局建议。企业专注开拓海外业务，专业的知识产权后盾由我们来做。",
        "写在最后",
        "企业出海，拼的不只是产品和价格，更是规则和权利。谁把知识产权准备在前面，谁就能在海外的激烈竞争中少踩坑、走得稳。",
        "莞促知产扎根东莞松山湖，依托集团资源，为企业提供从专利申请、商标注册、PCT 国际布局到海外维权的一站式知识产权服务。我们想做的，就是企业出海路上那个值得信赖的知识产权伙伴——让企业放心走出去，把成果稳稳留下来。",
    ],
    "news/n21.html": [
        "2026年11月21日，第一届2026年“东莞市常平个体私营企业协会杯”篮球邀请赛在常平举行。本次赛事由东莞市常平个体私营企业协会主办，莞促集团有限公司赞助支持，以篮球为纽带，为本地企业与各界人士搭建交流互动的平台。莞促知产所在的莞促集团全程参与，与协会会员企业共赴这场活力之约。",
        "一、启动仪式与出席嘉宾",
        "赛事启动仪式上，常平镇赵宁发副镇长跳球开球，为比赛拉开序幕。东莞市市场监督管理局常平分局杜遵凯副局长，东莞市常平个体私营企业协会会长、莞促集团董事长谭喜，协会党支部书记李达豪、秘书长彭东正，协会副会长李海南出席活动。莞促集团有限公司员工到场助阵，集团党支部委员孙晓君出席。",
        "二、董事长谭喜：以体育为桥，凝聚企业力量",
        "作为东莞市常平个体私营企业协会会长，同时也是莞促集团董事长，谭喜在活动现场表示，篮球赛所体现的团队协作与拼搏精神，与企业经营发展中所倡导的携手共进高度契合。协会举办篮球邀请赛，为会员企业搭建了体育交流的平台，有助于增进彼此了解、凝聚发展合力。莞促集团赞助支持本次赛事，正是希望以实际行动支持地方企业文化建设，助力营造积极、健康、向上的营商氛围。他寄语参赛队伍赛出水平、赛出风格，把赛场上的拼搏精神转化为推动企业发展的动力。",
        "三、赛场风采与交流互动",
        "比赛过程中，各参赛队伍奋勇争先、配合默契，攻防转换间展现出良好的竞技状态与团队精神。莞促集团代表队与常平个私协等队伍同场竞技，在赛场上切磋球技、增进友谊。赛场内外，企业代表与员工朋友交流互动，气氛热烈，充分展现了常平企业家群体昂扬向上的精神风貌。",
        "四、莞促知产：与集团一同扎根常平、服务企业",
        "作为莞促集团旗下专注知识产权与科技申报服务的机构，莞促知产始终与集团一同扎根常平、服务本地企业。本次集团赞助支持协会杯篮球邀请赛，是莞促集团积极履行社会责任、参与地方经济文化建设的又一体现。莞促知产也将继续以专业的专利、商标、版权及高新技术企业认定服务，陪伴企业稳健成长，与企业共同迸发活力。",
    ],
    "news/n19.html": [
        "在东莞办理商标注册，按流程分步推进可以减少反复。本文梳理从注册前查询到最终领证的各个环节，以及每一步需要准备的材料，供企业在安排商标布局时参考。具体受理要求以国家知识产权局商标局的最新规定为准。",
        "一、注册前的查询准备",
        "提交申请前，建议先做近似查询：在与拟注册商标相同或近似的类别中，排查是否有在先注册或在先申请的相同或近似标志，同时留意字号、作品名称等可能构成在先权利的情形。查询还应结合企业当前业务与后续拓展方向确定类别与商品服务项目。相关判断方法可参考本站<a href=\"/service-trademark.html\">商标服务</a>栏目，或联系专业顾问协助分析。",
        "二、准备申请材料",
        "企业申请通常需准备营业执照等主体资格证明、清晰的商标图样、指定的类别与商品服务项目，以及委托代理时签署的委托书。以自然人名义申请的，需按现行规定提供相应的经营主体证明。材料中的名称、地址应与主体证明文件保持一致，避免因信息不一致产生补正。",
        "三、提交申请与受理",
        "材料齐备后可通过线上或线下渠道提交。商标局对申请文件进行形式审查，符合要求的发出受理通知；若存在填写不规范、材料缺失等情形，会要求限期补正。这一阶段的核心是把形式问题解决在前面，让申请顺利进入实质审查。",
        "四、实质审查与初步审定公告",
        "通过受理后，申请进入实质审查，审查员会判断标志是否具备显著性、是否违反禁用条款、是否与在先权利冲突。审查通过的，进入初步审定公告程序，公告期内利害关系人可依法提出异议。企业在此期间应留意公告动态，及时回应可能出现的异议。",
        "五、核准注册与领证",
        "公告期满无异议或异议不成立的，商标局核准注册并下发商标注册证。取得注册后，应按规定规范使用，并留存实际使用证据；后续如发生名称地址变更、转让或许可，应及时办理相应手续。注册并非一劳永逸，企业应将续展等后续事项纳入日常管理。",
    ]
    ,
    "news/n20.html": [
        "发明专利、实用新型专利与外观设计专利在授权路径上差别明显：发明需要经过实质审查，实用新型与外观设计主要经过初步审查。理解这些阶段差异，有助于企业结合技术特点与需求选择合适的申请类型。具体审查标准以国家知识产权局的现行规定为准。",
        "一、三类专利共同的起点",
        "三种专利都从申请提交开始，经形式审查后由专利局受理并给出申请号。申请文件的完整性与撰写质量，会直接影响后续审查的顺畅程度。技术交底充分、权利要求布局清楚的申请，往往更利于审查员理解技术方案。相关撰写要点可参考本站<a href=\"/service-patent.html\">专利服务</a>栏目。",
        "二、发明专利的授权路径",
        "发明专利申请经初步审查合格后进入公布阶段，申请人需在规定期限内提出实质审查请求。实质审查围绕新颖性、创造性与实用性展开，审查员可能发出审查意见通知书，申请人需按要求答复或修改。审查意见答复并通过后进入授权登记与公告。",
        "三、实用新型专利的授权路径",
        "实用新型专利申请主要经过初步审查，审查重点在于文件格式、明显缺陷与是否符合授权条件，一般不进行全面的实质审查。通过初步审查后即可办理授权登记。由于其保护的是产品的形状、构造，企业申报时应围绕具体产品结构准备材料。",
        "四、外观设计专利的授权路径",
        "外观设计专利申请同样以初步审查为主，审查重点是图片或照片是否清楚、是否符合表示要求，以及是否明显不具备新颖性。通过审查后进入授权公告。申请时应提交能够清楚显示设计要点的视图，必要时附简要说明。",
        "五、三类流程的关键差异",
        "是否经过实质审查，是三类流程最核心的区别：发明的权利稳定性建立在实质审查基础上；实用新型与外观设计授权较快，但后续维权时可能需要补充权利评价材料。企业可结合技术生命周期、保护紧迫程度与维权需求作出选择，必要时可同时布局多种类型。",
    ]
    ,
    "news/n01.html": [
        "为方便企业及时了解自有知识产权状况，广东莞促知识产权代理事务所（普通合伙）即日起开通商标、专利免费检索与初步评估服务，面向有需求的企业与创业者开放。",
        "一、服务内容",
        "商标检索：围绕拟申请商标进行近似查询与可注册性初步判断，提示潜在风险；专利检索：针对技术方案提供现有技术检索与初步分析，辅助判断申请方向；初步评估：结合企业业务类型与发展需求，给出保护方式的初步建议。",
        "二、参与方式",
        "有需要的企业可通过本所官方公布的电话、微信或邮箱，说明姓名、联系方式、业务类型与基本情况，我们将安排专业顾问与您对接。咨询过程严格保密，相关信息仅用于本次检索与评估。",
        "三、其他说明",
        "免费检索与初步评估不构成正式的法律意见或检索报告，具体申请方案以专业顾问结合完整材料出具的意见为准。本所保留对服务内容进行调整的权利。",
    ],
    "news/n02.html": [
        "2026 年 6 月 26 日，十四届全国人大常委会第二十三次会议审议通过新修订的《中华人民共和国商标法》，这是商标法施行四十多年来首次全面修订。新法由原来的 8 章 73 条增加为 9 章 87 条，对篇章结构和条款内容作了较大调整。",
        "一、拓宽商标可注册要素",
        "新法增设专章集中规定商标注册条件，积极适应移动互联网和数字化传播技术的发展，增加规定动态标志及其与相关要素的组合可以作为商标申请注册，回应新技术、新业态企业的需求。",
        "二、完善注册条件与使用规范",
        "新法明确通过互联网等信息网络实施的商标使用行为属于法律调整范围，同时进一步严格规范商标注册条件，对特定标志性要素、以颜色组合或声音等申请注册的情形作出规定。",
        "三、对企业的启示",
        "建议企业在品牌布局时关注新法变化，及时评估现有商标与拟申请标志的合规性，规范网络环境下的商标使用，必要时借助专业机构完善注册与保护方案。",
    ],
    "news/n03.html": [
        "新版《专利优先审查管理办法》自 2026 年 9 月 1 日起施行。新版办法立足高质量创新需求，对优先审查的适用条件、管控体系与办事流程作出系统修订。",
        "一、优化适用范围",
        "办法明确优先审查适用于未作出首次处理的发明专利实质审查申请、实用新型与外观设计专利申请，以及三类专利的复审、无效宣告案件；同时厘清制度边界，避免与专利预审等场景混淆。",
        "二、升级准入标准",
        "新版办法摒弃固定产业目录限制，重点聚焦新兴产业、未来产业与关键核心技术攻关领域的高质量专利申请，从“形式合规”转向“实质价值匹配”。",
        "三、强化质量与诚信约束",
        "办法首次明确四类一般不予优先审查的情形，压实专利代理机构服务责任，并对提交虚假材料、违背诚信原则的申请人及代理机构设置相应惩戒措施。",
    ],
    "news/n04.html": [
        "东莞市知识产权保护中心发布通知，正式启动专利申请预审服务备案主体预备案及专利代理机构预注册工作，为保护中心正式运行后的专利快速预审服务做好前置准备。",
        "一、申报领域与时间",
        "本次申报面向智能终端、新材料两大产业领域开放。符合条件的创新主体和专利代理机构可按通知要求自愿申报。具体申报时间与要求以东莞保护中心官方通知为准。",
        "二、预审服务的意义",
        "东莞保护中心获批建设国家级知识产权保护中心，待通过国家知识产权局验收后正式投入运行，将重点为本地优势产业提供专利申请快速预审、快速确权、快速维权及导航运用等全链条服务。",
        "三、对企业的建议",
        "属于相关产业领域的企业可关注备案通知，按要求准备材料并完成注册备案，以便保护中心正式启用后高效享受专利预审服务，缩短专利授权周期。",
    ],
    "news/n07.html": [
        "11 月 11 日下午，莞促集团一行走进投资企业东莞市昂图智能科技有限公司（ORTUR），从产品知识培训到设备实操，从展厅参观到座谈交流，近距离感受桌面级数字创意设备的技术积累。",
        "一、技术积累与产品体系",
        "公开资料显示，昂图智能成立于 2016 年，专注桌面级数字创意设备的研发、生产与销售，产品覆盖激光雕刻机、3D 打印机、CNC 雕刻机等品类，销往海内外市场。",
        "二、交流与合作",
        "双方围绕技术、产品与后续合作展开沟通，并就企业服务资源与智能制造产品之间的互补空间进行探讨，表达继续围绕产品应用、渠道与市场资源协同的意愿。",
        "三、集团视角",
        "莞促集团表示，此行进一步增强了持续关注智能制造赛道的信心，将继续以互学互鉴推进共同成长。作为集团旗下知识产权板块的承接机构，本所也将持续关注制造与智能制造企业的知识产权保护需求。",
    ],
    "news/n11.html": [
        "商标申请看似只是提交一个标志，真正决定成败的往往是申请前的判断。充分的检索准备，可以帮助企业避开明显的在先权利障碍，减少后续驳回与复审的时间成本。",
        "一、先做近似查询",
        "围绕拟申请的标志，在相同及关联类别中检索相同或近似的在先商标，同时关注驰名商标、字号、作品名称等可能构成在先权利的情形。检索时应把文字的字形、读音、含义以及图形的整体外观一并纳入比较。",
        "二、再确定类别与商品项目",
        "商标保护以核定使用的商品或服务为范围。企业应结合当前业务与未来拓展方向确定类别，并选择表述规范、覆盖范围适当的项目，避免类别过窄导致保护不到位。",
        "三、留存检索判断记录",
        "对检索结论、风险判断与最终申请方案形成书面记录，有助于后续遇到审查意见或异议时快速回溯决策依据。",
    ],
    "news/n12.html": [
        "企业计划到多个国家使用同一品牌或技术方案时，逐国分别提交申请往往成本较高、节奏难统一。PCT 途径提供了一次国际申请、多国后续进入的办理框架。",
        "一、国际阶段",
        "申请人可在中国国家知识产权局提交 PCT 国际申请，由受理局完成国际检索并出具国际检索报告，帮助申请人初步判断发明的新颖性与创造性。国际阶段不直接产生授权，但为后续决策提供参考。",
        "二、国家阶段",
        "申请人通常在优先权日起 30 个月内，决定进入哪些国家或地区，并按各局要求提交译文、缴纳费用，由各国专利局独立审查并决定是否授权。",
        "三、适用情形",
        "目标国家较多、需要争取更长决策时间的技术方案，通常更适合考虑 PCT 途径；若目标明确且数量较少，也可比较巴黎公约途径的时效与成本。",
    ],
    "news/n13.html": [
        "著作权自作品创作完成之日起自动产生，并不以登记为前提。但登记证书在维权、授权和商业合作中，往往能起到简化举证的作用。",
        "一、登记的实际价值",
        "在发生侵权争议时，登记证书可作为权利归属的初步证据；在企业融资、并购、版权交易或平台投诉场景中，权属证明也有助于提高沟通效率。",
        "二、常见登记对象",
        "软件代码、图文设计、宣传文案、摄影作品、短视频脚本与美术形象等，都可能构成受著作权保护的作品。企业应结合业务类型梳理可登记的作品清单。",
        "三、材料准备提示",
        "申请时需提交作品样本、权利归属说明等材料。委托创作、职务作品的权属应提前通过合同明确，避免登记时产生争议。",
    ],
    "news/n14.html": [
        "商标公告期内，利害关系人认为申请商标违反相关规定，可以提出异议；商标注册后，符合条件的主体也可依法请求宣告无效。两类程序都有严格的期限与证据要求。",
        "一、异议的提出与答辩",
        "初步审定公告的商标在三个月公告期内可被提出异议。被异议人应在规定期限内提交答辩材料，围绕在先权利、显著性与使用事实等要点进行回应。",
        "二、无效宣告的适用",
        "已注册商标存在违反禁用条款、以不正当手段取得注册等情形的，可依法请求宣告无效。涉及在先权利冲突的，还需注意五年等期限规定。",
        "三、证据准备思路",
        "无论是提出还是应对，都应围绕权利基础、使用证据与市场混淆可能性组织材料。及时监测公告、保留使用痕迹，是企业降低应对成本的基础。",
    ],
    "news/n15.html": [
        "专利申请获得授权后，并非“一劳永逸”。年费缴纳、权利状态跟踪与变更手续，直接关系到专利能否持续有效。",
        "一、年费缴纳期限",
        "发明专利、实用新型与外观设计专利在授权后均需按规定逐年缴纳年费。未按期缴纳的，可在宽限期内补缴并缴纳滞纳金；逾期仍未办理的，专利权将终止。",
        "二、权利恢复与状态核查",
        "因不可抗力或正当理由耽误期限的，可在规定期限内办理恢复权利手续。建议企业建立专利台账，定期核对法律状态、权利人信息与联系方式。",
        "三、放弃与维持的判断",
        "对技术已迭代或与业务关联度降低的专利，可结合成本与风险决定是否继续维持；对核心专利，则应避免因流程疏漏造成权利失效。",
    ],
    "news/n16.html": [
        "高新技术企业认定对知识产权有明确要求，企业准备的重点不只是“有没有证书”，还包括权属是否清晰、与主营业务是否匹配、能否支撑成果转化。",
        "一、关注权属与有效性",
        "用于申报的知识产权应与申报企业权属一致，且处于有效状态。通过受让取得的权利，应完成著录项目变更并保留完整证明材料。",
        "二、体现与主营业务的关联",
        "知识产权应能对企业主要产品或服务发挥核心支持作用。建议在材料中说明技术对应的产品、应用场景及产生的经济价值。",
        "三、重视成果转化材料",
        "研发立项、试验记录、产品上市与销售数据等，共同构成成果转化的证据链。具体指标与分值以当年认定管理工作指引为准。",
    ],
    "news/n17.html": [
        "《企业知识产权管理规范》提供了一套可落地的管理框架。贯标的意义在于把知识产权要求嵌入业务流程，而不是停留在文件层面。",
        "一、把管理要求嵌入业务",
        "在研发立项前开展专利检索，在采购环节明确技术成果归属，在销售与参展前核查商标与宣传用语，都是贯标强调的过程控制点。",
        "二、形成可追溯的记录",
        "体系运行依赖完整记录：检索报告、评审意见、合同知识产权条款、侵权监测台账等，既是内部管理依据，也是外部审核与纠纷应对的基础材料。",
        "三、持续改进",
        "贯标并非一次性项目。企业应通过内审与管理评审发现问题，结合业务变化调整流程，使知识产权管理真正服务于经营目标。",
    ],
    "news/n18.html": [
        "商业秘密不像专利那样公开换保护，其成立前提是信息不为公众所知悉、具有商业价值，并且权利人采取了相应保密措施。制度建设是其中关键一环。",
        "一、明确保密范围与措施",
        "企业应对技术配方、客户名单、经营数据等信息分级管理，通过制度文件、访问权限、标识标注与物理隔离等方式落实保密措施。",
        "二、管好人员与合同",
        "与员工、供应商及合作方签订保密条款，对涉密岗位做好入职与离职管理。人员流动频繁的岗位，尤其要及时回收权限并提示保密义务。",
        "三、留存侵权证据",
        "发现泄密迹象时，应及时固定证据，包括接触记录、文件流转痕迹与公开使用情况。必要时可通过行政投诉或民事诉讼途径主张权利。",
    ],
}

# 文章正文配图（流程图信息图）：紧跟首段插入，完整显示、不裁切
ARTICLE_IMAGES = {
    "news/n91.html": ("assets/img/covers/cover-patent-infringement.jpg", "专利侵权赔偿计算顺序示意：实际损失、侵权获利、许可费倍数与法定赔偿区间"),
    "news/n92.html": ("assets/img/covers/data-trademark-chart.jpg", "一标多类申请与类别选择示意：45类区分表、多类别填报与后续举证分类"),
    "news/n81.html": ("assets/img/covers/cover-trademark.jpg", "商标异议期变化示意：现行三个月、2027年起两个月与公告监测节点"),
    "news/n82.html": ("assets/img/covers/cover-patent.jpg", "专利优先审查路径图：适用案件、证明材料与答复期限"),
    "news/n79.html": ("assets/img/covers/cover-rejection-patent.jpg", "专利驳回后救济路径示意：驳回决定、三个月复审请求与后续诉讼窗口"),
    "news/n80.html": ("assets/img/covers/cover-project.jpg", "高新技术企业认定比例核对图：三档研发费用占比、境内比例与科技人员占比"),
    "news/n77.html": ("assets/img/covers/seo-patent-timeline.jpg", "专利年费与权利维持时间轴：授权当年起缴、六个月滞纳期、终止通知与两个月恢复窗口"),
    "news/n78.html": ("assets/img/covers/cover-hightech-ip.jpg", "高新技术企业认定知识产权权属要点图：申请企业所有、转让办理与Ⅰ类Ⅱ类使用规则"),
    "news/n75.html": ("assets/img/covers/patent-enforcement-guide.jpg", "实用新型维权步骤示意图：权利核查、专利权评价报告、侵权比对与路径选择"),
    "news/n76.html": ("assets/img/covers/trademark-renewal-guide.jpg", "商标后续维护示意图：地址变更、续展期限与使用证据归集三个节点"),
    "news/n74.html": ("assets/img/covers/data-go-trademark.jpg", "出海商标布局风险与应对信息图：抢注数据、优先权期限与三维矩阵、双轨注册等前置路径"),
    "news/n65.html": ("assets/img/covers/data-go-ip-risk.jpg", "出海知识产权风险数据图：涉美案件增长、3D打印出海判赔与商标抢注比例，以及事前事后两道防线"),
    "news/n66.html": ("assets/img/covers/data-punitive-case.jpg", "惩罚性赔偿典型案例信息图：技术秘密案、重复侵权案与字号仿冒案的裁判要点及趋势判断"),
    "news/n67.html": ("assets/img/covers/data-ip-monetize.jpg", "知识产权转化运用数据图：专利转让许可增速与广东数据知识产权证书、质押融资数据"),
    "news/n60.html": ("assets/img/covers/data-gd-15plan.jpg", "广东知识产权十五五关键目标数据图：高价值发明专利、PCT国际专利、专利密集型产业占比与转让许可总数"),
    "news/n61.html": ("assets/img/covers/data-bad-agent.jpg", "防范不良中介通知四项监管要点信息图：认定管理、服务引导、数据核验与联合执法"),
    "news/n62.html": ("assets/img/covers/data-ai-match.jpg", "人工智能进入商标审查环节数据图：图形比对准确率提升与外观检索耗时缩短"),
    "news/n63.html": ("assets/img/covers/data-new-rule.jpg", "西安知识产权新规八大客体信息图与条例释放的信号"),
    "news/n64.html": ("assets/img/covers/data-program-patent.jpg", "新兴领域知识产权制度时间表：程序产品、芯片布图设计与动态标志的施行节点"),
    "news/n57.html": ("assets/img/covers/ai-trademark-guide.jpg", "新兴领域商标注册示意图：类别选择、命名要点与注册前准备"),
    "news/n58.html": ("assets/img/covers/ip-trusteeship-guide.jpg", "知识产权托管示意图：商标托管、专利托管与台账管理要点"),
    "news/n59.html": ("assets/img/covers/local-service-guide.jpg", "本地知识产权服务流程示意图：从需求沟通到交付跟进的五个节点"),
    "news/n52.html": ("assets/img/covers/data-global-ip.jpg", "全球知识产权数据示意图：专利申请、商标申请与中国所处位置"),
    "news/n53.html": ("assets/img/covers/data-pph-route.jpg", "专利审查高速路示意图：在先审查意见如何衔接后续海外申请"),
    "news/n54.html": ("assets/img/covers/data-trademark-chart.jpg", "商标数据示意图：申请量、注册量与有效注册量的关系及企业应对"),
    "news/n55.html": ("assets/img/covers/data-ai-ip.jpg", "人工智能与知识产权议题示意图：权利边界、训练数据与审查效率"),
    "news/n56.html": ("assets/img/covers/data-notice-guide.jpg", "数据解读内容示意图：宏观数据、政策要点与经营场景三个方向"),
    "news/n47.html": ("assets/img/covers/trademark-transfer-guide.jpg", "商标转让办理示意图：从权利核对、签署协议到提交申请与核准公告"),
    "news/n48.html": ("assets/img/covers/trademark-cancellation-guide.jpg", "商标撤三答辩示意图：从收到通知、证据核查到材料准备与提交答辩"),
    "news/n49.html": ("assets/img/covers/patent-search-guide.jpg", "专利检索步骤示意图：从技术方案、检索要素到对比文件分析与结果运用"),
    "news/n50.html": ("assets/img/covers/patent-invalidation-guide.jpg", "专利无效宣告示意图：从理由确定、证据收集到请求提交与审查答辩"),
    "news/n51.html": ("assets/img/covers/trademark-license-guide.jpg", "商标许可备案示意图：从权利核对、合同签订到备案办理与后续管理"),
    "news/n44.html": ("assets/img/covers/trademark-renewal-guide.jpg", "商标续展办理示意图：从权利核对、材料准备到提交审查与核准公告"),
    "news/n45.html": ("assets/img/covers/patent-enforcement-guide.jpg", "专利维权步骤示意图：从权利核查、侵权比对、证据固定到路径选择"),
    "news/n46.html": ("assets/img/covers/design-patent-guide.jpg", "外观专利申请图片准备示意图：成套视图、拍摄规范与简要说明"),
    "news/n41.html": ("assets/img/covers/trademark-enforcement-guide.jpg", "商标维权步骤示意图：从线索核查、证据固定、权利核对到维权路径选择"),
    "news/n42.html": ("assets/img/covers/software-copyright-guide.jpg", "软件著作权登记材料示意图：主体材料、源代码与文档三部分的准备要点"),
    "news/n43.html": ("assets/img/covers/overseas-trademark-guide.jpg", "海外商标注册路径示意图：单一国家申请、马德里体系与地区注册三种方式"),
    "news/n40.html": ("assets/img/covers/brand-boundary-guide.jpg", "商标专用权与历史叙事权边界示意图：客观讲述历史有空间，商业标识使用有红线"),
    "news/n19.html": ("assets/img/covers/seo-trademark-guide.jpg", "商标注册流程示意图：从注册前查询到核准领证的五个步骤"),
    "news/n20.html": ("assets/img/covers/seo-patent-timeline.jpg", "三种专利授权流程对比：发明、实用新型与外观设计的各阶段"),
}

# 活动纪实类文章：多张实拍图集，正文按序完整展示
ARTICLE_GALLERY = {
    "news/n99.html": [
        ("assets/img/news/huishang-ceremony.jpg", "常平镇工商联（商会）第九届执委会就职典礼现场"),
        ("assets/img/news/huishang-badge.jpg", "副主席颁牌仪式，谭喜与其他副主席一同接过牌匾"),
        ("assets/img/news/huishang-group.jpg", "常平镇工商联（商会）第九届执委会就职典礼全体合影"),
    ],
    "news/n21.html": [
        ("assets/img/news/game-opening.jpg", "2026年“东莞市常平个体私营企业协会杯”篮球邀请赛启动仪式现场，嘉宾与各参赛队伍合影"),
        ("assets/img/news/game-score.jpg", "赛场计分牌：莞促集团代表队对阵常平个私协代表队"),
        ("assets/img/news/game-teams.jpg", "参赛队伍赛后合影"),
        ("assets/img/news/group-photo1.jpg", "莞促集团有限公司员工出席活动"),
        ("assets/img/news/group-photo2.jpg", "莞促集团有限公司员工在活动现场合影"),
    ],
}

# 文章 FAQ：既渲染问答区块，也生成 FAQPage 结构化数据（利于搜索富摘要）
ARTICLE_FAQS = {
    "news/n106.html": [
        ("什么是专利开放许可？", "依据《专利法》第五十条、第五十一条，专利权人书面声明许可任何单位或个人实施其专利并明确使用费支付方式、标准，经公告后，任何单位或个人书面通知专利权人并按公告标准付费即获得实施许可。"),
        ("开放许可对专利权人有什么费用上的安排？", "《专利法》第五十一条规定，开放许可实施期间对专利权人缴纳专利年费相应给予减免，且不得就该专利给予独占或者排他许可。"),
        ("实用新型和外观设计声明开放许可要额外准备什么？", "《专利法》第五十条要求，就实用新型、外观设计专利提出开放许可声明的，应当提供专利权评价报告。"),
        ("开放许可发生争议怎么解决？", "依据《专利法》第五十二条，当事人可协商解决；不愿协商或者协商不成的，可以请求国务院专利行政部门进行调解，也可以向人民法院起诉。"),
    ],
    "news/n107.html": [
        ("商标使用许可有哪几种类型？", "依据《最高人民法院关于审理商标民事纠纷案件适用法律若干问题的解释》第三条，商标使用许可分为独占、排他与普通三类，区别在于注册人能否自行使用及再许可他人。"),
        ("商标使用许可备案有什么法律效力？", "《商标法》第四十三条规定，许可应报商标局备案并公告，未经备案不得对抗善意第三人；司法解释第十九条明确，未备案不影响合同效力，但当事人另有约定的除外。"),
        ("被许可人在商品上需要标注哪些信息？", "《商标法》第四十三条规定，经许可使用他人注册商标的，必须标明被许可人名称和商品产地，被许可人应保证商品质量，许可人负有监督义务。"),
        ("商标转让后原有许可合同还有效吗？", "司法解释第二十条规定，注册商标转让不影响转让前已生效许可合同的效力，但合同另有约定的除外。"),
    ],
    "news/n104.html": [
        ("什么是职务发明创造的奖励和报酬？", "依据《专利法》第十五条，被授予专利权的单位应当对职务发明创造的发明人或者设计人给予奖励；专利实施后，根据其推广应用范围和取得的经济效益，给予合理报酬。奖励与报酬分属授权与实施两个环节。"),
        ("未约定奖酬时法定奖金最低是多少？", "依据《专利法实施细则》第九十三条，既未约定也未在规章制度中规定的，应自公告授予专利权之日起3个月内发给奖金，发明专利最低不少于4000元，实用新型专利或者外观设计专利最低不少于1500元。"),
        ("股权、期权、分红能作为奖酬方式吗？", "《专利法实施细则》第九十二条鼓励被授予专利权的单位实行产权激励，采取股权、期权、分红等方式，使发明人或者设计人合理分享创新收益，但应通过约定或依法制定的规章制度明确方式与数额。"),
        ("报酬没有约定时按什么执行？", "依据《专利法实施细则》第九十四条，未约定也未规定报酬方式和数额的，应依照《中华人民共和国促进科技成果转化法》的规定给予合理报酬。"),
    ],
    "news/n105.html": [
        ("什么是商标在先使用抗辩？", "依据《商标法》第五十九条第三款，在商标注册人申请注册前，他人已在同一种或类似商品上先于注册人使用相同或者近似并有一定影响的商标的，注册人无权禁止其在原使用范围内继续使用，但可要求附加适当区别标识。"),
        ("如何证明商标具有一定影响？", "可结合商标法第四十八条关于商标使用的定义，整理合同、发票、包装、广告宣传、展览与销售区域等能相互印证的公开使用材料；具体证明力由主管部门或司法机关结合个案判断。"),
        ("在先使用抗辩和商标异议有什么区别？", "在先使用抗辩是在侵权争议中主张在原范围内继续使用，属于防御性抗辩；商标法第三十二条针对以不正当手段抢先注册他人已使用并有一定影响商标的情形，提供异议或无效等主动确权路径。"),
        ("附加区别标识由谁提出？", "依据《商标法》第五十九条第三款，注册商标专用权人可以要求原使用人在原使用范围内继续使用时附加适当区别标识，具体标识方式应结合商品与渠道实际协商确定。"),
    ],
    "news/n102.html": [
        ("高新技术企业认定中60%的口径是什么？", "依据《高新技术企业认定管理办法》（国科发火〔2016〕32号）第十一条第（六）项，近一年高新技术产品（服务）收入占企业同期总收入的比例不低于60%，具体收入归集口径以认定管理工作指引及中介机构鉴证为准。"),
        ("高新技术企业资格有效期多久？", "依据该办法第九条，通过认定的高新技术企业，其资格自颁发证书之日起有效期为三年；第十条规定自证书颁发之日所在年度起享受税收优惠。"),
        ("申报时要提交哪些与收入相关的材料？", "第十二条要求提交经具有资质的中介机构出具的企业近三个会计年度研究开发费用和近一个会计年度高新技术产品（服务）收入专项审计或鉴证报告，并附研究开发活动说明材料。"),
        ("受让的知识产权能否支撑高新技术产品收入？", "第十一条第（二）项允许企业通过自主研发、受让、受赠、并购等方式获得知识产权所有权，但前提是它对主要产品（服务）在技术上发挥核心支持作用。"),
    ],
    "news/n103.html": [
        ("什么是专利无效宣告？", "依据《中华人民共和国专利法》第四十五条，自公告授予专利权之日起，任何单位或者个人认为该专利权的授予不符合本法有关规定的，可以请求国务院专利行政部门宣告该专利权无效。"),
        ("对无效决定不服怎么办？", "依据第四十六条，对宣告专利权无效或者维持专利权的决定不服的，可以自收到通知之日起三个月内向人民法院起诉，人民法院应通知对方当事人作为第三人参加诉讼。"),
        ("专利权被宣告无效后有什么后果？", "第四十七条规定宣告无效的专利权视为自始即不存在，但对宣告前已执行的判决、调解书、处理决定及已履行的许可和转让合同不具有追溯力，恶意造成损失或明显违反公平原则的除外。"),
        ("专利保护范围以什么为准？", "第六十四条规定发明或实用新型专利权的保护范围以其权利要求的内容为准，说明书及附图可以用于解释权利要求的内容。"),
    ],
    "news/n100.html": [
        ("什么是外国优先权？", "依据《专利法》第二十九条，申请人就相同主题的发明或实用新型在外国第一次提出申请之日起十二个月内、或就相同主题的外观设计在外国第一次提出申请之日起六个月内，又在中国提出申请的，可依协议、条约或互惠原则享有优先权。"),
        ("本国优先权的期限是多少？", "申请人自发明或实用新型在中国第一次提出申请之日起十二个月内，或自外观设计在中国第一次提出申请之日起六个月内，又就相同主题向国务院专利行政部门提出申请的，可以享有优先权。"),
        ("在先论文公开能作为优先权基础吗？", "不能。优先权以在先专利申请为基础，论文公开不构成可主张优先权的在先申请，且可能影响新颖性，应以现行规定和个案审查为准。"),
        ("优先权需要办什么手续？", "通常需在申请时提出书面声明，并在规定期限内提交在先申请文件副本，具体期限与材料以国家知识产权局现行规定为准。"),
    ],
    "news/n101.html": [
        ("商标质押的质权什么时候设立？", "依据《民法典》第四百四十四条，以注册商标专用权等知识产权中的财产权出质的，质权自办理出质登记时设立，仅签订质押合同并不等于质权设立。"),
        ("质押后商标还能许可他人使用吗？", "原则上不得转让或许可他人使用，但经出质人与质权人协商同意的除外；转让或许可所得价款应向质权人提前清偿债务或者提存。"),
        ("申请中的商标能办理质押吗？", "可出质的是可以转让的注册商标专用权，申请中商标尚未获准注册，一般不能直接作为质押标的，须以现行登记状态为准。"),
        ("商标质押适合哪些企业？", "适合以品牌为核心资产、需要流动资金或增信的企业，例如制造企业和消费品企业，具体可行性取决于商标权属、状态与债权人要求。"),
    ],
    "news/n97.html": [
        ("什么是地理标志证明商标？", "依据《商标法》第三条与第十六条，证明商标由具监督能力的组织控制、供组织外单位或个人使用，用以证明商品原产地或特定品质；地理标志指标示商品来源于某地区、其质量主要由该地区自然或人文因素决定的标志。"),
        ("谁能申请地理标志证明商标？", "通常由具检测监督能力的行业协会、商会或经授权的组织提出，单个生产者一般为使用人而非注册人；申请时应说明产区范围与特定品质。"),
        ("注册后当地企业能随便使用吗？", "不可以。使用人需符合管理规则并经注册人审核，未经许可使用可能构成商标侵权，规范标注专用标志也应按现行规定执行。"),
        ("申请要准备哪些关键材料？", "主体资格证明、商标图样、使用管理规则，以及说明地理标志客观存在与特定品质的材料，如产区范围、传统工艺记载或检测报告，重点是讲清产地、品质与监督的对应关系。"),
    ],
    "news/n98.html": [
        ("驰名商标是评出来的称号吗？", "不是。《商标法》第十四条规定，驰名商标应当根据当事人的请求，作为处理涉及商标案件需要认定的事实进行认定，遵循按需认定、个案认定与被动保护原则。"),
        ("认定驰名商标看哪些因素？", "商标法第十四条列出五项：相关公众的知晓程度、商标使用的持续时间、宣传工作的持续时间程度和地理范围、作为驰名商标受保护的记录，以及其他驰名因素。"),
        ("包装上能印「驰名商标」吗？", "不能。商标法第十四条第五款禁止生产、经营者将「驰名商标」字样用于商品、包装、容器以及广告宣传、展览等商业活动。"),
        ("跨类保护需要什么条件？", "就不相同或不类似商品，复制、摹仿或翻译他人已在中国注册的驰名商标，误导公众并可能致使其利益受损的，不予注册并禁止使用，需以知名度与误导可能性的证据为基础。"),
    ],
    "news/n95.html": [
        ("什么是同日双申？", "同一申请人在同一申请日就同样发明创造既申请实用新型又申请发明。依据专利法实施细则第四十七条，应在申请时分别说明已就同样发明创造申请另一专利；未说明的按专利法第九条第一款处理。"),
        ("为什么最后要放弃一项？", "因为同样的发明创造只能授予一项专利权。作出说明的，发明申请经审查没有驳回理由时，审查部门会通知申请人在规定期限内声明放弃实用新型专利权，声明放弃后才授予发明专利权。"),
        ("2026年审查指南修改有什么影响？", "修改专利审查指南的决定自2026年1月1日起施行，相关规定适用于所有在审案件。同日双申案件在发明授权阶段通常不能再靠修改权利要求避免重复授权，而应按规定办理放弃手续。"),
        ("放弃后发明保护期从何时算？", "发明专利权期限按专利法规定自申请日起计算；实用新型专利权自公告授予发明专利权之日起终止，企业应以授权公告与放弃声明为准更新权利台账。"),
    ],
    "news/n93.html": [
        ("不登记软件著作权，软件还有著作权吗？", "有。《计算机软件保护条例》第十四条规定，软件著作权自软件开发完成之日起产生，登记为自愿，主要作用是为权属争议提供初步证明。"),
        ("软著登记的源代码要提交多少？", "中国版权保护中心公开的填报说明要求，源代码和文档一般各提交前后连续30页，每页不少于50行，不足60页的全部提交；源代码中不宜出现无关的第三方标识或开源协议声明。"),
        ("委托开发的软件著作权归谁？", "归属按委托合同约定，没有明确约定的归受托人；合作开发的由著作权人共同申请，通常需提交合作协议约定权属。"),
        ("软件著作权的保护期有多长？", "按《计算机软件保护条例》第十四条，自然人的保护期为终生及死亡后50年，法人或其他组织为50年，截止于软件首次发表后第50年的12月31日，开发完成后50年内未发表的不再保护。"),
    ],
    "news/n96.html": [
        ("费减能减哪些费用？", "依据专利收费减缴办法（财税〔2016〕78号），可减缴申请费（不含公布印刷费、申请附加费）、发明专利申请实质审查费、复审费，以及授权当年起十年内的年费。"),
        ("85%和70%怎么区分？", "申请人或专利权人为个人、单位的减缴85%；两个以上个人、单位共同申请或共有的减缴70%。共有关系会直接影响减缴幅度。"),
        ("申请费减要什么条件？", "个人上年度月均收入低于5000元、即年收入低于6万元；企业上年度应纳税所得额低于100万元；事业单位、社会团体、非营利性科研机构也可申请，共同申请人应分别符合条件。"),
        ("备案通过就自动减缴吗？", "不是。备案只是取得资格，还需在具体费用缴纳时提出减缴请求，且请求最迟应在缴费期限届满日两个半月之前提出。"),
    ],
    "news/n94.html": [
        ("外观设计专利保护的是什么？", "《专利法》第二条第四款规定，外观设计是对产品整体或者局部的形状、图案或者其结合以及色彩与形状、图案的结合所作出的富有美感并适于工业应用的新设计。"),
        ("外观专利附图要提交哪些视图？", "通常应提交能清楚显示设计要点的图片或照片，一般包括主视图、后视图、左视图、右视图、俯视图、仰视图，必要时补充立体图；对称或无设计要点的面可在简要说明中声明省略。"),
        ("产品只改了局部能单独申请吗？", "可以。现行专利法已把局部外观设计纳入保护，申请时以实线表示要求保护的部分、虚线表示不要求保护的部分，具体以专利审查指南要求为准。"),
        ("简要说明需要写哪些内容？", "一般包括产品名称、用途、设计要点，并指定一幅最能表明设计要点的图片或照片；成套产品还应说明成套包含的件数及最能表明设计要点的一件。"),
    ],
    "news/n91.html": [
        ("专利侵权赔偿按什么顺序计算？", "《专利法》第七十一条规定，先按权利人实际损失或侵权人获利确定，二者难以确定时参照专利许可使用费的倍数，仍难以确定的由法院在三万元以上五百万元以下酌定，并另行计入合理开支。"),
        ("什么情况能主张惩罚性赔偿？", "对故意侵犯专利权、情节严重的，可以在按上述方法确定数额的一倍以上五倍以下确定赔偿；公开裁判中，曾因同类侵权被处理后再次实施的，常被认定具备故意与情节严重。"),
        ("拿不到对方的账簿怎么办？", "权利人已尽力举证而账簿资料主要由侵权人掌握时，法院可责令侵权人提供；拒不提供或提供虚假资料的，法院可参考权利人的主张和证据判定赔偿数额。"),
        ("专利侵权诉讼时效是多久？", "《专利法》第七十四条规定，侵犯专利权的诉讼时效为三年，自权利人或者利害关系人知道或者应当知道侵权行为以及侵权人之日起计算。"),
    ],
    "news/n92.html": [
        ("什么是一标多类申请？", "依据《商标法》第二十二条第二款，申请人可以通过一份申请就多个类别的商品申请注册同一商标，各类别按《类似商品和服务区分表》的序号分别填报项目。"),
        ("一标多类能省多少费用？", "官费会随类别数量叠加，节省的是重复提交的基础服务费与时间，并非每个类别的官费都免除，应按实际经营与合理防御确定类别范围。"),
        ("部分类别被驳回怎么办？", "多类别申请若在部分类别上被驳回，通常需办理分割，把原申请拆成继续审查与已驳回两部分，其余类别继续审查。"),
        ("一标多类日后维权的证据怎么准备？", "遇到连续三年不使用被撤销主张时，权利人要在每个类别上分别提供使用证据，不能用单一类别的销售凭证覆盖全部类别。"),
    ],
    "news/n89.html": [
        ("高新技术企业认定中知识产权怎么分类？", "《高新技术企业认定管理工作指引》采用分类评价：发明专利、植物新品种、集成电路布图设计专有权等按Ⅰ类评价；实用新型、外观设计、软件著作权等（不含商标）按Ⅱ类评价。"),
        ("Ⅱ类知识产权为什么只能使用一次？", "指引明确规定，按Ⅱ类评价的知识产权在申请高新技术企业时仅限使用一次，因此重新认定时需要新的知识产权支撑，不能重复使用同一件实用新型或软著计分。"),
        ("知识产权权属有要求吗？", "指引要求知识产权权属人应为申请企业；有多个权属人时，只能由一个权属人在申请时使用，受让等方式取得的应提供完整变更备案证明。"),
        ("专利还没授权能用于申报吗？", "申请认定时专利的有效性，以企业申请认定前获得授权证书或授权通知书并能提供缴费收据为准，仅有受理通知通常不足以证明有效性。"),
    ],
    "news/n90.html": [
        ("发明或实用新型专利权的保护范围以什么为准？", "《中华人民共和国专利法》第六十四条规定，发明或者实用新型专利权的保护范围以其权利要求的内容为准，说明书及附图可以用于解释权利要求的内容。"),
        ("权利要求书有哪些撰写要求？", "专利法第二十六条第四款要求，权利要求书应当以说明书为依据，清楚、简要地限定要求专利保护的范围；独立权利要求还应记载解决技术问题的必要技术特征。"),
        ("申请过程中修改权利要求有限制吗？", "专利法第三十三条规定，对发明和实用新型专利申请文件的修改不得超出原说明书和权利要求书记载的范围，这条不超范围原则贯穿审查与答复全过程。"),
        ("说明书里写了但权利要求没写的内容受保护吗？", "一般不受保护，因为保护范围以权利要求内容为准，说明书与附图仅用于解释权利要求，关键技术特征应写入权利要求。"),
    ],
    "news/n87.html": [
        ("新修订的商标法什么时候施行？", "十四届全国人大常委会第二十三次会议于2026年6月26日表决通过新修订的商标法，自2027年1月1日起施行，这是商标法施行四十多年来首次全面修订。"),
        ("这次修订在注册环节有哪些变化？", "新法增设“商标注册的条件”专章，明确不以使用为目的、且明显超出正常生产经营需要申请商标注册的，不予注册，把分散的注册条件集中规定并完善。"),
        ("误导公众使用注册商标会面临什么处罚？", "由负责商标执法的部门责令限期改正；违法经营额五万元以上的，可处违法经营额五倍以下罚款；没有违法经营额或者不足五万元的，可处二十五万元以下罚款，任何单位或个人有权投诉举报。"),
        ("商标代理机构有什么新要求？", "新法规定商标代理机构应将本机构及商标代理从业人员的相关信息报国务院商标管理部门备案，各级商标管理、执法部门加强管理。"),
        ("出海企业如何在境外证明商标知名度？", "在境外商标注册审查审理或处理商标案件过程中，需要证明商标在中国境内为相关公众所熟知的，当事人可以请求国务院商标管理部门依照规定对驰名情况作出确认。"),
    ],
    "news/n88.html": [
        ("什么是反不正当竞争法上的商业秘密？", "该法第十条规定，商业秘密是不为公众所知悉、具有商业价值并经权利人采取相应保密措施的技术信息、经营信息等商业信息，三个条件须同时具备。"),
        ("客户名单能作为商业秘密保护吗？", "单纯汇总姓名与电话通常难以获得保护；若能证明名单包含非公开渠道无法直接获取的采购习惯、价格区间、决策链等深度信息，且企业采取了相应保密措施，则有主张空间。"),
        ("侵犯商业秘密的行为有哪几类？", "第十条列明以盗窃、贿赂、欺诈、胁迫、电子侵入等不正当手段获取，披露使用或允许他人使用，违反保密义务披露使用，以及教唆、引诱、帮助他人违反保密义务四类。"),
        ("新法对举证责任做了什么调整？", "第三十九条规定，权利人提供初步证据证明已采取保密措施且合理表明被侵犯后，涉嫌侵权人应证明该信息不属于商业秘密；有渠道或机会获取且信息实质相同等情形的，涉嫌侵权人应证明不存在侵犯行为。"),
        ("发现客户资料被带走，第一步该做什么？", "先固定证据，包括系统访问日志、导出记录、邮件往来与客户联系时间线，再评估申请行为保全或提起诉讼，具体路径以办案机关要求为准。"),
    ],
    "news/n81.html": [
        ("现行商标异议期是多久？", "现行《中华人民共和国商标法》（2019年修正）第三十三条规定，对初步审定公告的商标，自公告之日起三个月内可以提出异议。2026年修订的商标法自2027年1月1日起施行，第三十六条将异议期调整为两个月。"),
        ("初审公告后企业要不要做监测？", "需要。公告期不是单纯等待期，企业应记录公告日期、指定联系人，并定期核对是否存在近似商标公告或他人异议，以便有足够时间整理证据。"),
        ("异议答辩需要准备哪些材料？", "通常围绕争议焦点准备在先权利证明、设计或使用时间证据、合同发票、电商页面与广告记录等，材料应能相互印证并按时间顺序归档。"),
        ("不予注册决定还有救济路径吗？", "现行商标法第三十五条规定，被异议人不服不予注册决定的，可以自收到通知之日起十五日内申请复审；具体程序以案件所处时点有效的法律和主管部门通知为准。"),
    ],
    "news/n82.html": [
        ("哪些专利案件可以请求优先审查？", "依据《专利优先审查管理办法》第二条，实质审查阶段的发明专利申请、实用新型和外观设计专利申请、三种专利申请的复审案件及三种专利的无效宣告案件适用该办法。"),
        ("优先审查需要哪些基本材料？", "请求优先审查的专利申请应采用电子申请方式，一般需提交优先审查请求书、现有技术或现有设计信息材料和相关证明文件；除办法第三条第五项情形外，请求书应由国务院相关部门或省级知识产权局签署推荐意见。"),
        ("同意优先审查后多久结案？", "办法第十条规定，发明专利申请在四十五日内发出第一次审查意见通知书并在一年内结案；实用新型和外观设计专利申请两个月内结案；复审案件七个月内结案。"),
        ("哪些情况会停止优先审查？", "办法第十二条列明申请人逾期答复、提交虚假材料、获得同意后作特定修改以及被发现属于非正常专利申请等情形，国家知识产权局可以停止优先审查并按普通程序处理。"),
    ],
    "news/n79.html": [
        ("驳回和视为撤回有什么区别？", "视为撤回通常是未在指定期限内答复审查意见造成的程序性后果；驳回决定是审查后认为申请不符合授权条件的实体结论。前者需按规定办理恢复，后者可在收到通知之日起三个月内请求复审。"),
        ("专利驳回复审的期限从什么时候算？", "依据《中华人民共和国专利法》第四十一条，自收到驳回决定通知之日起三个月内可以请求复审。企业应在通知送达当日登记日期，避免内部流转占用期限。"),
        ("复审时可以补充新内容吗？", "不能超出原说明书和权利要求书记载的范围。《中华人民共和国专利法》第三十三条对修改范围有明确限定，申请时未记载的技术效果和参数不能事后补入。"),
        ("复审决定不服还能起诉吗？", "可以。申请人可自收到复审决定通知之日起三个月内向人民法院提起诉讼，程序按现行规定办理。"),
    ],
    "news/n80.html": [
        ("研发费用占比的三档标准是多少？", "依据国科发火〔2016〕32号第十一条，最近一年销售收入小于5000万元（含）的企业不低于5%，5000万元至2亿元（含）的企业不低于4%，2亿元以上的企业不低于3%。"),
        ("境内研发费用占比有什么要求？", "同一条款要求在中国境内发生的研究开发费用总额占全部研究开发费用总额的比例不低于60%，委托境外研发的费用应单独核算。"),
        ("科技人员占比怎么算？", "企业从事研发和相关技术创新活动的科技人员占当年职工总数的比例不低于10%，人员名单、岗位与社保记录应能相互印证。"),
        ("研发费用归集需要哪些材料？", "通常按项目建立辅助账，留存人员人工、直接投入、折旧摊销、设计试验与委托研发等费用的合同、发票、领用记录与工时材料，具体以管理工作指引和主管部门要求为准。"),
    ],
    "news/n77.html": [
        ("专利授权后为什么还要年年缴年费？", "依据《中华人民共和国专利法》第四十三条、第四十四条，专利权人应自授权当年起缴纳年费，未按规定缴纳的，专利权在期限届满前终止。年费是维持专利权有效的法定条件。"),
        ("年费漏缴后补救期限有多长？", "按国家知识产权局公开缴费规则，授权当年以后的年费可以在期满之日起六个月内补缴；超过规定期限不足一个月的不缴滞纳金，超过一个月按5%至25%五档计收滞纳金，年费与滞纳金应在对应时段内一并缴足。"),
        ("专利权终止后还能恢复吗？", "可以但有期限。依据《中华人民共和国专利法实施细则》第六条，因不可抗拒事由延误的，自障碍消除之日起两个月内且自期限届满之日起两年内可请求恢复；因其他正当理由延误的，自收到通知之日起两个月内可请求恢复。"),
        ("恢复权利需要多少费用？", "按公开收费标准，恢复权利请求费为每件1000元；因年费或滞纳金逾期造成专利权终止的，在恢复程序中除补缴年费外，还需补缴全额年费25%的滞纳金。具体以国家知识产权局现行规定为准。"),
        ("有哪些情形最容易漏缴年费？", "专利分散在不同申请年份、缴费日各不相同，缺少统一台账；人员流动时交接不完整，提醒机制随人走。建议按申请号建立清单，设置提前一个月的提醒，并在人员变动时强制交接。"),
    ],
    "news/n78.html": [
        ("专利登记在创始人个人名下能用于高企申报吗？", "不能直接使用。《高新技术企业认定管理工作指引》（国科发火〔2016〕195号）明确，知识产权权属人应为申请企业，法定代表人、股东或内部员工的知识产权不能视为申请企业拥有。"),
        ("独占许可的专利还算不算企业的知识产权？", "不算。2016年修订的《高新技术企业认定管理办法》（国科发火〔2016〕32号）取消了独占许可方式。要用到个人名下专利，通常需先办理转让，把专利权人变更到申请企业名下。"),
        ("Ⅰ类与Ⅱ类知识产权有什么区别？", "发明专利（含国防专利）、植物新品种、国家新药、集成电路布图设计专有权等按Ⅰ类评价；实用新型、外观设计、软件著作权等（不含商标）按Ⅱ类评价。Ⅰ类在有效期内可重复使用，Ⅱ类按知识产权评分仅限使用一次。"),
        ("多项共有知识产权能由几家企业同时用于高企申报吗？", "只能由一家使用。在申请高企及资格存续期内，知识产权有多个权属人的，只能由一个权属人在高企申请时使用该知识产权，共有各方应提前协商确定。"),
        ("高新技术企业资格有效期多久？", "依据《高新技术企业认定管理办法》，通过认定的高新技术企业资格自颁发证书之日起有效期为3年。企业获得资格后，还应按规定每年填报知识产权、科技人员、研发费用等年度发展情况报表。"),
    ],
    "news/n75.html": [
        ("什么是专利权评价报告？", "专利权评价报告是国务院专利行政部门对实用新型或者外观设计专利进行检索、分析和评价后作出的文件，供法院、管理专利工作的部门及当事人判断权利稳定性时参考，不改变专利权效力。"),
        ("发明专利需要出具专利权评价报告吗？", "一般不需要。专利法第四十条规定发明经实质审查后授权，评价报告制度针对经初步审查授权的实用新型和外观设计专利。"),
        ("哪些情况下会被要求出具评价报告？", "专利法第六十六条规定，专利侵权纠纷涉及实用新型或外观设计专利的，人民法院或者管理专利工作的部门可以要求权利人或者利害关系人出具评价报告作为证据。"),
        ("评价报告结论不理想，专利还有效吗？", "仍然有效。评价报告不是无效决定，专利权在依法被宣告无效前继续有效；但企业应据此调整维权、许可或融资策略，并评估是否补充证据。"),
        ("什么时候申请评价报告比较合适？", "建议在准备投诉、起诉、许可谈判或质押融资之前提出申请，留出办理时间；临近程序节点再补，容易因材料不齐影响节奏。"),
    ],
    "news/n76.html": [
        ("注册商标变更地址需要重新申请吗？", "不需要重新申请注册。依据商标法第四十一条，注册商标需要变更注册人名义、地址或者其他注册事项的，应当提出变更申请，经核准后予以公告。"),
        ("商标续展的期限怎么规定？", "商标法第四十条规定，期满前十二个月内可办理续展；期间未能办理的，给予六个月宽展期，每次续展注册的有效期为十年。"),
        ("连续三年不使用会被撤销吗？", "商标法第四十九条规定，注册商标没有正当理由连续三年不使用的，任何单位或者个人可以申请撤销，注册人可提交使用证据进行答辩。"),
        ("变更地址后通知还会寄到旧地址吗？", "主管部门按登记的注册人地址寄送相关文书，未及时办理变更会带来送达风险，应在搬迁或更名后尽早提出申请。"),
        ("使用证据要保留哪些材料？", "可保留带有商标标识的销售合同、发票、产品包装照片、电商页面与广告投放记录，注意时间、标识与核定商品服务相对应。"),
    ],
    "news/n74.html": [
        ("国内注册的商标在海外能用吗？", "不能自动使用。商标权具有地域性，在中国注册的商标排他效力只覆盖境内。多数国家实行申请在先原则，需要在目标国家另行提交申请。"),
        ("出海商标布局要覆盖哪些内容？", "建议建立国家、标识、类别三维矩阵：国家区分立即进入、计划进入与持续监测；标识覆盖中英文、图形、组合及当地语言译名；类别区分主营、关联与防御。"),
        ("马德里体系是不是一张全球商标证？", "不是。马德里覆盖一百三十多个国家和地区，但其国际注册在五年内依附于国内基础商标，基础商标失效会影响各指定国注册；核心市场通常还需叠加单一国家注册。"),
        ("发现海外商标被抢注怎么办？", "先看抢注处于审查、公告还是已注册阶段，再选择异议、无效宣告、撤三或谈判等路径。发现越早，可选程序越多、成本越低，应同步固定在先使用证据。"),
        ("优先权能代替提前布局吗？", "不能。巴黎公约的六个月优先权可以锁定较早申请日，但不保证目标国核准，也不能替代公开前的检索与风险评估。"),
    ],
    "news/n72.html": [
        ("什么是专利开放许可？", "依据专利法第五十条，专利权人自愿以书面方式声明愿意许可任何单位或个人实施其专利，并明确许可使用费的支付方式与标准，经国务院专利行政部门公告后实行开放许可。任何人按公告条件通知专利权人并支付许可费，即获得实施许可。"),
        ("实用新型和外观设计声明开放许可要提交什么材料？", "专利法第五十条明确，就实用新型、外观设计专利提出开放许可声明的，应当提供专利权评价报告。声明前应先完成评价报告准备。"),
        ("开放许可期间专利年费有优惠吗？", "有。专利法第五十一条规定，开放许可实施期间，对专利权人缴纳专利年费相应给予减免，符合条件的企业可向主管部门核实具体减缴标准。"),
        ("专利权人能撤回开放许可声明吗？", "可以，但须以书面方式提出并由国务院专利行政部门予以公告。声明被公告撤回，不影响在先已经给予的开放许可的效力。"),
        ("开放许可和独占许可有什么区别？", "开放许可面向不特定对象公开挂牌，专利权人不得就该专利给予独占或排他许可；独占许可则是把实施权独家授予特定被许可人，两者交易结构不同。"),
    ],
    "news/n73.html": [
        ("什么是“不以使用为目的的恶意商标注册申请”？", "依据《商标审查审理指南》，指申请人并非基于生产经营需要而提交大量商标注册申请，缺乏真实使用意图，不正当占用商标资源、扰乱商标注册秩序的行为。"),
        ("商标法哪一条规定了这类申请应当驳回？", "2019年4月23日修改的《中华人民共和国商标法》第四条第一款规定，“不以使用为目的的恶意商标注册申请，应当予以驳回”。"),
        ("防御性注册商标会被认定为恶意吗？", "《商标审查审理指南》明确两种不适用第四条的例外：基于防御目的申请与核心品牌相同或近似的商标；为具有现实预期的未来业务预先适量申请商标。但超出合理必要的大量申请仍可能被认定恶意。"),
        ("申请商标时必须提交使用证据吗？", "依据商标法的注册取得原则，提交申请一般不要求提供使用证据或说明使用意图。规则针对的是大量申请、缺乏真实使用意图、扰乱注册秩序的行为，正常经营需要的申请不受影响。"),
        ("收到“不以使用为目的”的驳回怎么办？", "先核对驳回引用的是绝对理由还是相对理由，评估是否存在真实使用意图与业务规划证据，必要时在法定期限内申请驳回复审，或按真实需求重新分批布局。"),
    ],

    "news/n70.html": [
        ("什么是职务发明创造？", "依据《中华人民共和国专利法》第六条，执行本单位任务或者主要利用本单位物质技术条件完成的发明创造为职务发明，申请专利的权利属于单位；对主要利用单位物质技术条件的情形，单位与发明人可书面约定权属。"),
        ("离职多久内作出的发明还可能归原单位？", "《中华人民共和国专利法实施细则》第十三条规定，劳动、人事关系终止后1年内作出的、与其在原单位承担的本职工作或原单位分配的任务有关的发明创造，属于职务发明。判断是否相关是关键，并非只看申请时间。"),
        ("最高法指导案例158号讲了什么？", "该案中研发人员离职不到3个月即申请与原单位研发任务相关的专利，法院一审、二审均确认专利权归原单位，最高人民法院再审裁定驳回申请，体现离职后一年内相关性标准的具体适用。"),
        ("员工用自己的电脑和资料研发，还算职务发明吗？", "要区分是否属于执行本单位任务或主要利用本单位物质技术条件。若技术方案与本职工作或分配任务相关，即使部分使用个人设备，仍可能被认定为职务发明；反之，能证明完全独立研发且未使用单位资源的，可主张非职务发明。"),
        ("企业怎样降低专利权属争议风险？", "留存立项与任务文件、实验原始数据与设计版本、离职交接与在研技术确认书，并在劳动合同或研发协议中明确成果归属与保密义务。东莞专利申请前完成权属梳理，比事后争议更划算。"),
    ],
    "news/n71.html": [
        ("什么是专利法上的创造性？", "《中华人民共和国专利法》第二十二条规定，创造性是指与现有技术相比，发明具有突出的实质性特点和显著的进步，实用新型具有实质性特点和进步，判断基准是申请日以前为公众所知的技术。"),
        ("三步法判断创造性具体指什么？", "通常指确定最接近的现有技术、确定区别特征和实际解决的技术问题、判断本领域技术人员是否有技术启示将区别特征应用到最接近现有技术中，答复时应沿此路径组织意见陈述。"),
        ("审查意见说多项技术可以组合，怎么答复？", "可从组合是否存在技术障碍、现有技术是否有相反启示、组合后能否达到本申请技术效果等方面说明，并辅以可比较的数据，避免只做结论性反驳。"),
        ("产品卖得好能证明创造性吗？", "市场表现可作为辅助佐证，但不能替代技术层面的非显而易见性论证。创造性仍要回到区别特征与技术效果的因果关系上，用可核验的数据说话。"),
        ("答复审查意见需要注意什么程序问题？", "留意答复期限，逾期未答复可能导致申请被视为撤回；需要补充实验数据的，应确保数据能够证明原申请文件已记载的技术方案，不能超范围添加新的技术内容。"),
    ],
    "news/n68.html": [
        ("什么是高新技术企业认定中的Ⅰ类知识产权？", "发明专利（含国防专利）、植物新品种、国家级农作物品种、国家新药、国家一级中药保护品种、集成电路布图设计专有权等按Ⅰ类评价。数量指标中1项及以上可得7至8分，且在有效期内可以重复使用。"),
        ("Ⅱ类知识产权只能用一次吗？", "在创新能力知识产权评价中仅限使用一次。实用新型、外观设计、软件著作权（不含商标）按Ⅱ类评价，5项及以上得5至6分；但仍可与研发项目、高新技术产品和成果转化材料关联。"),
        ("研发费用占销售收入的比例要求是多少？", "最近一年销售收入小于5000万元（含）不低于5%，5000万元至2亿元（含）不低于4%，2亿元以上不低于3%；境内研发费用占全部研发费用不低于60%。"),
        ("2026年东莞高企申报分几批？", "据东莞市科学技术局通知，全年分3批次，每家企业只能申报1次；企业提交截止日分别为6月26日、7月27日、8月27日，市级推荐截止日分别为7月27日、8月27日、9月28日。"),
        ("法定代表人的专利能用于公司申报吗？", "不能。知识产权权属人应为申请企业；法定代表人、股东或员工的专利需先办理转让至公司名下，转让手续需要时间，应提前规划。"),
    ],
    "news/n69.html": [
        ("什么是PCT国际专利申请？", "依据《专利合作条约》提交的国际申请。中国于1994年1月1日加入PCT，国家知识产权局可作为受理局；一份国际申请可在多个缔约国产生效力，但授权仍由各国专利局独立决定。"),
        ("PCT途径与巴黎公约途径有什么区别？", "巴黎公约途径需在优先权日起12个月内分别向目标国提交申请；PCT途径可在12个月内提交一份国际申请，并通常自优先权日起30个月内再决定进入哪些国家，多出一段决策与筹资时间。"),
        ("外观设计专利能走PCT途径吗？", "不能。PCT适用于发明与实用新型，外观设计需通过巴黎公约途径或逐一国家渠道办理。"),
        ("马德里商标国际注册的前提是什么？", "须以国内基础注册或基础申请为前提，在中国通常为商标注册证或商标受理通知书；国际申请的图样、类型、颜色及商品范围不得超出基础申请。"),
        ("什么是中心打击？", "国际注册之日起5年内，若国内基础注册被撤销、无效或基础申请未获核准，其效力将及于所有指定缔约方，国际注册随之失效。"),
    ],
    "news/n65.html": [
        ("产品出海前要做哪些知识产权排查？", "按目标国做专利检索与自由实施分析，重点核查结构、功能、工艺与关键技术特征；核心品牌尽早申请海外商标；包装、图片、说明书等素材的著作权问题也要一并排查。"),
        ("用了成熟技术路线还会有专利风险吗？", "会。专利侵权判断看具体权利要求，产品整体看似不同，某项技术特征仍可能落入他人专利范围，应用层技术与外观细节都值得关注。"),
        ("收到海外资金限制或诉讼通知怎么办？", "先固定证据，再判断案件性质，评估是否答辩、能否申请解封、应抗辩还是和解，不能只凭平台通知下结论，更不应默认不应诉就没事。"),
        ("商标在海外被抢注了还有救吗？", "可根据目标国规则考虑无效宣告、撤三或商业谈判回购等路径，并同步做防御性布局。不同国家规则不同，建议尽早咨询专业机构。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助企业梳理海外商标布局、开展出海前的知识产权风险排查，并给出贴合目标市场的建议。"),
    ],
    "news/n66.html": [
        ("什么是惩罚性赔偿？", "对故意侵权且情节严重的行为，可在按实际损失、侵权获利或许可费倍数确定的基数之上，加倍确定赔偿数额，以惩戒和威慑恶意侵权。"),
        ("技术秘密案为什么按项目取酬算赔偿？", "法院认为，利用他人技术秘密才获得项目机会时，技术提供方在项目中的取酬数额可视为技术秘密商业价值的反映，据此认定侵权获利。"),
        ("换公司主体再侵权能规避责任吗？", "不能。和解承诺后再换主体实施同类侵权，会被认定为故意侵权、情节严重，反而成为适用惩罚性赔偿的重要依据。"),
        ("把近似标识登记成企业字号合规吗？", "不合规。将与他人注册商标近似的标识作为字号登记，即使规范使用全称仍不足以避免混淆的，也可能构成不正当竞争。"),
        ("企业日常该做哪些证据准备？", "妥善保管权属证书、保密协议、合作往来记录，发现侵权线索及时固定与公证，维权时才有可用于计算赔偿的证据基础。"),
    ],
    "news/n67.html": [
        ("专利转化运用三年专项行动成效如何？", "期间全国专利转让许可备案达一百四十五点八万次，较专项行动前增长48%；高校、科研机构发明专利产业化率也分别提升。"),
        ("高校专利产业化率低说明什么？", "说明大量专利仍处沉睡状态，成果质量与市场需求之间还有距离，同时也意味着企业通过许可、转让获取技术的空间较大。"),
        ("什么是数据知识产权登记？", "是对企业合法持有的数据集进行确权登记，形成可用于许可、质押融资与交易的凭证。广东已有数千件证书落地，并实现了质押融资。"),
        ("中小企业的数据也能登记吗？", "可以。销售数据、检测数据、产业数据等都可能成为登记对象，关键在于数据来源合法、权属清晰，具体以当地登记规则为准。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，围绕专利布局、知识产权托管与转化运用提供一对一服务，帮助企业梳理存量专利与数据资产。"),
    ],
    "news/n60.html": [
        ("广东知识产权十五五规划的核心目标是什么？", "规划提出每万人口高价值发明专利拥有量提高到45件以上、PCT国际专利累计申请量超44.6万件、专利密集型产业增加值占地区生产总值比重提高到19.5%以上，推动从重数量转向提质量。"),
        ("高价值发明专利和普通专利有什么区别？", "高价值发明专利更强调技术含量与市场价值，能支撑产品、市场和融资，而不是单纯追求申请数量。企业应围绕核心技术和主力产品布局。"),
        ("东莞外向型企业为什么要重视海外专利布局？", "产品出口到哪里、竞争对手在哪里，专利保护就应跟到哪里。提前在目标市场布局，可避免产品出海后因缺少当地保护而陷入被动。"),
        ("专利转让许可超80万次释放什么信号？", "说明知识产权运用被摆到更重要的位置。企业可通过许可、转让、质押融资等方式盘活专利，高校与科研机构的成果转化也会带来新机会。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助企业梳理专利存量、规划海外布局、做好成果转化与申报衔接，把规划方向变成企业自身的行动表。"),
    ],
    "news/n61.html": [
        ("这份通知针对什么问题？", "通知针对不良中介机构影响优质中小企业培育认定的问题，从认定管理、服务引导、数据核验、联合执法、创新管理机制五方面提出要求。"),
        ("什么是双随机审核？", "指随机抽取专家组成评审组、即时随机派发审核任务的方式，且不得把审核工作委托给从事相关申报中介服务的机构，以减少人为干扰。"),
        ("申报材料造假会有什么后果？", "对存在数据材料造假情形的企业，取消认定且三年内不得再次申报；不良中介机构典型案例也将在梯度培育平台通报。"),
        ("企业选择申报服务机构要注意什么？", "要看机构资质与口碑，明确服务边界。任何机构都不能对认定结果作出保证性承诺，凡以保证结果招揽业务的都要保持警惕。"),
        ("企业该如何应对审核趋严？", "把功夫下在平时：知识产权按经营节奏持续布局，研发、财税数据做好归集与相互印证，确保材料真实、可追溯，不搞申报前突击。"),
    ],
    "news/n62.html": [
        ("图形商标智能比对准确率提升意味着什么？", "意味着在先标识被检出的概率提高，靠改动笔画、替换颜色规避近似的做法空间变小，企业注册前的近似查询更要做得扎实。"),
        ("商标注册前查询应该怎么做？", "建议从文字音形义、图形整体构图与显著部分、文字与图形组合印象三个层面比对，并在主要类别和相关类别都做检索。"),
        ("新修订商标法有哪些变化？", "新增动态标志作为可注册商标要素，以适应数字化传播需求，将于2027年1月起施行；企业可提前梳理动效类品牌资产。"),
        ("人工智能能直接决定商标能否注册吗？", "不能。智能比对提高的是检索效率与准确率，最终权利边界仍要依据法律规则由人来判断，专业评估依然重要。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助企业开展商标近似查询、类别规划与注册申报，把注册风险挡在申请之前。"),
    ],
    "news/n63.html": [
        ("西安知识产权新规什么时候施行？", "《西安市知识产权保护和促进条例》自2026年12月1日起正式施行，是西安知识产权领域首部综合性地方性法规，共31条。"),
        ("条例覆盖了哪些保护客体？", "覆盖作品、专利、商标、地理标志、商业秘密、植物新品种、集成电路布图设计、数据知识产权八大客体，并针对各领域设置差异化保护规则。"),
        ("什么是知识产权承诺制度？", "参加政府投资或采购项目、申请财政补助、参评表彰奖励涉及知识产权的，应提交未侵犯他人知识产权的书面承诺，承诺不实将被取消资格并追回资金。"),
        ("条例提供了哪些纠纷解决路径？", "构建了调解、仲裁、行政裁决、诉讼有机衔接的多元纠纷解决机制，并固化技术调查官制度，企业可按需选择合适方式。"),
        ("这部地方条例对东莞企业有什么参考意义？", "它体现了从鼓励创造走向全链条治理的方向。企业可对照梳理权利类型、权属状态与合规承诺，把知识产权管理做在前面。"),
    ],
    "news/n64.html": [
        ("计算机程序产品可以直接申请专利了吗？", "可以。修订后的专利审查指南明确计算机程序产品可作为专利保护客体，核心算法、工业软件、嵌入式程序都可重新评估申请条件。"),
        ("能申请就等于能授权吗？", "不等于。客体放宽只是打开门，新颖性、创造性、实用性仍要逐项满足，说明书要写清方案，权利要求要清楚简要。"),
        ("软件企业该如何保护技术成果？", "可梳理算法与软件成果，判断适合专利还是软件著作权登记，形成组合保护；技术交底书写清技术问题、方案与效果。"),
        ("新兴领域规则还有哪些变化？", "2026年10月起光子、量子芯片布图设计纳入保护，2027年1月起动态标志可作为商标要素注册，技术迭代快的领域更需及时确权。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，围绕专利挖掘、布局与撰写提供一对一服务，帮助软件与科技企业形成保护范围清晰的权利。"),
    ],
    "news/n57.html": [
        ("人工智能相关商标怎么选类别？", "按实际业务链条选择：提供软件工具关注计算机软件及相关服务类别，做平台服务关注线上服务与宣传类别，涉及智能设备的还要覆盖产品本身。"),
        ("可以直接用人工智能、智能等词做商标名吗？", "这类描述性词汇显著性较弱，容易被认为是描述产品特点，注册和保护都有难度。建议创造有识别度的品牌名，再配合设计形成整体识别。"),
        ("新兴领域商标注册前要做什么？", "尽早做近似查询，重点关注相同或类似商品上的相同及近似标志，并准备备选名称，避免产品上线后再被动改名。"),
        ("只注册一个类别够不够？", "通常不够。业务边界模糊的新兴产品更应围绕核心业务补充关联类别，为后续扩展预留空间。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助开展新兴领域商标查询、类别规划、命名评估与注册申报，并给出贴合业务场景的保护建议。"),
    ],
    "news/n58.html": [
        ("知识产权托管都管什么？", "常见内容包括商标续展与变更、专利年费监控、权利状态跟踪、近似商标与侵权线索监测、使用证据归档，以及按产品线梳理权利组合。"),
        ("权利数量少需要托管吗？", "如果权利数量少、内部有人负责台账管理，可以先自行管理；当权利持续增加或曾因漏办节点吃亏时，再考虑托管更划算。"),
        ("托管是不是只帮着缴费？", "不是。好的托管还包括节点提醒、状态监测、布局建议与后续事务办理，核心是把权利生命周期中的关键动作管起来。"),
        ("选择托管服务要看什么？", "看台账是否清晰、提醒是否及时、服务是否覆盖确权之后的运用与维权、保密措施是否到位，建议要求对方演示管理流程。"),
        ("莞促知产的托管服务有什么特点？", "莞促知产扎根东莞松山湖，先为企业梳理权利现状，再制定管理方案，并提供台账、节点提醒、监测与后续事务办理。"),
    ],
    "news/n59.html": [
        ("莞促知产的服务覆盖哪些业务？", "覆盖专利、商标、版权、涉外知识产权、维权与法律、科技项目申报、知产运营与托管七大板块，贯穿确权、保护、运用与管理。"),
        ("一对一顾问对接有什么好处？", "企业不用在多个部门之间反复说明情况，由固定顾问了解业务方向后再协调专业资源，沟通成本更低、响应更及时。"),
        ("本地机构服务有什么优势？", "本地机构能面对面沟通，更理解东莞企业的产品与业务场景，便于长期跟进，也更容易结合本地政策给出建议。"),
        ("知识产权服务怎样和企业经营衔接？", "高新技术企业认定、贯标、许可转让、质押融资等事项都建立在清晰的权利基础上，把申报辅导与权利运营衔接起来才能让知识产权真正用起来。"),
        ("如何联系莞促知产？", "可通过官网联系我们栏目提交需求，或查看官网公布的电话、邮箱与地址，顾问会结合企业实际情况提供说明。"),
    ],
    "news/n52.html": [
        ("全球专利申请量增长说明什么？", "说明企业普遍把专利作为确认创新成果和参与竞争的重要工具。申请总量上升的同时，审查资源与权利质量的竞争也更激烈，粗放式申请的空间在缩小。"),
        ("中国专利申请量领先，企业还要注意什么？", "数量领先不等于每件专利都能形成有效保护。企业应关注权利要求是否覆盖核心产品、是否经得起无效宣告检验，以及是否有海外布局需求。"),
        ("商标申请量大，是不是意味着更容易驳回？", "申请活跃意味着名称资源被占用更多，撞名的概率上升。建议把近似查询放在起名阶段，并准备备选方案、做好类别规划。"),
        ("东莞企业该如何看待这些数据？", "可把趋势转化为具体动作：核心方案重点撰写、围绕主力产品做组合布局、有出口计划的企业尽早规划海外专利与商标。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助企业做专利检索、布局规划、海外申请衔接与商标注册，把数据趋势转化为可执行的保护方案。"),
    ],
    "news/n53.html": [
        ("专利审查高速路是什么？", "它是一种审查结果互认机制。申请人在一个专利局取得可授权意见后，可据此向另一专利局提出加快审查请求，由对方参考已有检索与审查结论推进案件。"),
        ("走高速路会降低授权标准吗？", "不会。加快的是审查流程，授权标准保持不变，技术方案仍需符合当地专利法规定的授权条件。"),
        ("哪些企业适合用加快审查通道？", "适合同一技术在多国布局、有明确上市或融资时间表、在先申请已取得积极审查意见，并具备规范技术资料与翻译能力的企业。"),
        ("中新试点延期对东莞企业有什么意义？", "有新西兰市场计划的企业，可以在先申请形成可授权意见后让后续申请走得更快，减少海外权利空窗期。"),
        ("莞促知产在涉外专利方面能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助判断是否符合加快审查条件、衔接在先申请与海外布局、准备相关材料，并提供涉外商标申请支持。"),
    ],
    "news/n54.html": [
        ("商标申请量和注册量为什么有差距？", "常见原因包括近似驳回、材料补正不及时、异议争议和主动撤回等。前期检索与类别规划做扎实，能减少无效投入。"),
        ("有效注册量持续增长说明什么？", "说明市场上已被占用的名称越来越多，新品牌起名和检索难度上升。建议准备备选名称，并评估关联类别与防御类别。"),
        ("商标注册前应做哪些准备？", "先做近似查询，再按主营业务确定核心类别，沿业务链条补充关联类别，并留存后续使用证据。"),
        ("东莞企业什么时候该注册商标？", "最好在产品上线、店铺开设和渠道扩张之前完成注册，避免业务做大后被迫改名或高价回购商标。"),
        ("莞促知产在商标注册方面能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助开展近似查询、类别规划、注册申报与后续监测，并结合东莞企业经营场景给出保护建议。"),
    ],
    "news/n55.html": [
        ("人工智能生成的内容受著作权保护吗？", "论坛讨论倾向于谨慎：著作权保护须源于人类创作，仅靠提示词影响生成方向，通常不足以当然认定为用户创作的作品。"),
        ("用人工智能生成宣传素材要注意什么？", "注意素材来源与授权链条，不能想当然认为拥有完整权利；涉及第三方作品训练或改编的，应核查合法性。"),
        ("审查机构引入人工智能会带来什么变化？", "图形商标比对、文献检索等环节的效率和准确率在提升，授权节奏可能加快，但文件质量不过关仍会被要求补正。"),
        ("企业该如何应对新兴领域规则变化？", "及时评估算法与程序产品是否适合申请专利，保留完整研发记录，关注分类与审查规则更新，并调整商标与专利布局。"),
        ("莞促知产如何帮助企业应对这些变化？", "莞促知产扎根东莞松山湖，持续关注专利、商标与版权规则变化，可结合企业具体业务提供确权、检索与风险排查建议。"),
    ],
    "news/n56.html": [
        ("官网新增的数据解读内容包含哪些方向？", "主要包括知识产权宏观数据解读、政策文件要点梳理，以及面向企业经营场景的分析三个方向。"),
        ("引用数据来自哪里？", "内容引用国家主管部门公开统计、国际组织公开报告与权威媒体公开报道，并在文中说明数据口径与来源性质。"),
        ("这些数据可以直接作为办理依据吗？", "不可以。相关内容仅供知识分享与趋势参考，具体办理要求以国家主管部门现行规定和官方文件为准。"),
        ("在哪里查看这些内容？", "可通过官网新闻资讯栏目进入政策速递与知产课堂查看，也可通过网站地图快速定位。"),
        ("有问题如何咨询？", "欢迎通过官网联系我们栏目提交咨询，莞促知产会结合企业实际情况进行说明，并把高频问题纳入后续内容安排。"),
    ],
    "news/n47.html": [
        ("商标转让和商标许可有什么区别？", "转让是商标权主体的变更，受让人成为新的权利人；许可只是授权他人在约定范围内使用，权利主体不变，通常还需办理备案。"),
        ("商标转让要经过哪些环节？", "一般先核对商标权利状态、签署转让协议，再向商标主管部门提交申请，经审查核准后公告，受让人取得权利。"),
        ("买商标要重点核查什么？", "核查商标是否有效、有无质押或查封、核定类别项目是否覆盖业务、是否存在近似商标需要一并转让，以及是否有未了结的争议。"),
        ("为什么近似商标要一并转让？", "如果转让人名下还有与转让商标近似的商标，可能被要求一并办理，避免同一权利名下出现容易造成混淆的并存局面。"),
        ("莞促知产在商标转让方面能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助核查权利状态、梳理转让材料、把控协议与申报环节，并同步评估后续布局需要。"),
    ],
    "news/n48.html": [
        ("什么是商标撤三？", "指他人以注册商标连续不使用为由提出撤销申请的程序。注册人需要在规定期限内提交使用证据或说明不使用的正当理由。"),
        ("收到撤三通知后第一步做什么？", "先核对通知所涉商标与类别，再盘点能够证明实际使用的材料，评估证据是否覆盖指定期间与核定商品项目。"),
        ("什么样的证据才算有效使用证据？", "应能体现商标标识、使用商品或服务、使用时间与使用主体，常见如带商标的产品包装、销售合同与票据、广告宣传材料、电商页面等。"),
        ("暂时没有使用证据怎么办？", "应如实说明情况，并核查是否存在不可抗力等正当理由，同时评估是否需要补充布局。切勿临时制作不实材料。"),
        ("莞促知产能提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助分析撤销理由、梳理证据清单、组织答辩材料，并为企业建立商标使用证据留存机制。"),
    ],
    "news/n49.html": [
        ("申请专利前为什么建议做检索？", "检索可以了解现有技术状况，帮助判断技术方案是否具备新颖性、创造性，也能为权利要求的撰写提供依据，减少盲目申请。"),
        ("专利检索应该在什么时机做？", "最好在公开技术方案之前进行，例如产品发布、论文发表、展会展示之前。一旦技术公开，可能影响后续申请的新颖性。"),
        ("检索要提取哪些要素？", "通常包括技术方案要解决什么问题、关键结构或步骤、所用材料或参数、产生的技术效果，以及可能的同义表述与分类位置。"),
        ("找到相似文件就等于不能申请吗？", "不一定。需要逐项比对权利要求与对比文件，看是否公开了全部技术特征，并结合区别特征判断是否具备创造性。"),
        ("莞促知产在专利检索方面能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助确定检索要素、开展检索分析、解读对比文件，并给出申请类型与保护范围的建议。"),
    ],
    "news/n50.html": [
        ("什么是专利无效宣告？", "指有关单位或个人认为已授权专利不符合授权条件，按规定程序请求宣告该专利权无效。它是专利争议中常见的程序之一。"),
        ("常见的无效理由有哪些？", "常见思路包括技术方案不具备新颖性或创造性、公开不充分、权利要求不清楚或得不到说明书支持等，需结合具体专利文件确定。"),
        ("无效宣告与侵权诉讼有什么关系？", "在侵权纠纷中，被诉方常通过提出无效宣告来应对。企业需要根据案件节奏安排证据与答辩，做好两个程序的衔接。"),
        ("收到无效宣告请求后应该做什么？", "先核对请求理由和证据，再评估专利文件的稳定性，按时提交答辩意见和反证，必要时对权利要求作相应修改。"),
        ("莞促知产在无效程序中能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助分析无效理由、整理证据与答辩材料，并在专利稳定性评估、侵权应对衔接方面提供专业支持。"),
    ],
    "news/n51.html": [
        ("商标许可一定要备案吗？", "备案不是许可合同生效的前提，但备案有助于对抗善意第三人、明确权利状态，对企业规范管理和后续维权更有利。"),
        ("商标许可合同应写明哪些内容？", "通常包括许可方式、许可使用的商品或服务范围、地域与期限、使用费、质量监督、标识使用方式以及违约责任等。"),
        ("许可备案要准备什么材料？", "一般需要许可合同、商标注册证明、双方主体资格材料；委托办理的还需代理委托书。合同内容应与登记信息一致。"),
        ("许可他人使用后，权利人还要管什么？", "权利人应对被许可人的商品质量负责，并监督商标的规范使用，避免超出核定范围使用或损害品牌声誉。"),
        ("莞促知产在商标许可方面能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助梳理许可方式、规范合同条款、准备备案材料，并对后续管理与风险防控提出建议。"),
    ],
    "news/n44.html": [
        ("商标续展是重新申请一件新商标吗？", "不是。续展是延长原有注册商标专用权的期限，与原注册号、核定类别和项目对应，不需要重新走完整的注册申请流程。"),
        ("办理续展前要核对什么？", "重点核对注册人名称与地址是否和登记记录一致、核定类别项目是否覆盖现有业务、是否收到过异议或撤销通知，以及联系方式是否有效。"),
        ("企业名称变了，可以直接办续展吗？", "建议先办理商标名义变更，使登记记录与营业执照一致，再办续展，避免因信息不一致被要求补正。"),
        ("续展会因为材料问题被退回吗？", "会。常见原因是申请书信息与登记记录不一致、委托手续不完整、类别遗漏或通知收不到。提前按清单核对，多数情况可以避开。"),
        ("莞促知产在商标续展方面能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助核对权利状态、准备续展材料，并为企业名下多件商标建立台账、管理续展节点。"),
    ],
    "news/n45.html": [
        ("发现专利被侵权，第一步做什么？", "先核查自己的专利是否有效、年费是否缴纳、权利要求是否稳定。权利底牌不清，后续投诉或诉讼容易被动。"),
        ("怎么判断对方产品是否落入专利保护范围？", "需要把被诉产品或方法与专利权利要求逐项比对，看是否覆盖全部技术特征；外观设计则比较整体视觉效果。应针对具体产品型号分析。"),
        ("专利维权一定要起诉吗？", "不一定。可以根据情况选择协商、电商平台投诉、请求管理专利工作的部门处理或提起侵权诉讼，几种方式也可组合使用。"),
        ("对方提出专利无效怎么办？", "这是常见抗辩方向。应提前评估专利稳定性、准备相应材料，并在专业指导下应对无效程序与侵权程序的衔接。"),
        ("莞促知产在专利维权方面能提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助核查权利状态、开展侵权比对、整理证据清单、制定维权路径，并提供无效应对与行政诉讼衔接支持。"),
    ],
    "news/n46.html": [
        ("外观专利和发明、实用新型有什么区别？", "外观设计保护产品外形带来的视觉效果，发明和实用新型保护技术方案。想保护形状、图案、色彩的新设计，应申请外观专利。"),
        ("外观专利申请要提交哪些视图？", "通常需要提交能清楚显示设计要点的成套视图，一般包括正、背、左、右、顶、底等角度及立体图，具体以产品类型和设计要点为准。"),
        ("图片里能出现商标或文字吗？", "除非这些元素本身就是设计要点并已说明，否则不建议出现。无关的商标、文字、水印或标签会影响保护范围的清晰度。"),
        ("简要说明有什么作用？", "简要说明用于解释图片、指明设计要点，并说明是否要求保护色彩等事项。内容应与图片一致，避免使用宣传性语言。"),
        ("莞促知产如何帮助企业申请外观专利？", "莞促知产扎根东莞松山湖，可协助判断产品是否适合申请、梳理所需角度、规范图片与简要说明，并给出外观与发明、实用新型组合保护建议。"),
    ],
    "news/n41.html": [
        ("发现商标被仿冒，第一步应该做什么？", "先固定证据：完整保存侵权页面、链接、商品实物、票据与交易记录，必要时通过可信方式保全，避免对方下架或销毁后无据可查。"),
        ("商标维权一定要起诉吗？", "不一定。可以根据侵权规模和证据情况选择与对方协商、向平台投诉、向市场监督管理部门举报或提起侵权诉讼，几种方式也可以相互衔接。"),
        ("平台投诉和法院起诉可以同时进行吗？", "可以。平台投诉适合快速制止链接传播，行政程序形成的材料可为后续诉讼提供证据；建议提前统一事实陈述与证据口径。"),
        ("索赔金额怎么确定？", "应结合侵权情节、自身销售与许可情况、维权合理支出等材料提出主张，并保留相应凭证，避免空泛报价。"),
        ("莞促知产在商标维权方面能提供什么帮助？", "莞促知产扎根东莞松山湖，可协助核查权利状态、整理证据清单、分析侵权线索、制定维权路径，并提供商标监测与行政投诉等专业支持。"),
    ],
    "news/n42.html": [
        ("软件著作权登记是必须办理的吗？", "著作权自作品完成之日起产生，登记并非权利产生的前提。但登记证书是证明权利归属的重要凭证，在融资、项目申报、软件上架和维权举证时具有实际价值。"),
        ("登记需要准备哪些材料？", "一般需要源代码、软件说明书或设计文档、申请人身份材料与登记表；委托办理的还需委托书。各部分名称、版本号与主体信息应保持一致。"),
        ("源代码提交有什么要求？", "应前后连续、逻辑完整，能体现软件实际内容，避免只提交零散片段，也不要带入与申请主体无关的第三方信息。"),
        ("软件著作权和专利能同时申请吗？", "两者保护对象不同：著作权保护代码表达，专利保护符合授权条件的技术方案。企业可根据软件特点分别规划，互不影响。"),
        ("莞促知产能提供哪些软著方面的帮助？", "莞促知产扎根东莞松山湖，可协助判断登记必要性、梳理材料清单、规范源代码与文档表述，并从版权、专利、商标整体保护角度给出组合建议。"),
    ],
    "news/n43.html": [
        ("在国内注册了商标，海外能用吗？", "商标权具有地域性，国内注册不会自动在境外产生权利。企业要在目标国家或地区获得保护，通常需要按当地制度另行申请。"),
        ("海外商标有哪几种注册路径？", "常见路径包括单一国家申请、通过马德里体系办理国际注册，以及在部分区域办理地区性注册。选择时要结合目标市场数量与管理成本。"),
        ("应该先在哪些国家注册商标？", "建议按业务实际排序：先覆盖主要销售市场，再看生产、仓储、展会和电商站点所在地，随后考虑供应链与代理商区域，并为未来市场预留空间。"),
        ("只注册英文商标够不够？", "通常不够。当地消费者实际使用的称呼、拼写、音译与意译方式都应纳入规划，避免品牌进入市场后出现无法使用或被他人抢注的情况。"),
        ("莞促知产如何帮助企业做出海商标布局？", "莞促知产扎根东莞松山湖，可协助梳理目标市场优先级、比较注册路径、开展前期查询与材料准备，并做好国内与海外品牌保护的衔接。"),
    ],
    "news/n40.html": [
        ("创始王事件中的判决到底确认了什么？", "据公开信息，贵州省高级人民法院（2022）黔民终564号终审判决确认王立夫（字泽履）是荣和烧房创立人、茅台酒创始人之一，并认为有史料支撑的历史陈述不构成虚假宣传或不正当竞争。该判决并未改变相关注册商标的权属。"),
        ("讲家族历史会不会构成商标侵权？", "单纯基于史料的客观叙述与把历史称谓作为商标使用是两回事。是否构成侵权，要结合标识使用方式、商品类别、是否突出使用、是否容易导致混淆等因素，由主管部门或司法机关依法认定。"),
        ("历史称谓可以直接注册成商标吗？", "需要先做近似查询，判断是否与在先注册商标或在先权利冲突。历史上有据可查并不自动等于可以注册或使用，能否获准注册以商标主管部门审查结果为准。"),
        ("品牌宣传中的历史表述怎么把握？", "做到有出处、有分寸、不攀附：表述以公开史料为依据，避免绝对化和夸大，不借历史暗示与他人品牌存在授权或关联，并留存史料来源与发布记录。"),
        ("莞促知产能提供哪些商标方面的帮助？", "莞促知产扎根东莞松山湖，提供商标近似检索、注册申报、异议与无效宣告应对、品牌类别布局与侵权维权等服务，帮助企业把品牌确权与宣传表达纳入同一套规则。"),
    ],
    "news/n37.html": [
        ("东莞专利申请需要准备哪些材料？", "主要包括申请人身份信息、发明人信息、技术交底书、按专利类型准备的附图或图片；委托代理的还需签署代理委托书。具体以国知局现行要求为准。"),
        ("技术交底书要写到什么程度？", "应写清要解决的技术问题、采用的技术方案与有益效果，并配合附图或实验数据。交底越具体，代理人越能准确把握发明点，写出有保护力的申请文件。"),
        ("发明、实用新型和外观的材料一样吗？", "不一样。发明侧重技术方案与创造性说明，实用新型需体现结构特征的附图，外观设计需提交清晰的外观图片或照片并说明设计要点。"),
        ("申请人和发明人必须是同一个人吗？", "不必。申请人是专利权利人，发明人是对技术方案作出创造性贡献的实际人员，两者可以不同，申请时应分别如实列明。"),
        ("莞促知产在专利申请材料方面能提供什么帮助？", "莞促知产扎根东莞松山湖，提供专利检索、技术交底指导、申请文件撰写与审查意见答复等服务，帮助企业规范准备材料、提高申请质量。"),
    ],
    "news/n38.html": [
        ("东莞专利申请的预审有什么用？", "专利预审是知识产权保护中心为备案主体提供的前置审查服务，符合要求的东莞专利申请经预审后可缩短后续审查周期。预审服务通常不收费，最终授权仍由国家知识产权局依法审查决定。"),
        ("东莞企业怎么才能用上专利预审？", "东莞专利申请一般需要先在东莞知识产权保护中心完成备案，成为备案主体后，再通过预审系统提交申请。备案条件与服务领域以保护中心当期公布的规定为准。"),
        ("备案需要准备哪些材料？", "通常包括备案申请表、营业执照等材料，并在指定平台注册用户提交。填报的产业领域、主营业务等信息要真实完整，审核通过后还需按要求保持备案资格有效。"),
        ("不符合备案条件怎么办？", "如果企业不属于服务领域或技术方案与领域关联度低，可以走普通申请途径，先把技术交底和申请文件质量做扎实，不必勉强追求预审。"),
        ("莞促知产能为预审提供哪些帮助？", "莞促知产扎根东莞松山湖，可协助企业判断是否适合备案、准备备案材料，并在专利检索、技术交底撰写和预审文件准备等环节提供专业支持。"),
    ],
    "news/n39.html": [
        ("怎么判断一家知识产权代理机构是否正规？", "先核验资质：专利代理机构应有依法取得的执业许可，商标代理机构应符合备案要求。可通过国家主管部门公开渠道查询，避免遇到无资质的中介。"),
        ("选择代理机构要看哪些能力？", "重点看是否懂你的行业与技术、流程是否透明、服务是否覆盖确权之后的运用与维权、保密与诚信是否落实，以及是否具备本地化服务和长期陪伴能力。"),
        ("代理机构承诺“保证授权”可信吗？", "应谨慎对待。审查结果由主管部门依法决定，任何机构都不能保证授权。靠谱的机构会如实说明风险与成功率，而不是夸大承诺。"),
        ("为什么建议选熟悉本地的机构？", "熟悉本地产业和政策的机构，沟通成本更低、响应更快，也更了解东莞企业的业务场景与扶持政策，便于提供贴合实际的建议。"),
        ("莞促知产有哪些优势？", "莞促知产扎根东莞松山湖，是莞促集团旗下专注知识产权与科技申报的机构，七大业务板块覆盖确权、运用、保护、管理全链条，一对一顾问全程服务。"),
    ],
    "news/n34.html": [
        ("东莞商标注册需要哪些基本材料？", "主要包括申请人身份材料（公司营业执照、个体工商户执照或个人身份证等）、商标图样、确定的商品或服务类别与项目；委托代理办理的还需签署代理委托书。具体以商标局现行要求为准。"),
        ("以公司名义申请商标注册要准备什么？", "需提供营业执照复印件并加盖公章，同时准备商标图样、类别与项目清单、代理委托书（如委托办理）。公司名称、地址须与营业执照完全一致。"),
        ("商标图样有什么要求？", "图样应清晰、规范、边界完整。文字商标按标准字体提交，图形或图文组合商标要保证清晰度；指定颜色的提交彩色图样，不指定颜色的提交黑白图样。"),
        ("提交材料后被要求补正怎么办？", "应在规定期限内按补正通知要求补齐或修改材料。为避免补件返工，建议提交前逐项核对主体信息、图样、类别项目和联系方式。"),
        ("莞促知产在商标注册材料方面能提供哪些帮助？", "莞促知产扎根东莞，提供商标近似查询、材料核对、类别规划与注册申报等服务，帮助企业规范准备材料、减少补正返工。"),
    ],
    "news/n35.html": [
        ("东莞商标注册为什么要选类别？", "商标按商品和服务类别划分保护范围，注册只在核定使用的类别和项目上受保护。选对类别，商标保护才能覆盖企业实际经营的业务。"),
        ("类别应该选几个才合适？", "没有固定数量，应以当前主营业务为核心，沿业务链条补充关联类别，并为未来业务预留空间。既不能只选一个导致保护不足，也不宜盲目多注造成浪费。"),
        ("做电商需要关注哪些类别？", "除产品本身类别外，还应关注与线上销售、广告宣传、品牌管理相关的服务类别。具体建议结合经营范围，在专业检索基础上逐一排查。"),
        ("类别选定后还要做什么？", "类别确定后，应在目标类别中做近似查询，判断拟注册标志是否与他人已注册或在先申请的商标冲突。类别选择与近似查询应前后衔接。"),
        ("莞促知产如何帮助企业选类别？", "莞促知产扎根东莞，结合企业主营业务、业务链条和发展规划提供类别规划、近似查询与注册申报服务，帮助企业形成与业务匹配的商标保护。"),
    ],
    "news/n36.html": [
        ("个人和公司都可以申请商标注册吗？", "可以。按商标法规定，自然人、法人或者其他组织均可申请注册商标。选择个人还是公司名义，应结合经营主体、权属安排和长期规划决定。"),
        ("公司名义申请商标有什么好处？", "商标权归公司所有，与企业经营和品牌使用主体一致，权属清晰，便于品牌运营、授权、质押融资和尽职调查，适合有规范经营和长期规划的企业。"),
        ("商标在个人名下、公司在用会有风险吗？", "会有。商标权归个人而由公司实际使用的，应通过许可或转让把使用关系约定清楚，否则在企业股权变动、合作或融资时容易产生权属争议。"),
        ("个人名义注册的商标能转到公司吗？", "可以。可以通过转让或许可的方式处理，需签订书面协议、明确范围与期限，并按规定办理备案或变更登记手续。"),
        ("莞促知产能提供哪些商标权属方面的服务？", "莞促知产扎根东莞，提供商标申请、权属规划、转让与许可手续办理等服务，帮助企业让权利主体与实际使用主体保持一致。"),
    ],
    "news/n31.html": [
        ("《专利和商标审查“十五五”规划》对企业申请有什么直接影响？", "规划强调质量第一、提升审查质量，意味着申请会更看重技术交底是否充分、权利要求是否合理、商标标志是否具备显著性。企业应把申请做扎实，而非单纯追求数量。"),
        ("人工智能相关发明可以申请专利吗？", "规划提出研究人工智能辅助发明、人工智能生成发明及使用声明制度，相关规则仍在完善。企业有此类技术成果的，建议结合具体方案咨询专业机构，明确当前的申请路径与撰写要点。"),
        ("审查越来越智能，企业提交材料要注意什么？", "智能工具会提升检索与比对效率，企业应确保申请材料表述准确、逻辑清晰、前后一致，技术交底尽量完整，减少因形式或表述问题被要求补正。"),
        ("有出海计划的企业应关注规划中的哪些内容？", "规划提出支持创新主体、经营主体提升海外专利和商标布局水平。出海企业宜在产品进入目标市场前，通过相应国际途径完成商标与专利的先行布局。"),
        ("莞促知产如何帮助企业应对这些变化？", "莞促知产扎根东莞松山湖，持续跟踪审查政策变化，提供高质量申请撰写、新兴领域布局、海外知识产权规划与现有权利盘点等服务。"),
    ],
    "news/n32.html": [
        ("什么是知识产权海关备案，为什么要办？", "海关备案是权利人将商标、专利等权利向海关登记的保护措施。备案后，海关在口岸发现疑似侵权货物时，可更及时地采取扣留、调查等措施，是进出口环节的一道主动防线。"),
        ("哪些企业更适合优先办理海关备案？", "有驰名商标确认记录、地理标志集体商标或证明商标、光伏等重点产业的企业被政策鼓励积极备案。有进出口业务、品牌仿冒风险较高的外向型企业，也建议优先考虑。"),
        ("海关备案需要准备哪些材料？", "一般需要权利证明文件、权利人身份与联系方式、货物及包装图样、合法进出口企业情况等材料。具体清单以海关规定为准，委托专业机构可协助核对、规范填报。"),
        ("进出口环节发现侵权货物怎么办？", "可固定侵权线索并向海关反映，请求调查协助。意见明确了知识产权管理部门与海关之间的调查协助和业务支撑机制，涉及专利等专业性问题的，还可由专家提供意见。"),
        ("备案之后还需要维护吗？", "需要。权利发生变更、续展或失效时，应及时办理备案变更或注销，保持备案信息与权利状态一致，避免影响海关保护措施的适用。"),
    ],
    "news/n33.html": [
        ("什么是数据知识产权登记？", "数据知识产权登记是对依法依规获取、经过一定规则处理、具有实用价值的数据集合进行登记，确认数据处理者相应权益。登记证书可作为持有数据的初步证明，用于交易、融资和权益保护。"),
        ("数据知识产权登记的办理环节有哪些？", "一般包括登记申请、登记审查、登记公示、登记公告等环节。申请人需提交申请人情况、数据来源、处理规则等材料，上传样例数据并签署声明承诺书。具体以所在地区登记机构规定为准。"),
        ("登记证书有哪些实际用途？", "可用于数据流通交易中的权属证明、数据资产入表、质押融资，以及在权益争议中作为举证材料，帮助企业把数据资源转化为可计量、可运用的资产。"),
        ("所有数据都适合做数据知识产权登记吗？", "不一定。数据知识产权、专利、版权、商业秘密是不同制度。技术性创新方案可能更适合专利，独创性表达可考虑版权，不宜公开的核心数据和经营信息则适合商业秘密保护。应根据数据性质选择组合。"),
        ("企业办理登记前要准备什么？", "先梳理自有数据的类型与价值，确认来源合法、处理过程可追溯，并留存采集授权、清洗规则、加工记录等证据。涉及数据跨境的，还要同步关注合规要求。"),
    ],
    "news/n28.html": [
        ("商标被驳回后还有机会注册吗？", "有机会。商标驳回并不等于申请终结，申请人可在法定期限内提出驳回复审，围绕驳回理由陈述意见、补充证据；复审未获支持的，也可视情况调整标志重新申请或通过其他途径排除在先权利障碍。"),
        ("驳回复审和重新申请该怎么选？", "若驳回是因在先近似且自身标志有争取空间，复审更值得考虑；若属于绝对障碍、避让空间小，换名重新申请往往更高效。可结合品牌依赖度与成本综合判断。"),
        ("驳回复审需要准备哪些材料？", "主要围绕驳回理由准备：主张不近似的，从读音、字形、含义、整体印象说明差异；主张在先使用的，提供使用时间、范围和知名度证据；涉及在先权利的，可提交协商结果。"),
        ("驳回复审要在多长时间内提出？", "应在收到驳回通知之日起的法定期限内提出，具体期限以驳回通知书载明为准。建议收到通知后尽快着手，避免错过期限导致申请失效。"),
        ("莞促知产可以提供哪些商标救济服务？", "莞促知产扎根东莞松山湖，提供商标近似查询、驳回复审、异议答辩、无效宣告与侵权维权等服务，由专业顾问结合案件情况制定应对方案。"),
    ],
    "news/n29.html": [
        ("专利申请被驳回是不是就没救了？", "不是。驳回后通常还有救济途径：审查阶段可通过答复审查意见陈述观点、修改权利要求；收到驳回决定后可在法定期限内提出复审请求；复审不成的，还可依法寻求进一步救济。"),
        ("审查意见答复要注意什么？", "要针对每一条审查意见逐条回应，说清技术方案的区别与有益效果；确需修改的，修改不得超出原始申请文件公开的范围，避免引入新的技术内容。"),
        ("复审请求主要写什么？", "重点写明不服驳回的理由，围绕技术方案是否具备新颖性、创造性，以及审查程序是否存在问题展开，必要时配合修改权利要求和补充证据。"),
        ("驳回后一定要做复审吗？", "不一定。是否复审要结合专利对企业的重要程度、驳回理由和成本权衡。驳回往往也能暴露申请文件的问题，可借此调整技术方案，选择实用新型、拆分申请等更合适的路径。"),
        ("莞促知产在专利驳回方面能提供什么帮助？", "莞促知产扎根东莞松山湖，提供专利检索、申请文件撰写、审查意见答复、驳回复审与策略调整等专业服务，帮助企业在各阶段维护申请权益。"),
    ],
    "news/n30.html": [
        ("高企认定为什么要看知识产权？", "因为知识产权是企业自主创新能力的直接证据，能反映研发活动、成果形成与产品转化情况。认定审查更看重权利与研发活动、主营产品的对应关系，而不只是证书数量。"),
        ("用于高企认定的知识产权要满足什么条件？", "主要有三点：与主营产品或服务高度关联、权属清晰且与被认定主体一致、权利处于有效状态并按规定缴纳费用。权属不清或已失效的权利难以作为有效支撑。"),
        ("知识产权与主营产品不相关会有影响吗？", "会有影响。与主营产品无关的权利，即便真实有效，也难以说明企业的创新能力。建议围绕核心产品和技术，梳理从研发到专利再到产品的对应关系。"),
        ("临时突击申请知识产权来得及吗？", "通常难以体现持续性。高企认定看重长期创新积累，建议把知识产权规划嵌入日常研发，立项时同步考虑专利挖掘、成果形成后及时申请，申报时材料才齐备可信。"),
        ("莞促知产能为高企认定提供哪些服务？", "莞促知产扎根东莞松山湖，提供专利挖掘、申请布局、软件著作权登记、知识产权盘点与高企认定申报的一站式服务，帮助企业提前规划、规范准备材料。"),
    ],
    "news/n19.html": [
        ("东莞注册商标必须找代理机构吗？", "申请人可自行办理，也可委托依法设立的商标代理机构办理。对流程不熟悉的，委托专业机构可减少材料与程序上的疏漏。"),
        ("商标注册前为什么建议先做查询？", "查询可帮助判断拟注册标志是否存在在先相同或近似权利，降低因冲突被驳回的风险，是企业安排品牌布局的重要前置步骤。"),
        ("收到补正通知或审查意见怎么办？", "应在规定期限内按要求补正材料或作出答复。逾期未处理可能影响申请进程，建议及时与代理机构或商标局沟通。"),
        ("商标公告期被提出异议怎么办？", "被异议人可在规定期限内提交答辩材料，围绕在先权利、标志显著性与使用事实等要点回应，由专业代理人协助准备更稳妥。"),
        ("拿到商标注册证后还需要做什么？", "应规范使用并留存使用证据，名称地址变更、转让或许可需及时办理手续，同时关注续展期限，避免权利失效。"),
    ],
    "news/n20.html": [
        ("三种专利中哪种一定要经过实质审查？", "发明专利申请在初步审查合格后需由申请人提出实质审查请求，经过新颖性、创造性与实用性审查后才可能授权；实用新型与外观设计以初步审查为主。"),
        ("实用新型和外观专利授权后权利就一定稳定吗？", "两类专利授权时不进行全面实质审查，后续维权或发生争议时，通常需要提供专利权评价报告等材料佐证权利稳定性。"),
        ("三种专利可以同时申请吗？", "同一申请人同日就同样的发明创造既申请实用新型又申请发明专利，并作出声明的，可以按相关规定衔接办理，具体条件以现行专利法及其实施细则为准。"),
        ("专利申请的审查进度可以查询吗？", "可以。申请人可通过国家知识产权局提供的查询渠道了解申请状态；委托代理机构的，也可由顾问同步关键节点信息。"),
        ("技术交底材料要准备到什么程度？", "应尽量写清技术问题、技术方案与有益效果，并配合附图或实验数据，帮助代理人准确理解技术方案并撰写申请文件。"),
    ],
}

def build_articles():
    generic = [
        "知识产权是企业的核心无形资产。随着创新活动日益活跃，专利、商标、版权等权利的取得、维护与运用，越来越需要专业机构的支撑。",
        "一、准确把握制度要点",
        "无论是专利申请、商标注册，还是科技项目申报，都建立在明确的制度规则之上。企业应先理解规则本身，再结合自身技术背景、业务类型与发展目标作出选择。",
        "二、结合企业实际做好规划",
        "不同企业的技术方向、市场布局与保护重点各不相同。建议从长期经营的角度出发，对知识产权进行系统性规划，形成与业务匹配的布局。",
        "三、规范流程与材料准备",
        "规范的材料与流程是权利稳定的基础。企业应注意关键时间节点，按要求完整准备材料，并对商业秘密与核心技术信息做好保密管理。",
    ]
    def is_heading(seg):
        nums = ("一","二","三","四","五","六","七","八","九","十")
        return any(seg.startswith(x + "、") for x in nums) or seg in ("写在最后", "结语", "结语与展望")
    for n in NEWS:
        content = ARTICLE_BODIES.get(n["file"])
        if content:
            paras = ["<p>%s</p>" % n["desc"]]
            for seg in content:
                if is_heading(seg):
                    paras.append("<h3>%s</h3>" % seg)
                else:
                    paras.append("<p>%s</p>" % seg)
        else:
            paras = ["<p>%s</p>" % n["desc"]]
            for seg in generic:
                if is_heading(seg):
                    paras.append("<h3>%s</h3>" % seg)
                else:
                    paras.append("<p>%s</p>" % seg)
        # 正文配图：在引言段（第 2 段）后插入流程图，完整显示不裁切
        art_img = ARTICLE_IMAGES.get(n["file"])
        if art_img and len(paras) >= 2:
            img_src, img_cap = art_img
            paras.insert(2, '<figure class="article-figure"><img src="/%s" alt="%s"><figcaption>%s</figcaption></figure>' % (img_src, img_cap, img_cap))
        # 活动图集：正文中按序完整展示实拍照片
        gallery = ARTICLE_GALLERY.get(n["file"])
        if gallery:
            for gi, (g_src, g_cap) in enumerate(gallery):
                paras.insert(len(paras), '<figure class="article-figure"><img src="/%s" alt="%s"><figcaption>%s</figcaption></figure>' % (g_src, g_cap, g_cap))
        # 新闻纪实类不放业务引导语与知识说明
        is_news = n["file"] in ARTICLE_GALLERY or n["file"] in ("news/n106.html", "news/n107.html")
        if not is_news:
            # 内链到东莞地域落地页：把主关键词信号集中到转化页
            city_link = CITY_LINK_BY_ARTICLE.get(n["file"])
            if n["file"] in ("news/n75.html", "news/n76.html", "news/n77.html", "news/n78.html", "news/n79.html", "news/n80.html", "news/n81.html", "news/n82.html"):
                kw = city_link[1] if city_link else "相关业务"
                paras.append('<p>如需了解 %s 的办理流程与本地服务安排，可通过“联系我们”栏目说明企业类型与时间要求，由专业顾问结合实际情况提供说明。</p>' % kw)
            elif city_link:
                url, kw = city_link
                paras.append('<p>想进一步了解 <a href="/%s">%s</a> 的办理流程与本地服务，可查看本站对应服务页，或通过“联系我们”栏目由专业顾问结合您的情况提供说明。</p>' % (url, kw))
            else:
                paras.append("<p>如需了解本文涉及业务的具体办理方式，欢迎通过官网“联系我们”栏目与我们沟通，由专业顾问结合您的实际情况提供说明。</p>")
        # FAQ 区块：渲染问答，并配套 FAQPage 结构化数据
        faq = ARTICLE_FAQS.get(n["file"])
        if faq and n["file"] in ("news/n75.html", "news/n76.html", "news/n77.html", "news/n78.html", "news/n79.html", "news/n80.html", "news/n81.html", "news/n82.html"):
            paras.append("<h4>常见问题</h4>")
            for q, a in faq:
                paras.append("<h4>问：%s</h4><p>答：%s</p>" % (q, a))
        elif faq:
            paras.append("<h3>常见问题</h3>")
            for q, a in faq:
                paras.append('<div class="faq-item"><div class="faq-q"><span class="qmark">问</span><span>%s</span></div><div class="faq-a"><strong>答：</strong>%s</div></div>' % (q, a))
        if not is_news and n["file"] not in ("news/n75.html", "news/n76.html", "news/n77.html", "news/n78.html", "news/n79.html", "news/n80.html", "news/n81.html", "news/n82.html"):
            paras.append("<p style=\"color:#5A6B85;font-size:13px\">说明：本文内容以国家主管部门最新规定与官方文件为准，仅供知识分享参考。</p>")
        bodycls = "article-body notice-body" if n["cat"]=="通知公告" else "article-body"
        body = '''<div class="container" style="padding:36px 0 80px">
  <article class="article-wrap">
    <h1 class="article-title">%s</h1>
    <div class="article-meta">%s ｜ %s</div>
    <img class="article-cover" src="/%s" alt="%s">
    <div class="%s">%s</div>
    <div style="text-align:center;margin-top:30px"><a class="btn btn--outline" href="/news.html">返回资讯列表 →</a></div>
  </article>
</div>''' % (n["title"], n["cat"], n["date"], n["cover"], n["title"], bodycls, "".join(paras))
        post = {
            "@type": "BlogPosting",
            "headline": n["title"],
            "description": n["desc"],
            "url": BASE + "/" + n["file"],
            "inLanguage": "zh-CN",
            "datePublished": n["date"],
            "dateModified": n["date"],
            "image": BASE + "/" + n["cover"],
            "publisher": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + "/" + n["file"]},
            "articleSection": n["cat"],
        }
        nodes = [post]
        if faq:
            nodes.append({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faq
            ]})
        ld = {"@context": "https://schema.org", "@graph": nodes}
        # 标题已含品牌词的文章不重复追加后缀，避免“莞促知产…｜莞促知产”
        # title 控制在 30 个汉字内：已含品牌词或追加后缀会超长时，不再追加
        seo_title = n["title"]
        if "莞促知产" not in seo_title and len(seo_title) + len("｜莞促知产") <= 30:
            seo_title += "｜莞促知产"
        keywords = n.get("keywords", n["cat"]+",知识产权,专利商标知识,莞促知产")
        write(n["file"], page(seo_title, n["desc"], keywords, n["file"], body, active="news", og_type="article", og_image=BASE+"/"+n["cover"], jsonld=ld))

# ============ 成功案例 ============
def build_cases():
    cases = [
        ("制造业企业发明专利布局", "为制造企业提供专利挖掘与布局服务，围绕核心技术形成专利组合，提升创新成果的保护强度。"),
        ("科技型企业高新技术企业认定", "辅导科技型企业完成高企认定申报，梳理自主知识产权与研发材料，规范申报流程。"),
        ("品牌商标异议与复审", "代理商标异议答辩与驳回复审，组织证据材料，维护客户品牌的注册权益。"),
        ("软件著作权批量登记", "为软件企业办理软件著作权批量登记，建立作品台账，便于后续管理与维权。"),
        ("跨境电商海外商标布局", "协助跨境电商企业通过马德里体系与单一国家途径完成海外商标注册。"),
        ("企业知识产权贯标辅导", "辅导企业建立知识产权管理体系，推进 GB/T 29490 贯标认证。"),
    ]
    cards = "".join('''<div class="item-card"><h4>%s</h4><p>%s</p></div>''' % p for p in cases)
    body = ph("成功案例", "以专业服务助力企业创新发展", "SUCCESS CASES") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="lead-box">以下案例为服务类型说明，均作匿名化处理，不涉及客户具体名称与敏感信息。实际服务内容以双方委托约定为准。</div>
  <div class="content-block"><h2>服务案例类型</h2><div class="item-list">%s</div></div>
</div>''' % cards
    write("cases.html", page(*seo("cases"), "cases.html", body, active="cases", jsonld=web_page_jsonld("成功案例", "服务案例类型说明", "cases.html", "CollectionPage")))

# ============ FAQ ============
def build_faq():
    items = "".join('''<div class="faq-item"><div class="faq-q"><span class="qmark">问</span><span>%s</span></div><div class="faq-a"><strong>答：</strong>%s</div></div>''' % p for p in FAQ)
    body = ph("常见问题", "关于知识产权服务的常见疑问", "FAQ") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="faq-list">%s</div>
  <div class="content-block" style="margin-top:28px;text-align:center">
    <p>还有其他问题？欢迎联系我们，由专业顾问为您解答。</p>
    <a class="btn btn--gold" href="/contact.html" style="margin-top:10px">联系我们 →</a>
  </div>
</div>''' % items
    write("faq.html", page(*seo("faq"), "faq.html", body, active="faq", jsonld=web_page_jsonld("常见问题", "知识产权服务常见问答", "faq.html", "FAQPage")))

# ============ 联系我们 ============
def build_contact():
    body = ph("联系我们", "期待与您建立联系", "CONTACT US") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="contact-grid">
    <div class="contact-info">
      <h3>联系方式</h3>
      <div class="info-grid">
        <div class="info-row"><div class="info-ico info-ico--2">联系</div><div><div class="info-label">联系人</div><div class="info-val">%s</div></div></div>
        <div class="info-row"><div class="info-ico info-ico--2">手机</div><div><div class="info-label">手机 / 微信</div><div class="info-val">%s</div></div></div>
        <div class="info-row"><div class="info-ico info-ico--2">热线</div><div><div class="info-label">服务热线 / 固话</div><div class="info-val">%s</div></div></div>
        <div class="info-row"><div class="info-ico info-ico--2">邮箱</div><div><div class="info-label">邮箱</div><div class="info-val">%s</div></div></div>
        <div class="info-row"><div class="info-ico info-ico--2">Q Q</div><div><div class="info-label">QQ</div><div class="info-val">%s</div></div></div>
        <div class="info-row"><div class="info-ico info-ico--2">时间</div><div><div class="info-label">工作时间</div><div class="info-val info-val--time">%s</div></div></div>
      </div>
      <div class="info-row info-row--full"><div class="info-ico info-ico--2">地址</div><div><div class="info-label">办公地址</div><div class="info-val">%s<span class="info-val--nowrap">（邮编 %s）</span></div></div></div>
    </div>
    <div>
      <div class="contact-qr" style="background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px">
        <img src="/assets/img/qr-contact.png" alt="扫码咨询">
        <p>扫码添加微信咨询（微信号：%s）</p>
      </div>
      <div class="form-note" style="margin-top:20px">
        <h3>免费检索与初步评估</h3>
        <p>如需商标/专利检索或初步评估，请通过电话、微信或邮箱说明业务类型、企业情况与期望时间，我们将安排专业顾问与您对接。</p>
        <a class="btn btn--primary" href="tel:%s">立即致电 %s</a>
      </div>
    </div>
  </div>
</div>''' % (CONTACT["person"], CONTACT["mobile"], CONTACT["tel"], CONTACT["email"], CONTACT["qq"], CONTACT["worktime"], CONTACT["address_full"], CONTACT["postcode"], CONTACT["wechat"], CONTACT["mobile"], CONTACT["mobile"])
    write("contact.html", page(*seo("contact"), "contact.html", body, active="contact", jsonld=web_page_jsonld("联系我们", "联系方式与咨询方式", "contact.html", "ContactPage")))

# ============ 网站地图页 ============
def build_sitemap_html():
    groups = [
        ("首页", [("首页", "")]),
        ("关于莞促", [(l,h) for l,h in NAV[1]["children"]]),
        ("专业服务", [("服务总览", "services.html")]+[(l,h) for l,h in NAV[2]["children"]]),
        ("东莞本地服务", [(c["kw"], c["file"]) for c in CITY_PAGES]),
        ("服务与资讯", [("服务流程","process.html"),("新闻资讯","news.html"),("通知公告","notice.html"),("政策速递","policy.html"),("知产课堂","knowledge.html"),("成功案例","cases.html"),("常见问题","faq.html"),("联系我们","contact.html")]),
        ("资讯文章", [(n["title"], n["file"]) for n in NEWS]),
    ]
    cols = "".join('''<div class="sitemap-col"><h4>%s</h4>%s</div>''' % (g, "".join('<a href="/%s">%s</a>' % (h,l) for l,h in items)) for g,items in groups)
    body = ph("网站地图", "快速了解网站全部栏目", "SITEMAP") + '''
<div class="container" style="padding-top:36px;padding-bottom:80px">
  <div class="sitemap-grid">%s</div>
</div>''' % cols
    write("sitemap.html", page(*seo("sitemap"), "sitemap.html", body, active="", jsonld=web_page_jsonld("网站地图", "网站栏目导航", "sitemap.html")))

def main():
    build_index(); build_about(); build_group(); build_culture(); build_team(); build_honors()
    build_services()
    for s in SERVICES: build_service_detail(s)
    build_city_pages()
    build_process(); build_news(); build_articles(); build_cases(); build_faq(); build_contact(); build_sitemap_html()
    print("PAGES BUILT")

if __name__ == "__main__":
    main()
