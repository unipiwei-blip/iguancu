# -*- coding: utf-8 -*-
"""SEO/GEO 自检：0 错误 0 提示才算通过。"""
import os, sys, io, re, glob, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import BASE, NEWS, SERVICES, CITY_PAGES

SITE = r"D:\项目管理文件夹\2026-11-19-15-27-25\site"
os.chdir(SITE)
errors, warns = [], []

def err(msg): errors.append(msg)
def warn(msg): warns.append(msg)

files = sorted(f for f in glob.glob('**/*.html', recursive=True) if not f.startswith('.git'))
expected = {'index.html', '404.html'}
expected.update(n['file'] for n in NEWS)
expected.update('service-%s.html' % s['id'] for s in SERVICES)
expected.update(c['file'] for c in CITY_PAGES)

# 1 页面集合
for f in files:
    if f.replace('\\', '/') not in expected and f not in ('about.html','group.html','culture.html','team.html','honors.html','services.html','process.html','news.html','notice.html','policy.html','knowledge.html','cases.html','faq.html','contact.html','sitemap.html'):
        warn('未登记页面：' + f)

# 2 基础 head / lang / hreflang / canonical / HTTPS
for f in files:
    s = io.open(f, encoding='utf-8').read()
    if '<html lang="zh-CN">' not in s: err('lang 非 zh-CN：' + f)
    if f == '404.html':
        if 'rel="canonical"' in s: err('404 不应有 canonical')
        if 'og:title' in s: err('404 不应有 OG')
        if 'noindex,follow' not in s: err('404 缺 noindex,follow')
        continue
    if 'rel="canonical"' not in s: err('缺 canonical：' + f)
    if 'hreflang="zh-CN"' not in s or 'hreflang="x-default"' not in s: err('缺 hreflang：' + f)
    if 'og:title' not in s: err('缺 OG：' + f)
    if 'name="author"' in s or '"author"' in s: err('含作者字段：' + f)
    for u in re.findall(r'(?:rel="canonical" href|property="og:url" content|hreflang="[^"]+" href)="([^"]+)"', s):
        if not u.startswith('https://'): err('非 HTTPS 链接：%s -> %s' % (f, u))

# 3 JSON-LD：每页 @graph 含 Organization + WebSite；文章 BlogPosting；FAQ 页 FAQPage
for f in files:
    if f == '404.html': continue
    s = io.open(f, encoding='utf-8').read()
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    if not m: err('缺 JSON-LD：' + f); continue
    try: ld = json.loads(m.group(1))
    except Exception as e: err('JSON-LD 解析失败：%s %s' % (f, e)); continue
    nodes = ld.get('@graph', [ld]) if isinstance(ld, dict) else []
    types = {n.get('@type') for n in nodes if isinstance(n, dict)}
    if 'Organization' not in types: err('JSON-LD 缺 Organization：' + f)
    if 'WebSite' not in types: err('JSON-LD 缺 WebSite：' + f)
    if f.startswith('news' + os.sep):
        if 'BlogPosting' not in types: err('文章页非 BlogPosting：' + f)
        post = next((n for n in nodes if n.get('@type') == 'BlogPosting'), {})
        for key in ('datePublished', 'dateModified', 'image', 'publisher'):
            if key not in post: err('BlogPosting 缺 %s：%s' % (key, f))
        if 'author' in post: err('BlogPosting 不应含 author：' + f)
    if f == 'index.html' and 'Service' not in types: err('首页缺 Service：' + f)
    if f == 'services.html' and 'Service' not in types: err('服务总览缺 Service：' + f)
    if f.startswith('service-') and 'Service' not in types: err('服务页缺 Service：' + f)
    if 'faq-item' in s and 'FAQPage' not in types: err('含FAQ但未标 FAQPage：' + f)

# 4 robots
robots = io.open('robots.txt', encoding='utf-8').read()
for ua in ['*','Baiduspider','Googlebot','Bingbot','GPTBot','OAI-SearchBot','ChatGPT-User',
           'Bytespider','ClaudeBot','Google-Extended','PerplexityBot',
           'Sogou web spider','360Spider','QuarkBot','PetalBot','YisouSpider',
           'DeepSeekBot','QwenBot','ErnieBot','TencentAIspider','MoonshotBot']:
    if not re.search(r'User-agent:\s*' + re.escape(ua) + r'\s*\nAllow:\s*/', robots): err('robots 未放行：' + ua)
if 'Disallow: /' in robots: err('robots 存在 Disallow: / 误伤')
if 'Host: ' + BASE not in robots: err('robots 缺 Host')
if 'Sitemap: ' + BASE + '/sitemap.xml' not in robots: err('robots 缺 Sitemap')

# 5 llms.txt
if not os.path.exists('llms.txt'): err('llms.txt 不存在')
else:
    llms = io.open('llms.txt', encoding='utf-8').read()
    for sec in ['# ', '## 企业概览', '## 核心页面导航', '## 最新资讯', '## 官方渠道', '## AI 与智能体抓取说明', '## AI 引用指引']:
        if sec not in llms: err('llms.txt 缺章节：' + sec)
    for n in NEWS[:3]:
        if n['file'] not in llms: err('llms.txt 缺资讯链接：' + n['file'])
    if not re.search(r'^\- \[.+\]\(https://', llms, re.M): err('llms.txt 链接格式非标准 Markdown')

# 6 sitemap
sm = io.open('sitemap.xml', encoding='utf-8').read()
urls = re.findall(r'<loc>(.*?)</loc>', sm)
actual = {'https://www.iguancu.cn/' + f.replace('\\','/') for f in files if f != '404.html'}
actual.discard('https://www.iguancu.cn/index.html'); actual.add('https://www.iguancu.cn/')
if set(urls) != actual:
    err('sitemap URL 不一致，多：%s 缺：%s' % (set(urls)-actual, actual-set(urls)))
if sm.count('hreflang="zh-CN"') != len(urls) or sm.count('hreflang="x-default"') != len(urls):
    err('sitemap hreflang 未覆盖全部 URL')
if any('<lastmod>' not in u for u in re.findall(r'<url>(.*?)</url>', sm, re.S)): err('sitemap 缺 lastmod')

# 7 TDK
for f in files:
    if f == '404.html': continue
    s = io.open(f, encoding='utf-8').read()
    t = re.search(r'<title>(.*?)</title>', s)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    k = re.search(r'<meta name="keywords" content="([^"]*)"', s)
    if not t or not d or not k: err('TDK 缺失：' + f); continue
    if len(t.group(1)) > 30: err('title 超 30 汉字：%s (%d)' % (f, len(t.group(1))))
    if not 40 <= len(d.group(1)) <= 120: warn('description 长度建议 40-120：%s (%d)' % (f, len(d.group(1))))

print('检查页面数:', len(files))
print('ERRORS=', len(errors))
for e in errors: print('  [E]', e)
print('WARNS=', len(warns))
for w in warns: print('  [W]', w)
if not errors and not warns:
    print('SELFCHECK PASSED: 0 errors, 0 warnings')
    sys.exit(0)
sys.exit(1)
