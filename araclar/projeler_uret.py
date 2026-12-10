#!/usr/bin/env python3
"""Proje sayfalarını tek şablondan üretir: projelerim/<ad>/index.html
Kullanım (depo kökünden): python3 araclar/projeler_uret.py
Ortak stil ve betik: projelerim/proje.css, projelerim/proje.js"""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'projelerim')
SITE = 'https://tahirdogan.com'

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
DOWN = '<svg class="dn" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
MONO = '<svg class="mk" viewBox="0 0 512 496" aria-hidden="true"><path d="M505.75 255C505.75 400.11 404.92 490 248.75 490H229.75V44.43C146.05 47.95 80.95 75.41 35.23 129.29L6.26 104.71C63.29 37.49 145.49 6 248.75 6C398.03 6 505.75 109.25 505.75 255ZM267.74 451.34C392.56 444.83 467.75 372.21 467.75 255C467.75 136.85 386.24 52.79 267.74 44.81Z"/></svg>'
CLAWD_PX = ('<svg class="px" viewBox="-2 -3 20 14" aria-hidden="true" style="background:#0f0f12"><rect class="cb" x="2" y="0" width="12" height="5"/>'
            '<rect class="cb" x="0" y="2" width="2" height="2"/><rect class="cb" x="14" y="2" width="2" height="2"/><rect fill="#0f0f12" x="4" y="1" width="1" height="2"/>'
            '<rect fill="#0f0f12" x="11" y="1" width="1" height="2"/><rect class="cb" x="3" y="5" width="1" height="3"/><rect class="cb" x="5" y="5" width="1" height="3"/>'
            '<rect class="cb" x="10" y="5" width="1" height="3"/><rect class="cb" x="12" y="5" width="1" height="3"/></svg>')

def icon(slug, size=78):
    if slug == 'clawd':
        return CLAWD_PX
    return f'<img src="../../img/{slug}.png" width="{size}" height="{size}" alt="">'

ORDER = ['kerteriz', 'borsa-tahtasi', 'ozunde', 'clawd']
NAMES = {'kerteriz': 'Kerteriz', 'borsa-tahtasi': 'Borsa Tahtası', 'ozunde': 'Özünde', 'clawd': 'Clawd'}

NAV_LINKS = ('<a href="../../#hakkimda">Hakkımda</a><a class="on" href="../../#projeler" aria-current="true">Projeler</a>'
             '<a href="../../#deneyim">Deneyim</a><a href="../../#horomania" lang="en">Horomania</a><a href="../../#iletisim">İletişim</a>')

def page(p):
    slug = p['slug']; i = ORDER.index(slug)
    nxt = ORDER[(i + 1) % 4]; prv = ORDER[(i - 1) % 4]
    meta = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p['meta'])
    facts = ''.join(
        f'<div class="p-fact rv"><p class="k"><span>{k}</span><b>{n:02d}</b></p><h3>{h}</h3><p>{t}</p></div>'
        for n, (k, h, t) in enumerate(p['facts'], 1))
    chips = ''.join(f'<span{(" lang=\"en\"" if en else "")}>{c}</span>' for c, en in p['chips'])
    feats = ''
    if p.get('features'):
        lb, h2, intro, items = p['features']
        cells = ''.join(f'<div class="rv"><b>{n:02d}</b><h3>{h}</h3><p>{t}</p></div>' for n, (h, t) in enumerate(items, 1))
        feats = f'''
<section class="p-sec" id="ozellikler">
  <div class="wrap">
    <div class="sh rv"><div><p class="lb">{lb}</p><h2>{h2}</h2></div><p>{intro}</p></div>
    <div class="p-feat">{cells}</div>
  </div>
</section>'''
    demo = p.get('demo', '')
    gal = p.get('gallery', '')
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['name']} | Tahir Doğan</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{SITE}/projelerim/{slug}/">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="Tahir Doğan"><meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{p['name']} | Tahir Doğan"><meta property="og:description" content="{p['desc']}">
<meta property="og:url" content="{SITE}/projelerim/{slug}/"><meta property="og:image" content="{SITE}/og-image.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#15171b">
<link rel="icon" href="../../favicon.ico?v=td3" sizes="32x32">
<link rel="icon" href="../../favicon.svg?v=td3" type="image/svg+xml">
<link rel="apple-touch-icon" href="../../apple-touch-icon.png?v=td3">
<link rel="manifest" href="../../site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@200..700&family=Geist+Mono:wght@400..600&display=swap">
<script>{{try{{const t=localStorage.getItem('td-theme');if(t==='light')document.documentElement.dataset.theme='light'}}catch(e){{}}}}</script>
<link rel="stylesheet" href="../proje.css">
<script defer src="../proje.js"></script>
</head>
<body>
<canvas id="fx" aria-hidden="true"></canvas>

