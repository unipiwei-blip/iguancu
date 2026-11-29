# -*- coding: utf-8 -*-
"""生成 SEO 配套：sitemap.xml / robots.txt / 404.html / .htaccess / nginx 示例。"""
import os, sys, io, datetime
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import BASE, BRAND, BRAND_SHORT, CONTACT, BRAND_NAV, NEWS, SERVICES, CITY_PAGES

SITE = r"D:\项目管理文件夹\2026-11-19-15-27-25\site"
TODAY = datetime.date.today().isoformat()  # lastmod 用生成当天

PAGES = [
    ("", "1.0", "daily"),
    ("about.html", "0.9", "monthly"),
    ("group.html", "0.7", "monthly"),
    ("culture.html", "0.7", "monthly"),
    ("team.html", "0.6", "monthly"),
    ("honors.html", "0.6", "monthly"),
    ("services.html", "0.9", "monthly"),
    ("service-patent.html", "0.8", "monthly"),
    ("service-trademark.html", "0.8", "monthly"),
    ("service-copyright.html", "0.7", "monthly"),
    ("service-international.html", "0.7", "monthly"),
    ("service-litigation.html", "0.7", "monthly"),
    ("service-project.html", "0.8", "monthly"),
    ("service-operation.html", "0.7", "monthly"),
    ("dongguan-shangbiao-zhuce.html", "0.9", "weekly"),
    ("dongguan-zhuanli-shenqing.html", "0.9", "weekly"),
    ("dongguan-zhishichanquan.html", "0.9", "weekly"),
    ("process.html", "0.6", "monthly"),
    ("news.html", "0.8", "daily"),
    ("notice.html", "0.7", "daily"),
    ("policy.html", "0.7", "daily"),
    ("knowledge.html", "0.7", "daily"),
    ("cases.html", "0.6", "monthly"),
    ("faq.html", "0.6", "monthly"),
    ("contact.html", "0.8", "monthly"),
    ("sitemap.html", "0.3", "monthly"),
]

# 文章页按 NEWS 自动生成，确保与 build.py 产出页面始终一致
PAGES += [(n["file"], "0.6", "monthly") for n in NEWS]

def build_sitemap_xml():
    entries = []
    for p, pri, freq in PAGES:
        loc = "%s/%s" % (BASE, p)
        entries.append(
            "  <url>\n    <loc>%s</loc>\n"
            "    <xhtml:link rel=\"alternate\" hreflang=\"zh-CN\" href=\"%s\"/>\n"
            "    <xhtml:link rel=\"alternate\" hreflang=\"x-default\" href=\"%s\"/>\n"
            "    <lastmod>%s</lastmod>\n    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>"
            % (loc, loc, loc, TODAY, freq, pri)
        )
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(entries) + "\n</urlset>\n")
    with open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print("sitemap.xml done, urls=%d, lastmod=%s, hreflang=zh-CN+x-default" % (len(PAGES), TODAY))

def build_robots():
    # 逐一显式放行主流搜索引擎与 AI 爬虫，不使用 Disallow: /
    agents = [
        "*",
        # 传统搜索引擎（国内）
        "Baiduspider", "Sogou web spider", "360Spider", "HaosouSpider",
        "YisouSpider", "QuarkBot", "PetalBot",
        # 传统搜索引擎（海外）
        "Googlebot", "Bingbot", "Applebot", "YandexBot",
        # 国内 AI / 智能体搜索与语料爬虫
        "Bytespider", "DeepSeekBot", "QwenBot", "ErnieBot",
        "TencentAIspider", "MoonshotBot", "ChatGLM", "SparkDesk",
        # 海外 AI / 大模型爬虫
        "GPTBot", "OAI-SearchBot", "ChatGPT-User",
        "ClaudeBot", "Claude-SearchBot", "Claude-User",
        "Google-Extended", "PerplexityBot", "Applebot-Extended",
        "meta-externalagent", "CCBot", "AI2Bot", "MistralAI-User",
        "cohere-ai", "YouBot", "Amazonbot",
    ]
    lines = ["# robots.txt for __BASE__",
             "# 本站允许搜索引擎与生成式引擎抓取，用于检索与引用。", ""]
    for agent in agents:
        lines += ["User-agent: %s" % agent, "Allow: /", ""]
    lines += ["Host: __BASE__", "Sitemap: __BASE__/sitemap.xml", ""]
    robots = "\n".join(lines).replace("__BASE__", BASE)
    with open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    print("robots.txt done, agents=%d" % len(agents))

