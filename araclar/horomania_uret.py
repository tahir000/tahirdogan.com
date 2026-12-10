#!/usr/bin/env python3
"""Horomania arşivi: horomania/data.js'teki kayıtlardan arşiv sayfasını, saat sayfalarını, kart görsellerini ve site haritasını üretir.
Kullanım (depo kökünden): python3 araclar/horomania_uret.py
Yeni kayıt: data.js'e ekle, bu betiği çalıştır. Kart görseli için macOS'taki sips kullanılır"""
import html, json, os, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'horomania')
SITE = 'https://tahirdogan.com'
_raw = open(os.path.join(OUT, 'data.js'), encoding='utf-8').read().strip()
W = json.loads(_raw[_raw.index('=') + 1:].strip().rstrip(';'))
E = lambda s: html.escape(str(s if s is not None else ''), quote=True)

for w in W:  # kayıt adlarındaki uzun çizgiler virgüle (yazım kuralı)
    w['name'] = w['name'].replace(' — ', ', ')

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
DOWN = '<svg class="dn" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
UP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
COPY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>'
DIAMOND = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1.6 14.4 8 8 14.4 1.6 8Z"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>'
LOGO = '<svg class="mk" viewBox="0 0 512 496" aria-hidden="true"><path d="M505.75 255C505.75 400.11 404.92 490 248.75 490H229.75V44.43C146.05 47.95 80.95 75.41 35.23 129.29L6.26 104.71C63.29 37.49 145.49 6 248.75 6C398.03 6 505.75 109.25 505.75 255ZM267.74 451.34C392.56 444.83 467.75 372.21 467.75 255C467.75 136.85 386.24 52.79 267.74 44.81Z"/></svg>'
IG = 'https://www.instagram.com/horo_mania/'


def num(x):
    return ('%g' % x).replace('.', ',') if x is not None else None