<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="brand" href="../../" aria-label="Tahir Doğan, ana sayfa">{MONO}<span>Tahir Doğan</span></a>
    <nav class="links" aria-label="Bölümler"><span class="uline" aria-hidden="true"></span>{NAV_LINKS}</nav>
    <button class="ib" id="tema" type="button" aria-label="Açık temaya geç"></button>
    <button class="ib menu" id="menu" type="button" aria-label="Menüyü aç" aria-expanded="false" aria-controls="sheet"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M4 9h16M4 15h16"/></svg></button>
  </div>
  <div class="sheet" id="sheet"><div><div class="wrap">{NAV_LINKS.replace(' class="on"', '').replace(' aria-current="true"', '')}</div></div></div>
  <div class="prog" id="prog" aria-hidden="true"></div>
</header>

<main>
<section class="p-hero" id="ust">
  <div class="wrap p-hero-in">
    <div class="crumb in" style="--d:0s"><a href="../../#proje-{slug}">{BACK}Projeler</a><span>Proje <b>{i + 1:02d}</b> / 04</span></div>
    <div>
      <p class="lb in" style="--d:.04s">{p['eyebrow']}</p>
      <div class="p-title in" style="--d:.1s">{icon(slug)}<h1>{p['name']}</h1></div>
      <p class="p-lead in" style="--d:.18s">{p['lead']}</p>
      <dl class="p-meta in" style="--d:.26s">{meta}</dl>
      <div class="btns in" style="--d:.34s">{p['buttons']}</div>
    </div>
    <div>
      <div class="p-vis {p['tone']} in" style="--d:.12s">{p['vis']}</div>
      <p class="v-hint in" style="--d:.5s">{p['hint']}</p>
    </div>
  </div>
</section>

<section class="p-sec">
  <span class="num" aria-hidden="true">{i + 1:02d}</span>
  <div class="wrap p-two">
    <div class="rv"><p class="lb">Proje</p><h2>{p['h2']}</h2></div>
    <div class="rv"><p class="p-desc">{p['about']}</p><div class="chips">{chips}</div></div>
  </div>
</section>

<section class="p-sec">
  <div class="wrap">
    <div class="sh rv"><div><p class="lb">Kısaca</p><h2>Üç <em>başlıkta.</em></h2></div><p>{p['facts_intro']}</p></div>
    <div class="p-facts">{facts}</div>
  </div>
</section>
{demo}{gal}{feats}

<section class="p-next">
  <div class="wrap">
    <div class="p-end rv"><p>{p['end']}</p><div class="btns">{p['end_buttons']}</div></div>
    <a class="nx" href="../{nxt}/"><span><span class="lb">Sonraki proje</span><span class="nx-n">{icon(nxt, 84)}<span>{NAMES[nxt]}</span></span></span><span class="nx-a" aria-hidden="true">{ARROW}</span></a>
    <div class="nx-row"><a href="../{prv}/">{BACK}Önceki: {NAMES[prv]}</a><a href="../../#proje-{slug}">Bütün projeler{ARROW}</a></div>
  </div>
</section>
</main>