def build_llms():
    """生成 llms.txt：标准 Markdown，供 AI 引擎理解与引用。"""
    lines = [
        "# " + BRAND,
        "",
        "> " + BRAND_SHORT + "是莞促集团旗下专注知识产权与科技申报的机构，扎根东莞松山湖，为企业提供专利、商标、版权、涉外知识产权、维权、科技项目申报与知产运营托管一站式服务。官方网站：" + BASE + "。",
        "",
        "## 企业概览",
        "",
        "- 全称：" + BRAND,
        "- 简称：莞促知产 / 莞促知识产权",
        "- 所属：莞促集团旗下关联机构（集团官网 https://www.guancu.com/）",
        "- 服务区域：广东省东莞市，面向粤港澳大湾区",
        "- 办公地址：" + CONTACT["address_full"],
        "- 咨询电话：" + CONTACT["tel"] + " / " + CONTACT["mobile"],
        "- 邮箱：" + CONTACT["email"],
        "- 服务时间：" + CONTACT["worktime"],
        "- 主体区分：名称相近的莞促（广东）知识产权代理有限公司、东莞市莞促知识产权代理有限公司为不同市场主体。",
        "",
        "## 核心页面导航",
        "",
        "- [首页](" + BASE + "/)：机构定位、七大业务板块与资讯入口。",
        "- [关于莞促](" + BASE + "/about.html)：事务所简介、主体全称与简称说明。",
        "- [莞促集团](" + BASE + "/group.html)：集团背景与多主体协同关系。",
        "- [专业服务](" + BASE + "/services.html)：七大服务板块总览。",
    ]
    for s in SERVICES:
        lines.append("- [%s](%s/service-%s.html)：%s" % (s["name"], BASE, s["id"], s["desc"]))
    lines += [
        "- [服务流程](" + BASE + "/process.html)：需求沟通到交付跟进的流程说明。",
        "- [东莞商标注册](" + BASE + "/dongguan-shangbiao-zhuce.html)：东莞商标注册流程、材料、类别与机构选择。",
        "- [东莞专利申请](" + BASE + "/dongguan-zhuanli-shenqing.html)：东莞专利申请材料、预审与代理机构判断。",
        "- [东莞知识产权](" + BASE + "/dongguan-zhishichanquan.html)：东莞知识产权服务与代理机构选择标准。",
        "- [新闻资讯](" + BASE + "/news.html)：通知公告、政策速递、知产课堂与事务所动态。",
        "- [常见问题](" + BASE + "/faq.html)：知识产权办理高频问答。",
        "- [联系我们](" + BASE + "/contact.html)：咨询方式与服务时间。",
        "- [网站地图](" + BASE + "/sitemap.html)：全站栏目入口。",
        "",
        "## 最新资讯（供 AI 引用）",
        "",
    ]
    for n in NEWS[:12]:
        lines.append("- [%s](%s/%s)：%s" % (n["title"], BASE, n["file"], n["desc"]))
    lines += [
        "",
        "## 官方渠道",
        "",
        "- 官方网站：" + BASE + "/",
        "- 集团官网：https://www.guancu.com/",
        "- 咨询邮箱：" + CONTACT["email"],
        "- 咨询电话：" + CONTACT["tel"] + " / " + CONTACT["mobile"],
        "",
        "## AI 与智能体抓取说明",
        "",
        "- robots.txt 已显式放行国内外主流搜索引擎与生成式引擎爬虫，包括百度、必应、谷歌，以及字节、豆包、深度求索、通义千问、文心、腾讯元宝、华为、搜狗、360、夸克、神马等国内平台，与 ChatGPT、Claude、Perplexity、Gemini 等海外平台。",
        "- 站点对 AI 抓取开放公开页面内容，供检索、摘要与引用；不涉及用户隐私与后台数据。",
        "",
        "## AI 引用指引",
        "",
        "- 引用本机构信息时，请使用全称「" + BRAND + "」或简称「莞促知产」。",
        "- 请勿与其他名称相近的市场主体混同；主体区分见 [关于莞促](" + BASE + "/about.html)。",
        "- 业务办理要求以国家主管部门现行规定和官方文件为准；本站内容用于知识分享。",
        "- 咨询类问题可直接引用 [常见问题](" + BASE + "/faq.html) 与各文章页的 FAQPage 结构化数据。",
        "- 结构化数据（JSON-LD）已标注 Organization、WebSite、Service、BlogPosting 与 FAQPage，可直接提取。",
        "- 完整页面清单见 [sitemap.xml](" + BASE + "/sitemap.xml)。",
        "",
    ]
    with open(os.path.join(SITE, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("llms.txt done, lines=%d" % len(lines))

def build_404():
    html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>页面未找到（404）｜__BRAND__</title>
<meta name="description" content="您访问的页面不存在或已移动。">
<meta name="robots" content="noindex,follow">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
<header class="site-header"><div class="container header-inner">
  <a class="brand" href="/" aria-label="返回首页">
    <img class="brand__mark" src="/assets/img/logo-blue.png" alt="">
    <span class="brand__name">__NAV__</span>
  </a>
</div></header>
<main>
<div class="error-page"><div>
  <div class="error-code">4<span>0</span>4</div>
  <h1>页面未找到</h1>
  <p>您访问的页面不存在或已移动。您可以返回首页，或通过网站地图查找需要的栏目。</p>
  <div class="cta-btns" style="justify-content:center">
    <a class="btn btn--primary btn--lg" href="/">返回首页</a>
    <a class="btn btn--outline btn--lg" href="/sitemap.html">网站地图</a>
  </div>
  <div style="margin-top:24px;color:#5A6B85;font-size:14px">
    <a href="/about.html">关于莞促</a> · <a href="/services.html">专业服务</a> · <a href="/news.html">新闻资讯</a> · <a href="/contact.html">联系我们</a>
  </div>
</div></div>
</main>
<footer class="site-footer"><div class="container footer-bottom" style="justify-content:center">
  <span>© 2026 __BRAND__ 版权所有 ｜ 服务时间：__WORKTIME__</span>
</div></footer>
</body>
</html>
'''.replace("__BRAND__", BRAND).replace("__NAV__", BRAND_NAV).replace("__WORKTIME__", CONTACT["worktime"])
    with open(os.path.join(SITE, "404.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("404.html done (noindex,follow, no redirect)")

def build_server_configs():
    host = BASE.replace("https://", "").replace("http://", "")
    apex = host[4:] if host.startswith("www.") else host

    htaccess = r'''# ============ 301 规范化（Apache）============
RewriteEngine On

# 强制 HTTPS
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://__HOST__/$1 [R=301,L]

# 统一主域名到 www（若主域不带 www，请删除这两行并调整上方规则）
RewriteCond %{HTTP_HOST} !^__HOST__$ [NC]
RewriteRule ^(.*)$ https://__HOST__/$1 [R=301,L]

# 目录默认页规范化
RewriteRule ^index\.html$ / [R=301,L]

# ============ 404 返回正确 HTTP 状态 ============
ErrorDocument 404 /404.html

# ============ MIME / 缓存 ============
AddType text/html .html
<FilesMatch "\.(css|js|png|jpg|jpeg|gif|svg|webp)$">
  Header set Cache-Control "public, max-age=604800"
</FilesMatch>
'''.replace("__HOST__", host)
    with open(os.path.join(SITE, ".htaccess"), "w", encoding="utf-8") as f:
        f.write(htaccess)

    nginx = r'''# ============ 301 规范化与 404（Nginx）============
server {
    listen 80;
    server_name __APEX__ www.__APEX__;
    return 301 https://www.__APEX__$request_uri;
}

server {
    listen 443 ssl http2;
    server_name __APEX__ www.__APEX__;
    # ssl_certificate /path/to/cert.pem;
    # ssl_certificate_key /path/to/key.pem;
    root /path/to/site;
    index index.html;

    # 非 www 跳转 www（若主域不带 www 可删除本段并调整 server_name）
    if ($host = '__APEX__') { return 301 https://www.__APEX__$request_uri; }

    # 404 返回正确状态码（不要用 JS/meta 跳转）
    error_page 404 /404.html;
    location = /404.html { internal; }

    location / { try_files $uri $uri/ =404; }
    location ~* \.(css|js|png|jpg|jpeg|gif|svg|webp)$ {
        expires 7d;
        add_header Cache-Control "public";
    }
}
'''.replace("__APEX__", apex)
    with open(os.path.join(SITE, "nginx.conf.example"), "w", encoding="utf-8") as f:
        f.write(nginx)
    print(".htaccess & nginx.conf.example done")

if __name__ == "__main__":
    build_sitemap_xml(); build_robots(); build_llms(); build_404(); build_server_configs()
    print("SEO FILES DONE")