def head(title, desc, R, url, image=SITE + '/og-image.png', extra=''):
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{E(url)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="Tahir Doğan"><meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{E(url)}"><meta property="og:image" content="{E(image)}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#15171b">
<link rel="icon" href="{R}favicon.ico?v=td3" sizes="32x32">
<link rel="icon" href="{R}favicon.svg?v=td3" type="image/svg+xml">
<link rel="apple-touch-icon" href="{R}apple-touch-icon.png?v=td3">
<link rel="manifest" href="{R}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@200..700&family=Geist+Mono:wght@400..600&display=swap">
<script>{{try{{const t=localStorage.getItem('td-theme');if(t==='light')document.documentElement.dataset.theme='light'}}catch(e){{}}}}</script>
<link rel="stylesheet" href="{R}projelerim/proje.css">
<link rel="stylesheet" href="{R}horomania/horomania.css">
<script defer src="{R}projelerim/proje.js"></script>
<script defer src="{R}horomania/horomania.js"></script>{extra}
</head>
<body>
'''


def nav(R):
    links = (f'<a href="{R}#hakkimda">Hakkımda</a><a href="{R}#projeler">Projeler</a><a href="{R}#deneyim">Deneyim</a>'
             f'<a class="on" href="{R}#horomania" lang="en" aria-current="true">Horomania</a><a href="{R}#iletisim">İletişim</a>')
    sheet = links.replace(' class="on"', '').replace(' aria-current="true"', '')
    return f'''<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="brand" href="{R}" aria-label="Tahir Doğan, ana sayfa">{LOGO}<span>Tahir Doğan</span></a>
    <nav class="links" aria-label="Bölümler"><span class="uline" aria-hidden="true"></span>{links}</nav>
    <button class="ib" id="tema" type="button" aria-label="Açık temaya geç"></button>
    <button class="ib menu" id="menu" type="button" aria-label="Menüyü aç" aria-expanded="false" aria-controls="sheet"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"><path d="M4 9h16M4 15h16"/></svg></button>
  </div>
  <div class="sheet" id="sheet"><div><div class="wrap">{sheet}</div></div></div>
  <div class="prog" id="prog" aria-hidden="true"></div>
</header>
'''


FOOT = f'''<footer class="foot"><div class="wrap"><span>© 2026 Tahir Doğan, İstanbul.</span><button class="up" id="up" type="button">Başa dön{UP}</button></div></footer>
<div class="toast" id="toast" role="status"></div>
</body>
</html>
'''

CAT_ORDER = ['2026 yenileri', 'GPHG 2026', 'Spor', 'Klasik', 'Kronograf', 'Pilot', 'Post arşivi']
cats = [c for c in CAT_ORDER if any(w['category'] == c for w in W)] + sorted({w['category'] for w in W} - set(CAT_ORDER))
TYPE_ORDER = ['Otomatik', 'Elle kurmalı', 'Quartz', 'Spring Drive', 'Belirtilmemiş']
types = [t for t in TYPE_ORDER if any(w['type'] == t for w in W)] + sorted({w['type'] for w in W} - set(TYPE_ORDER))
brands = sorted({w['brand'] for w in W}, key=lambda b: b.casefold())


def is_post(w):
    return bool(w.get('instagramPost') or w.get('canvaSource'))


def specs(w):
    if w.get('canvaOnly'):
        return ['Instagram gönderisi', f"{1 + len(w.get('gallery') or [])} sayfa"]
    out = []
    if w['diameter']: out.append(f"{num(w['diameter'])} mm")
    if w['type'] and w['type'] != 'Belirtilmemiş': out.append(w['type'])
    if w['reserve']: out.append(f"{w['reserve']} saat rezerv")
    elif w['water']: out.append(f"{w['water']} m")
    return out or ['Teknik bilgi kaynakta yok']


def card(i, w):
    ref = 'Horomania gönderisi' if w.get('canvaOnly') else 'Ref. ' + w['ref']
    sp = ''.join(f'<span>{E(s)}</span>' for s in specs(w))
    return (f'<article class="wc rv" data-i="{i}" data-id="{E(w["id"])}" data-k="{E(w["category"])}" data-b="{E(w["brand"])}" data-t="{E(w["type"])}" '
            f'data-m="{1 if w.get("movementImage") else 0}" data-p="{1 if is_post(w) else 0}" data-d="{w["diameter"] or ""}" data-r="{w["reserve"] or ""}">'
            f'<a class="wc-a" href="saat/{E(w["id"])}/"><div class="wc-im"><img src="kart/{E(w["id"])}.jpg" alt="{E(w["brand"] + " " + w["name"])}" loading="lazy"><span class="wc-tag">{E(w["category"])}</span></div>'
            f'<div class="wc-b"><p class="wc-br" lang="en">{E(w["brand"])}</p><h3>{E(w["name"])}</h3><p class="wc-ref">{E(ref)}</p><p class="wc-sp">{sp}</p></div></a>'
            f'<button class="sv" type="button" data-save="{E(w["id"])}" aria-pressed="false" aria-label="Saati kaydet">{DIAMOND}</button></article>')


def archive():
    R = '../'
    search = [' '.join(str(w.get(k) or '') for k in ('brand', 'name', 'ref', 'caliber', 'category', 'type', 'material', 'crystal', 'description', 'postText')) for w in W]
    chips = '<button class="kc" type="button" data-k="" aria-pressed="true">Tüm saatler</button>' + ''.join(
        f'<button class="kc" type="button" data-k="{E(c)}" aria-pressed="false">{E(c)}</button>' for c in cats)
    bopts = '<option value="">Hepsi</option>' + ''.join(f'<option value="{E(b)}">{E(b)}</option>' for b in brands)
    topts = '<option value="">Hepsi</option>' + ''.join(f'<option value="{E(t)}">{E(t)}</option>' for t in types)
    cards = ''.join(card(i, w) for i, w in enumerate(W))
    ara = json.dumps(search, ensure_ascii=False).replace('</', '<\\/')
    desc = 'Tahir Doğan’ın Horomania saat arşivi: @horo_mania gönderileri, saat modelleri, referanslar, kalibreler ve kaynaklar.'
    return head('Horomania Saat Arşivi | Tahir Doğan', desc, R, SITE + '/horomania/') + '<canvas id="fx" aria-hidden="true"></canvas>\n' + nav(R) + f'''
<main>
<section class="h-hero" id="ust">
  <svg class="h-dial" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="96" stroke-width=".8"/><circle cx="100" cy="100" r="88" stroke-width=".4"/><g id="nbT"></g><line class="nbh" data-h="h" x1="100" y1="100" x2="100" y2="54"/><line class="nbh" data-h="m" x1="100" y1="100" x2="100" y2="24" style="stroke-width:3"/><line class="nbs" data-h="s" x1="100" y1="112" x2="100" y2="14"/></svg>
  <div class="wrap h-hero-in">
    <div class="crumb in" style="--d:0s"><a href="{R}#horomania">{BACK}Ana sayfa</a><span class="h-time"><i></i>Yerel saat <b class="digital">--:--:--</b></span></div>
    <h1 class="in" style="--d:.06s">Zamanın <em>arşivi.</em></h1>
    <p class="h-lead in" style="--d:.16s">2023'ten beri @horo_mania hesabında anlattığım saatlerin arşivi: yeni modeller, ödüller, mekanizmalar ve gönderilerin sayfaları. Her kayıtta referans, kalibre ve kaynaklar var.</p>
    <div class="btns in" style="--d:.26s"><a class="btn bp" href="#katalog">Kataloğa in{DOWN}</a><a class="btn" href="{IG}">Instagram{EXT}</a></div>
  </div>
</section>

<section class="cat" id="katalog">
  <div class="wrap">
    <div class="tools">
      <div class="t-row"><label class="srch">{SEARCH}<input id="q" type="search" placeholder="Marka, model ya da referans ara" aria-label="Saat ara" autocomplete="off"></label>
        <label class="sel"><span>Sıralama</span><select id="fSort"><option value="default">Katalog sırası</option><option value="brand">Marka, A'dan Z'ye</option><option value="diameter">Çap, küçükten büyüğe</option><option value="reserve">Güç rezervi, en uzun</option></select></label><button class="tg mo" id="fMore" type="button" aria-expanded="false" aria-controls="tMore">Süzgeçler <b id="moN" hidden></b></button></div>
      <div class="kcs" role="group" aria-label="Kategori">{chips}</div>
      <div class="t-row t-more" id="tMore"><label class="sel"><span>Marka</span><select id="fBrand">{bopts}</select></label><label class="sel"><span>Mekanizma</span><select id="fType">{topts}</select></label>
        <button class="tg" id="fMov" type="button" aria-pressed="false">Mekanizma görseli olanlar</button><button class="tg" id="fPost" type="button" aria-pressed="false">Horomania gönderileri</button><button class="tg" id="fSaved" type="button" aria-pressed="false">Kaydedilenler <b id="svN" hidden></b></button>
        <button class="txtb" id="fReset" type="button">Temizle</button></div>
    </div>
    <div class="grid" id="grid">{cards}</div>
    <div class="empty" id="empty" hidden><h3 id="emptyT">Bu aramada saat bulunamadı.</h3><p id="emptyP">Başka bir model adı deneyin ya da süzgeçleri temizleyin.</p><button class="btn" id="emptyR" type="button">Süzgeçleri temizle</button></div>
  </div>
  <script type="application/json" id="ara">{ara}</script>
</section>

<section class="p-sec" id="hakkinda">
  <div class="wrap ab-in">
    <div class="rv"><p class="lb">Katalog hakkında</p><h2>Doğru <em>ayrıntıyla.</em></h2></div>
    <div class="ab-t rv">
      <p>Horomania Atlas, saatler hakkında içerik hazırlarken model, referans ve mekanizma bilgilerine ulaşmak için kurduğum bir araştırma arşivi.</p>
      <p>Horomania gönderileri süzgeci, Instagram bağlantısı olan modelleri ve Canva gönderilerinden aktarılan kayıtları gösterir. Canva sayfaları galeride yer alır; gönderide belirtilmeyen teknik özellikler eklenmez. Arşiv piyasadaki bütün saatleri kapsamaz; stok ve güncel satış durumu takip edilmez. Farklı kadran, kasa ve bilezik referansları aynı teknik özellikleri taşımayabilir.</p>
      <p>Ürün ve mekanizma görselleri kaynak sitelerden alındı; her saat sayfasında kaynak bağlantıları var. Görsellerin hakları sahiplerine aittir. Canlı kadranlar cihazınızın yerel saatini gösteren şematik göstergelerdir, ürün fotoğrafları sabittir. Kaydedilenler yalnız bu tarayıcıda tutulur.</p>
    </div>
  </div>
</section>
</main>

''' + FOOT


def rows_of(w):
    canva = w.get('canvaOnly')
    R = [('Referans', w['ref']), ('Kategori', w['category']), ('Mekanizma türü', w['type']), ('Kalibre', w['caliber']),
         ('Kasa çapı', f"{num(w['diameter'])} mm" if w['diameter'] else ''), ('Güç rezervi', f"{w['reserve']} saat" if w['reserve'] else ''),
         ('Su geçirmezlik', f"{w['water']} m" if w['water'] else ''), ('Kasa malzemesi', w['material']), ('Cam', w['crystal'])]
    if w.get('frequency'): R.append(('Frekans', w['frequency']))
    empty = lambda v: (not v) or v in ('Belirtilmemiş', 'Kaynakta belirtilmemiş', 'Postta belirtilmemiş')
    if canva:
        R = [(k, v) for k, v in R if not empty(v)]
    return R, empty


def page(i, w):
    R = '../../../'
    n = len(W); nx = W[(i + 1) % n]; pv = W[(i - 1) % n]
    canva = bool(w.get('canvaOnly'))
    items = [{'path': w['image'], 'caption': 'Horomania gönderisi, 1. sayfa' if canva else 'Saat fotoğrafı', 'source': w.get('imageSource') or w['source']}]
    for g in (w.get('gallery') or []):
        items.append({'path': g['path'], 'caption': g.get('caption') or 'Görsel', 'source': g.get('source') or ''})
    if w.get('movementImage'):
        items.append({'path': w['movementImage'], 'caption': 'Mekanizma ya da arka kapak', 'source': w.get('movementSource') or w['source']})
    for j, it in enumerate(items):
        it['caption'] = it['caption'].replace(' · ', ', ').replace(' — ', ', ')
        it['alt'] = f"{w['brand']} {w['name']}, {it['caption']}"
    full = f"{w['brand']} {w['name']}"
    thumbs = ''
    if len(items) > 1:
        thumbs = '<div class="gt" role="group" aria-label="Görseller">' + ''.join(
            f'<button type="button" aria-label="{E(it["caption"])}" aria-current="{"true" if j == 0 else "false"}"><img src="{E(it["path"])}" alt="" loading="lazy"></button>' for j, it in enumerate(items)) + '</div>'
    rows, empty = rows_of(w)
    table = ''.join(f'<tr><th scope="row">{E(k)}</th>' + (f'<td class="no">Kaynakta belirtilmemiş</td>' if empty(v) else f'<td>{E(v)}</td>') + '</tr>' for k, v in rows)
    q = [('Kasa çapı', num(w['diameter']), 'mm'), ('Güç rezervi', w['reserve'], 'saat'), ('Kalibre', None if empty(w['caliber']) else w['caliber'], None), ('Su geçirmezlik', w['water'], 'm')]
    qs = ''
    if any(v for _, v, _ in q):
        qs = '<dl class="qs">' + ''.join(
            '<div><dt>' + k + '</dt><dd' + (' class="tx"' if (u is None and v) else ('' if v else ' class="tx na"')) + '>' + ((E(v) + ('<small>' + u + '</small>' if u else '')) if v else 'Belirtilmemiş') + '</dd></div>' for k, v, u in q) + '</dl>'
    copy = f"{full}\nReferans: {w['ref']}\n" + '\n'.join(f"{k}: {('Kaynakta belirtilmemiş' if empty(v) else v)}" for k, v in rows if k != 'Referans') + f"\n\nKaynak: {w['source']}"
    ref = 'Horomania gönderisi, Canva arşivi' if canva else f'Referans <b>{E(w["ref"])}</b>'
    ig = f'<a class="d-ig" href="{E(w["instagramPost"])}">@horo_mania, ilgili Instagram gönderisi ↗</a>' if w.get('instagramPost') else ''
    post = f'<h2 class="d-h">Gönderideki notlar</h2><p class="post" lang="en">{E(w["postText"].strip())}</p>' if w.get('postText') else ''
    v2 = '/v2/' in w['image']
    if canva:
        note = 'Canva gönderisinin erişilebilen önizleme görselleri aktarıldı. Gönderide belirtilmeyen teknik özellikler boş bırakıldı.'
    elif v2:
        note = ''
    else:
        note = 'Teknik bilgiler bu referansa aittir. Kontrol tarihi: 7 Eylül 2026.'
    src_p = ''.join(f'<p>{E(t)}</p>' for t in (w.get('sourceNote'), note) if t)
    src_links = (f'<a href="{E(w["source"])}">{"Instagram: @horo_mania" if canva else "Üretici ya da teknik bilgi kaynağı"} ↗</a>'
                 f'<a href="{E(w.get("imageSource") or w["source"])}">Ürün görselinin kaynağı ↗</a>')
    if w.get('movementImage'):
        mv = (f'<div class="mv"><img src="{E(w["movementImage"])}" alt="{E(full)} mekanizması ya da şeffaf arka kapağı" loading="lazy">'
              f'<p><b>{E(w["caliber"])}</b>' + (f' · {E(w["type"])}' if w["type"] != "Belirtilmemiş" else '')
              + (f' · {w["reserve"]} saat güç rezervi' if w['reserve'] else '') + f'<br>{E(w.get("movementCaption") or "Bu referansla eşleşen mekanizma ya da arka kapak görünümü.")}</p>'
              f'<div class="src ln"><a href="{E(w.get("movementSource") or w["source"])}">Mekanizma görselinin kaynağı ↗</a><a href="{E(w["movementImage"])}" download>Mekanizma görselini indir ↓</a></div></div>')
    else:
        mv = f'<div class="mv-e"><b>{E(w["caliber"] if not empty(w["caliber"]) else "Kalibre belirtilmemiş")}</b><p class="demo-n">Bu kayıt için doğrulanmış bir mekanizma fotoğrafı henüz yok.</p></div>'
    RIGHTS = '<p class="rights">Görsellerin hakları kaynak sahiplerine aittir. İndirmek, yeniden yayınlama izni anlamına gelmez.</p>'
    anatomy = f'<h2 class="d-h">Referansın anatomisi</h2><table class="tech"><tbody>{table}</tbody></table><div class="src">{src_p}<div class="ln">{src_links}</div></div>'
    if canva and not w.get('movementImage'):
        right = f'<div class="rv">{post}</div>' if post else ''
        bottom = f'<div class="rv">{anatomy}{RIGHTS}</div>{right}'
    else:
        bottom = f'<div class="rv">{post}{anatomy}</div><div class="rv"><h2 class="d-h">Mekanizmaya yakından</h2>{mv}{RIGHTS}</div>'
    eyebrow = '<span>' + f'<span lang="en">{E(w["brand"])}</span>' + ('' if w['brand'] == w['category'] else f' · {E(w["category"])}') + '</span>'
    galeri = json.dumps([{k: it[k] for k in ('path', 'caption', 'source', 'alt')} for it in items], ensure_ascii=False).replace('</', '<\\/')
    desc = w['description'] if len(w['description']) <= 155 else w['description'][:152].rsplit(' ', 1)[0] + '...'
    clock = ('<svg viewBox="0 0 100 100" aria-hidden="true"><circle class="f" cx="50" cy="50" r="46"/><g class="tks"></g>'
             '<line class="hh" data-h="h" data-c="50" x1="50" y1="53" x2="50" y2="29" stroke-width="3.4"/><line class="mm" data-h="m" data-c="50" x1="50" y1="54" x2="50" y2="17" stroke-width="2.2"/>'
             '<line class="ss" data-h="s" data-c="50" x1="50" y1="59" x2="50" y2="12" stroke-width="1.1"/><circle class="cc" cx="50" cy="50" r="2.8"/></svg>')
    return head(f'{full} | Horomania', desc, R, f"{SITE}/horomania/saat/{w['id']}/", SITE + w['image']) + nav(R) + f'''
<main>
<section class="d-top" id="ust">
  <div class="wrap">
    <div class="crumb in" style="--d:0s"><a href="../../">{BACK}Saat arşivi</a><span class="h-time"><i></i>Yerel saat <b class="digital">--:--:--</b></span></div>
    <div class="d-grid">
      <div class="in" style="--d:.06s">
        <figure class="gm" tabindex="-1"><button class="gm-b" id="gOpen" type="button" aria-label="Görseli büyüt"><img id="gImg" src="{E(items[0]["path"])}" alt="{E(items[0]["alt"])}"></button>
          <figcaption><span><b id="gNo">01 / {len(items):02d}</b> · <span id="gCap">{E(items[0]["caption"])}</span></span><span>Büyütmek için dokunun</span></figcaption></figure>
        {thumbs}
        <div class="g-links"><a id="gDl" href="{E(items[0]["path"])}" download>Seçili görseli indir ↓</a><a id="gSrc" href="{E(items[0]["source"])}" data-def="{E(w["source"])}">Görselin kaynağı ↗</a></div>
      </div>
      <div class="d-tt in" style="--d:.14s">
        <p class="lb">{eyebrow}</p>
        <h1>{E(w["name"])}</h1>
        <p class="d-ref">{ref}</p>
        <p class="d-lead">{E(w["description"])}</p>
        {ig}
        {qs}
        <div class="btns"><button class="btn bp" id="kopya" type="button" data-copy="{E(copy)}">Teknik bilgileri kopyala{COPY}</button><button class="btn sv2" type="button" data-save="{E(w["id"])}" aria-pressed="false" aria-label="Saati kaydet"><span class="svl">Saati kaydet</span>{DIAMOND}</button></div>
        <div class="clk">{clock}<div><time class="digital">--:--:--</time><small>Yerel saat. Şematik kadran canlı; fotoğraftaki ibreler sabit.</small></div></div>
      </div>
    </div>
  </div>
  <script type="application/json" id="galeri">{galeri}</script>
</section>

<section class="p-sec">
  <div class="wrap d-two">{bottom}</div>
</section>

<section class="p-next">
  <div class="wrap">
    <a class="nx" href="../{E(nx["id"])}/"><span><span class="lb">Sonraki kayıt</span><span class="nx-n"><img class="wimg" src="../../kart/{E(nx["id"])}.jpg" alt=""><span>{E(nx["name"])}</span></span></span><span class="nx-a" aria-hidden="true">{ARROW}</span></a>
    <div class="nx-row"><a href="../{E(pv["id"])}/">{BACK}Önceki: {E(pv["name"])}</a><a href="../../#katalog">Saat arşivi{ARROW}</a></div>
  </div>
</section>
</main>

<div class="lbx" id="lbx" hidden role="dialog" aria-modal="true" aria-label="Büyük görsel"><img id="lbxI" alt=""><p id="lbxC"></p>
  <button class="lbx-x" id="lbxX" type="button" aria-label="Kapat"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  <button class="arr lbx-p" id="lbxP" type="button" aria-label="Önceki görsel"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg></button>
  <button class="arr lbx-n" id="lbxN" type="button" aria-label="Sonraki görsel"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg></button>
</div>
''' + FOOT


os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(archive())
for i, w in enumerate(W):
    d = os.path.join(OUT, 'saat', w['id']); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page(i, w))
# kart görselleri: eksik olanlar sips ile üretilir (720 piksel JPG)
os.makedirs(os.path.join(OUT, 'kart'), exist_ok=True)
for w in W:
    k = os.path.join(OUT, 'kart', w['id'] + '.jpg')
    if not os.path.exists(k):
        src = os.path.join(ROOT, w['image'].lstrip('/'))
        try:
            subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '78', '-Z', '720', src, '--out', k], check=True, capture_output=True)
        except Exception as e:
            print('kart görseli üretilemedi:', w['id'], e)
# site haritası
urls = ['/', '/projelerim/kerteriz/', '/projelerim/borsa-tahtasi/', '/projelerim/ozunde/', '/projelerim/clawd/', '/horomania/'] + [f"/horomania/saat/{w['id']}/" for w in W]
with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write("<?xml version='1.0' encoding='UTF-8'?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n" + ''.join(f'  <url>\n    <loc>{SITE}{u}</loc>\n  </url>\n' for u in urls) + '</urlset>\n')
print('arşiv ve', len(W), 'saat sayfası yazıldı; site haritasında', len(urls), 'adres')