<footer class="foot"><div class="wrap"><span>© 2026 Tahir Doğan, İstanbul.</span><button class="up" id="up" type="button">Başa dön{UP}</button></div></footer>
</body>
</html>
'''

def btn(label, href, kind='', icon_svg=EXT, lang=''):
    cls = 'btn bp' if kind == 'p' else 'btn'
    la = f' lang="{lang}"' if lang else ''
    return f'<a class="{cls}"{la} href="{href}">{label}{icon_svg}</a>'

KER_VIS = '''<div class="vis">
        <div class="kr">
          <svg viewBox="0 0 260 260" aria-hidden="true"><g transform="rotate(-90 130 130)">
            <circle class="r-tr" cx="130" cy="130" r="112"/><circle class="r-ar" id="r1" cx="130" cy="130" r="112" pathLength="100" style="stroke:#e9ebef;stroke-dasharray:78 100"/>
            <circle class="r-tr" cx="130" cy="130" r="92"/><circle class="r-ar" id="r2" cx="130" cy="130" r="92" pathLength="100" style="stroke:#6c9bd2;stroke-dasharray:64 100"/>
            <circle class="r-tr" cx="130" cy="130" r="72"/><circle class="r-ar" id="r3" cx="130" cy="130" r="72" pathLength="100" style="stroke:#8e939b;stroke-dasharray:46 100"/>
          </g></svg>
          <div class="kl">
            <div><i style="--c:#e9ebef"></i>Hazırlık<b id="kv1">78</b></div>
            <div><i style="--c:#6c9bd2"></i>Uyku<b id="kv2">64</b></div>
            <div><i style="--c:#8e939b"></i>Aktivite yükü<b id="kv3">46</b></div>
            <button class="kb" id="krYen" type="button">Yeni örnek</button>
            <small>Örnek değerler, gerçek ölçüm değil</small>
          </div>
        </div>
        <svg class="ecg" viewBox="0 0 600 56" preserveAspectRatio="none" aria-hidden="true"><path class="e0" d="M0 34H90l10-8 9 8h38l7-28 9 46 7-20h60l10-8 9 8h38l7-28 9 46 7-20h60l10-8 9 8h38l7-28 9 46 7-20H600"/><path class="e1" pathLength="1000" d="M0 34H90l10-8 9 8h38l7-28 9 46 7-20h60l10-8 9 8h38l7-28 9 46 7-20h60l10-8 9 8h38l7-28 9 46 7-20H600"/></svg>
      </div>'''

BOR_VIS = '''<div class="vis">
        <div class="phone ph-l"><img src="../../img/borsa-ekran.jpg" width="500" height="1000" alt="Borsa Tahtası portföy ekranı, örnek veriyle"></div>
        <div class="chart" id="chart" role="button" tabindex="0" aria-label="Örnek grafiği ilerlet"><div class="cc-h"><span>Örnek hisse</span><b id="ccV">207,13</b><em id="ccP">+0,00%</em></div><svg viewBox="0 0 220 80" preserveAspectRatio="none" aria-hidden="true"><path id="ccA" class="cc-a" d=""/><path id="ccL" class="cc-l" d=""/></svg><small>Örnek veri, gerçek fiyat değil</small></div>
      </div>'''

OZ_VIS = '''<div class="vis" id="ozVis">
        <svg class="leaf" style="--l:8%;--w:20px;--t:11s;--dl:0s;--sx:40px" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15zm0 0 9-9"/></svg>
        <svg class="leaf" style="--l:26%;--w:14px;--t:13s;--dl:2.5s;--sx:-30px;--lc:#e9ebef" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15zm0 0 9-9"/></svg>
        <svg class="leaf" style="--l:70%;--w:18px;--t:12s;--dl:1.2s;--sx:24px" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15zm0 0 9-9"/></svg>
        <svg class="leaf" style="--l:88%;--w:12px;--t:14s;--dl:4s;--sx:-44px;--lc:#a9c6ea" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15zm0 0 9-9"/></svg>
        <div class="phone"><img src="../../img/ozunde-ekran.jpg" width="500" height="1000" alt="Özünde sonuç ekranı: bir yüz temizleme jelinin öz puanı"></div>
        <div class="ozc"><b data-to="672">672</b><span>içerik sözlükte</span></div>
      </div>'''

CL_VIS = '''<div class="vis" id="clVis">
        <div class="term"><div class="tb"><i></i><i></i><i></i><span>Claude Code</span></div><div class="tbody" aria-live="polite"><code id="tipC">/compact</code><span id="tipT">Konuşmayı özetleyip bağlamda yer açar. Konuşma kaldığı yerden sürer.</span><i class="caret" aria-hidden="true"></i></div></div>
        <div class="walk" id="walk"><div class="bub" id="bub" aria-live="polite"></div><button class="clawd" id="clawd" type="button" aria-label="Clawd'a dokun"><svg viewBox="-1 -2 18 12" aria-hidden="true" shape-rendering="crispEdges">
          <ellipse class="cs" cx="8" cy="9.2" rx="7" ry=".8"/>
          <g><rect class="cb" x="2" y="0" width="12" height="5"/><rect class="cb" x="0" y="2" width="2" height="2"/><rect class="cb" x="14" y="2" width="2" height="2"/><rect class="ce" x="4" y="1" width="1" height="2"/><rect class="ce" x="11" y="1" width="1" height="2"/></g>
          <g class="lA"><rect class="cb" x="3" y="5" width="1" height="3"/><rect class="cb" x="5" y="5" width="1" height="2"/><rect class="cb" x="10" y="5" width="1" height="3"/><rect class="cb" x="12" y="5" width="1" height="2"/></g>
          <g class="lB"><rect class="cb" x="3" y="5" width="1" height="2"/><rect class="cb" x="5" y="5" width="1" height="3"/><rect class="cb" x="10" y="5" width="1" height="2"/><rect class="cb" x="12" y="5" width="1" height="3"/></g>
        </svg></button></div>
      </div>'''

KER_DEMO = '''
<section class="p-sec" id="ornek">
  <div class="wrap">
    <div class="sh rv"><div><p class="lb">Örnek</p><h2>Kişisel <em>aralık.</em></h2></div><p>Kerteriz ölçümleri kişinin kendi geçmişiyle karşılaştırır. Aşağıda örnek bir HRV serisi var: mavi bant son 14 günün kişisel aralığı, sağdaki nokta bugün. Yeni gün ekledikçe pencere kayar.</p></div>
    <div class="demo rv">
      <div>
        <div class="demo-c"><svg id="bl" viewBox="0 0 640 250" role="img" aria-label="Son 14 günün örnek HRV değerleri ve bugünkü değer"></svg></div>
        <div class="lg" aria-hidden="true"><span><i></i>Kişisel aralık</span><span><i class="ln"></i>Ortalama</span><span><i class="dt"></i>Bugün</span></div>
      </div>
      <div class="demo-r">
        <p class="demo-k">Bugünkü HRV</p>
        <div class="demo-v"><span id="blN">0</span><small>ms</small></div>
        <p class="demo-s" id="blS" aria-live="polite"></p>
        <div class="demo-b"><button class="cb-b" id="blYeni" type="button">Yeni gün</button><button class="cb-b" id="blBas" type="button">Baştan</button></div>
        <p class="demo-n">Örnek veri. Gösterim sadeleştirildi; Kerteriz skorları birden çok girdiden hesaplar.</p>
      </div>
    </div>
  </div>
</section>'''

BOR_DEMO = '''
<section class="p-sec" id="ornek">
  <div class="wrap">
    <div class="sh rv"><div><p class="lb">Örnek</p><h2>İleriye dönük <em>izdüşüm.</em></h2></div><p>Hisse grafiğinin sağında 20 seanslık bir alan var. Orta çizgi son 60 seansın eğilimini, bantlar son 20 seansın oynaklığını ileriye taşır; her yeni kapanışla yeniden çizilir.</p></div>
    <div class="demo rv">
      <div>
        <div class="demo-c"><svg id="fan" viewBox="0 0 640 250" role="img" aria-label="Örnek bir hissenin son 60 seansı ve 20 seanslık izdüşüm bantları"></svg></div>
        <div class="lg" aria-hidden="true"><span><i class="hl"></i>Kapanış</span><span><i class="ln"></i>Eğilim</span><span><i></i>Koyu bant, yaklaşık %68</span><span><i class="l2"></i>Açık bant, %95</span></div>
      </div>
      <div class="demo-r">
        <p class="demo-k">Son kapanış</p>
        <div class="demo-v"><span id="fnV">0</span></div>
        <p class="demo-s" id="fnS" aria-live="polite"></p>
        <div class="demo-b"><button class="cb-b" id="fnIl" type="button">Bir seans ilerlet</button><button class="cb-b" id="fnYeni" type="button">Yeni örnek</button><button class="cb-b" id="fnGiz" type="button" aria-pressed="false">İzdüşümü gizle</button></div>
        <p class="demo-n">Örnek veri, gerçek fiyat değil. Gösterim sadeleştirildi; izdüşüm yatırım tavsiyesi değildir.</p>
      </div>
    </div>
  </div>
</section>'''

OZ_SHOTS = [
    ('1-ana-ekran', 'Ana ekran', 'Barkodu tara, içindekileri çek, listeyi yapıştır ya da ürünü ara.', 'Özünde ana ekranı'),
    ('2-sonuc', 'Sonuç', 'Öz puanı ve ürünün sana göre olup olmadığı.', 'Özünde sonuç ekranı'),
    ('3-kimlere-uygun', 'Kimlere uygun', 'Dikkat isteyen içerikler ve cilt tiplerine göre uygunluk.', 'Özünde, kimlere uygun bölümü'),
    ('4-sozluk', 'Sözlük', 'Her içeriğin ne işe yaradığı ve güvenli olup olmadığı.', 'Özünde içerik sözlüğü'),
    ('5-icerik-ayrintisi', 'İçerik ayrıntısı', 'Ne işe yarar, gözenek tıkama ve tahriş eğilimi.', 'Özünde, bir içeriğin ayrıntı ekranı'),
    ('6-profil', 'Profil', 'Cilt tipi ve hassasiyet; hepsi telefonda kalır.', 'Özünde profil ekranı'),
    ('7-urunlerim', 'Ürünlerim', 'Bakılan ve sevilen ürünler, puanlarıyla.', 'Özünde, ürünlerim ekranı'),
]
OZ_GAL = '''
<section class="p-sec" id="ekranlar">
  <div class="wrap">
    <div class="sh rv"><div><p class="lb">Ekranlar</p><h2>Uygulamanın <em>içinden.</em></h2></div><p>Google Play sayfasındaki ekran görüntüleri. Kaydırın, sürükleyin ya da okları kullanın.</p></div>
  </div>
  <div class="gal rv" id="gal" tabindex="0" aria-label="Özünde ekran görüntüleri">''' + ''.join(
    f'<figure><div class="ph"><img src="../../img/oz-{f}.jpg" width="500" height="1000" alt="{a}" loading="lazy" draggable="false"></div><figcaption><b>{n:02d}</b><span>{t}</span><small>{c}</small></figcaption></figure>'
    for n, (f, t, c, a) in enumerate(OZ_SHOTS, 1)) + '''</div>
  <div class="wrap"><div class="gal-ctl" style="margin-top:28px"><span class="gal-n" id="galN">01 / 07</span><button class="arr" id="galP" type="button" aria-label="Önceki ekran"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg></button><button class="arr" id="galI" type="button" aria-label="Sonraki ekran"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg></button></div></div>
</section>'''

PAGES = [
    dict(slug='kerteriz', name='Kerteriz', tone='t-ker',
         desc='Kerteriz: giyilebilir cihaz verilerini hazırlık, uyku ve aktivite yükü skorlarına dönüştüren Android uygulaması. Hesaplama cihazda.',
         eyebrow='Kişisel <span lang="en">Android</span> projesi',
         lead='Giyilebilir cihaz verilerini <em>anlaşılır göstergelere</em> dönüştürmek.',
         meta=[('Durum', "Google Play'de kapalı testte"), ('Platform', 'Android'), ('Yıl', '2026')],
         buttons=btn('Özellikler', '#ozellikler', 'p', DOWN) + btn('Gizlilik politikası', 'https://tahir000.github.io/kerteriz-gizlilik/'),
         vis=KER_VIS, hint='Halkalar örnek değerlerle kendiliğinden değişir; Yeni örnek düğmesine de dokunabilirsiniz.',
         h2='Ölçümden <em>anlama.</em>',
         about="Kerteriz, Fitbit ve Pixel gibi cihazların Health Connect'e yazdığı verileri okuyup hazırlık, uyku ve aktivite yükü skorlarına dönüştüren bir Android uygulaması. Ölçümleri kişinin kendi geçmişiyle karşılaştırır; açılıştaki Özet ekranı günün durumunu halka göstergelerle tek bakışta verir. Uygulama şu an Google Play'de kapalı testte.",
         chips=[('Flutter', 0), ('Android', 1), ('Health Connect', 0), ('Cihaz üzerinde hesaplama', 0)],
         facts_intro='Neden yapıldı, nasıl hesaplıyor ve veri nerede kalıyor.',
         facts=[('İhtiyaç', 'Ham verinin ötesini görmek', 'Nabız, uyku evreleri ve kalp atım hızı değişkenliği gibi ayrı ölçümleri kişisel bir referans çizgisi üzerinden birlikte değerlendirmek.'),
                ('Yaklaşım', 'Kişisel geçmişi esas almak', '14 günlük referans penceresiyle ölçümlerdeki değişimi ele alan bir metrik sistemi. Eksik veri olduğunda kalan girdilerin ağırlıkları yeniden dağıtılıyor; HRV vermeyen cihazlar için ayrı bir mod var.'),
                ('Gizlilik', 'Hesaplama cihazda', "Sağlık verilerini Health Connect'ten okuyor; tek yazma izni, kullanıcının eklediği su kayıtları için. Sunucu, reklam veya analiz kitaplığı kullanmıyor; veri yalnızca kullanıcının başlattığı dışa aktarmayla cihazdan çıkıyor.")],
         demo=KER_DEMO,
         features=('Neler sunuyor', 'Günlük duruma <em>farklı açılardan.</em>', "Özet ekranından widget'lara sekiz bölüm.",
                   [('Özet ekranı', 'Halka göstergeler; dokununca son ölçüm ve skorun hangi girdilerle hesaplandığı.'),
                    ('Hazırlık', 'HRV, dinlenme nabzı ve uyku gibi mevcut girdilerden bileşik bir skor.'),
                    ('Uyku ve uyku borcu', 'Süre, verim, uyku evreleri, düzenlilik ve 24 saatlik uyku penceresi haritası.'),
                    ('Aktivite yükü', 'Nabız bölgelerine dayalı günlük yük, kısa ve uzun dönem karşılaştırması, antrenmanlar.'),
                    ('Stres ve enerji', 'Gün içi stres ve enerji eğrisi; grafiklere dokununca büyüyen ayrıntılar.'),
                    ('Sabah check-in', 'Güne nasıl başladığını not etmek için kısa bir soru ve his günlüğü.'),
                    ('Su takibi', "Widget'tan tek dokunuşla su kaydı, günlük hedef ve aralığı ayarlanabilen hatırlatma."),
                    ('Widget seti', "Cam görünümlü özet ve su widget'ları; adım, kalori ve mesafe halkaları.")]),
         end='Arayüzde renklerin yanında sayı ve seviye etiketleri de kullanılıyor. Kerteriz kişisel takip amacı taşır; teşhis koymaz veya tedavi önermez.',
         end_buttons=btn('Gizlilik politikası', 'https://tahir000.github.io/kerteriz-gizlilik/')),
    dict(slug='borsa-tahtasi', name='Borsa Tahtası', tone='t-bor',
         desc='Borsa Tahtası: Borsa İstanbul hisseleri için portföy, grafik, teknik göstergeler, izdüşüm ve kural tabanlı sinyal skoru. Yatırım tavsiyesi değildir.',
         eyebrow='Web ve <span lang="en">Android</span> projesi',
         lead='Portföyü, sinyalleri ve gündemi <em>tek tahtada</em> görmek.',
         meta=[('Durum', "Web'de açık, Google Play'de kapalı testte"), ('Platform', 'Web ve Android'), ('Yıl', '2026')],
         buttons=btn('Web sürümünü aç', 'https://tahirdogan.online/borsa/', 'p') + btn('Özellikler', '#ozellikler', '', DOWN),
         vis=BOR_VIS, hint='Grafik saniyede bir seans ilerler; dokunursanız altı seans birden.',
         h2='Portföy ve <em>sinyal.</em>',
         about='Borsa İstanbul hisselerini izlemek için hazırladığım uygulama. Elimdeki ve izlediğim hisseleri, son seans değişimini ve kar/zararı bir arada gösterir; her hisse için grafik, teknik göstergeler ve kural tabanlı bir sinyal skoru üretir. Web sürümüne herkes kendi hesabını açarak girebilir; aynı sayfayı kullanan Android uygulaması fiyat bildirimi ve ana ekran bileşeni ekliyor.',
         chips=[('Web', 0), ('Android', 1), ('Supabase', 0), ('Teknik analiz', 0)],
         facts_intro='Skor nasıl çıkıyor, geçmişte nasıl sınanıyor ve nerede duruyor.',
         facts=[('Sinyal', 'Kural tabanlı skor', 'Her hisse için -100 ile +100 arası bir skor: hareketli ortalamalar, RSI, MACD, stokastik, Bollinger bantları ve hacim birlikte değerlendiriliyor; gerekçeler skorun yanında yazıyor.'),
                ('Sınama', 'Sinyal geçmişte ne yaptı?', 'Aynı kurallar hissenin iki yıllık verisine uygulanıyor; sinyalden 10 işlem günü sonraki ortalama getiri ve isabet oranı gösteriliyor.'),
                ('Sınır', 'Tavsiye değil', 'Sinyaller kurallardan üretilir ve yatırım tavsiyesi değildir. Uygulama alım satım yapmaz; yalnızca izleme ve not tutma aracıdır.')],
         demo=BOR_DEMO,
         features=('Neler sunuyor', 'Bir hisseye <em>birkaç açıdan.</em>', 'Portföyden gündeme sekiz bölüm. Aralık 2026 sürümüyle izdüşüm, karşıt görünüm ve zirveden düşüş uyarısı eklendi.',
                   [('Portföy', "Toplam değer, son seans değişimi, toplam kar/zarar ve BIST 100'e göre performans."),
                    ('Hisse ayrıntısı', 'Kapanış, ortalamalar, Bollinger, destek ve direnç, maliyet çizgisi, hacim ve RSI grafiği.'),
                    ('İzdüşüm', 'Grafiğin sağında, son 60 seansın eğilimi ve son 20 seansın oynaklığıyla çizilen 20 seanslık bant.'),
                    ('Karşıt görünüm', 'Zirveden uzaklık, dibe yakınlık ve göstergelerden -100 ile +100 arası bir kötümserlik ve iyimserlik ölçüsü; tanımlayıcıdır, tavsiye değildir.'),
                    ('Alarmlar', "Hisse başına üst ve alt fiyat alarmı, son bir yılın zirvesinden %30 ve %35 düşüş uyarısı; Android'de bildirim."),
                    ('Temel oranlar', 'F/K, PD/DD, FD/FAVÖK ve sektör medyanına göre fark; analist beklentileri.'),
                    ('Gündem', 'Günlük piyasa özeti, etiketli haberler, zirvesinden uzaklaşan hisseler, bilanço ve temettü takvimi.'),
                    ('İşlem günlüğü', 'Alış ve satış kaydı; adet, ortalama maliyet ve gerçekleşen kar/zarar kendiliğinden güncellenir.')]),
         end='Fiyat, oran ve haber verisi Borsa MCP üzerinden geliyor; sinyaller ve tahminler yatırım tavsiyesi değildir.',
         end_buttons=btn('Web sürümünü aç', 'https://tahirdogan.online/borsa/', 'p') + btn('Gizlilik politikası', 'https://tahirdogan.online/borsa/gizlilik/')),
    dict(slug='ozunde', name='Özünde', tone='t-oz',
         desc='Özünde: bakım ve makyaj ürünlerinin içindekiler listesini okuyup her içeriği açıklayan, cilt ve saç tipine uygunluğu söyleyen Android uygulaması.',
         eyebrow='Kişisel <span lang="en">Android</span> projesi',
         lead='Ürünün içinde ne olduğunu <em>anlaşılır</em> kılmak.',
         meta=[('Durum', "Google Play'de kapalı testte"), ('Platform', 'Android'), ('Yıl', '2026')],
         buttons=btn('Ekranlar', '#ekranlar', 'p', DOWN) + btn('Gizlilik politikası', 'https://tahirdogan.online/ozunde/gizlilik/'),
         vis=OZ_VIS, hint='Karta dokunun, yapraklar savrulsun.',
         h2='Etiketi <em>okumak.</em>',
         about='Özünde, bakım ve makyaj ürünlerinin içindekiler listesini okuyup her içeriğin ne işe yaradığını, dikkat gerektirip gerektirmediğini ve ürünün hangi cilt ya da saç tipine uygun olduğunu söyleyen bir Android uygulaması. Ürün kataloğu yok; uygulama listeyi kendisi değerlendirir ve 0 ile 100 arası bir öz puanı verir.',
         chips=[('Flutter', 0), ('Android', 1), ('Cihaz üzerinde yazı okuma', 0), ('Open Beauty Facts', 0)],
         facts_intro='Liste nasıl giriliyor, neye dayanıyor ve kime göre yorumlanıyor.',
         facts=[('Giriş', 'Dört yol', 'Barkodu taramak, içindekileri fotoğraflamak, listeyi yazmak ya da yapıştırmak veya ürünü markası ya da adıyla aramak.'),
                ('Sözlük', '672 içerik', "Yasak ve sınır bilgileri AB kozmetik yönetmeliğinin resmi metniyle ve Türkiye'deki yönetmeliğin ekleriyle karşılaştırıldı."),
                ('Kişisel', 'Sana göre', 'Cilt tipi, hassasiyet, saç tipi ve parfümsüz gibi tercihlere göre yorum; 32 ürün türünü ayırt eder, durulanan ürünleri ayrı değerlendirir.')],
         gallery=OZ_GAL,
         end='Özünde bilgilendirme içindir, tıbbi tavsiye değildir. Oranlar etikette yazmadığı için sonuç tahminidir.',
         end_buttons=btn('Gizlilik politikası', 'https://tahirdogan.online/ozunde/gizlilik/')),
    dict(slug='clawd', name='Clawd', tone='t-cl',
         desc="Clawd: Claude Code'un maskotundan esinlenen, masaüstünde dolaşan ve Claude Code komutlarıyla ilgili öneri veren piksel karakter. Windows ve macOS, açık kaynak.",
         eyebrow='Masaüstü karakteri, açık kaynak',
         lead='Ekranda dolaşan, <em>ipucu veren</em> küçük bir arkadaş.',
         meta=[('Durum', "Açık kaynak, GitHub'da"), ('Platform', 'Windows ve macOS'), ('Yıl', '2026')],
         buttons=btn("GitHub'da incele", 'https://github.com/tahir000/clawd', 'p') + btn('Neler yapar', '#ozellikler', '', DOWN),
         vis=CL_VIS, hint="Clawd'a dokunun: zıplar ve yeni bir öneri yazar. Uzun süre dokunulmazsa uyur.",
         h2='Piksel <em>piksel.</em>',
         about="Claude Code'un maskotu Clawd'dan esinlenen, masaüstünde dolaşan piksel bir karakter. Üzerine tıklayınca konuşur; Claude öndeyken Claude Code komutlarıyla ilgili kısa öneriler verir, boş kalınca uyur. Windows sürümü C#, macOS sürümü Swift ile yazıldı; kaynak kodu MIT lisansıyla GitHub'da.",
         chips=[('C#', 0), ('Swift', 1), ('Windows', 1), ('macOS', 0)],
         facts_intro='Karakter nereden geliyor, hangi sistemlerde çalışıyor ve hangi lisansla paylaşılıyor.',
         facts=[('Karakter', "Claude Code'un maskotu", "Claude Code'un açılış ekranındaki turuncu piksel karakterden esinlendi; çizimi kodla yapıldı."),
                ('İki sürüm', 'Windows ve macOS', "Windows sürümü C#, macOS sürümü Swift ile yazıldı. Windows sürümü henüz Windows'ta denenmedi."),
                ('Açık kaynak', 'MIT lisansı', "Kaynak kodu GitHub'da. Lisans yalnız kodu kapsar; Clawd karakteri Anthropic'e aittir.")],
         features=('Neler yapar', 'Dört <em>huy.</em>', 'Küçük bir masaüstü arkadaşının dört alışkanlığı.',
                   [('Dolaşır', 'Masaüstünde dolaşır; sürükleyip istediğiniz yere bırakabilirsiniz.'),
                    ('Konuşur', 'Üzerine tıklayınca söz balonuyla konuşur.'),
                    ('Öneri verir', 'Claude öndeyken Claude Code komutlarıyla ilgili kısa öneriler verir.'),
                    ('Uyur', 'Boş kalınca uyur.')]),
         end="Hayran çalışmasıdır; Anthropic'in resmi ürünü değildir. Lisans yalnız kodu kapsar, Clawd karakteri Anthropic'e aittir.",
         end_buttons=btn("GitHub'da incele", 'https://github.com/tahir000/clawd', 'p')),
]

for p in PAGES:
    d = os.path.join(OUT, p['slug']); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page(p))
    print('yazıldı', p['slug'])
