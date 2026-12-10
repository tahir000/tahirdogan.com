# tahirdogan.com

Tahir Doğan'ın kişisel web sitesi. Düz HTML, CSS ve JavaScript; GitHub Pages `main` dalının kökünden yayınlanıyor (`CNAME`: tahirdogan.com).

- 23 Kasım 2026'ya kadar site ChatGPT'nin site barındırmasındaydı; bu depo o sitenin birebir kopyasıyla başladı
- 10 Aralık 2026: yeni tasarım (grafit zemin, safir mavisi ince çizgiler, Geist yazı tipi, TD logosu)

## Sayfalar

- `index.html`: ana sayfa, tek sayfa; bölümler `#hakkimda`, `#projeler`, `#deneyim`, `#horomania`, `#iletisim`. Elle yazılır, stili ve betiği kendi içinde
- `projelerim/<ad>/index.html`: Kerteriz, Borsa Tahtası, Özünde ve Clawd sayfaları. `araclar/projeler_uret.py` üretir; metinler betiğin içinde. Ortak stil ve betik `projelerim/proje.css`, `projelerim/proje.js` (Horomania sayfaları da kullanır)
- `horomania/index.html` ve `horomania/saat/<kimlik>/index.html`: saat arşivi. `araclar/horomania_uret.py` üretir; kayıtlar `horomania/data.js` içinde (`window.WATCHES`), görseller `horomania/assets/`, kart görselleri `horomania/kart/`. Stil ve betik `horomania/horomania.css`, `horomania/horomania.js`
- `anasayfa/`, `hakkimda/`, `iletisim/`, `projelerim/index.html`: eski adresler; ana sayfanın ilgili bölümüne ya da proje sayfasına yönlendirir
- Görseller `img/`, özgeçmiş `downloads/`, sekme ve uygulama simgeleri kökte (`favicon.*`, `apple-touch-icon.png`, `android-chrome-*.png`, `site.webmanifest`, `logo.svg`), paylaşım görseli `og-image.png`

## Güncelleme

- Proje metni değişince: `araclar/projeler_uret.py` içindeki metni düzelt, `python3 araclar/projeler_uret.py`
- Yeni arşiv kaydında: `horomania/data.js` başına kaydı ekle, `python3 araclar/horomania_uret.py` (arşiv sayfasını, saat sayfalarını, eksik kart görsellerini ve `sitemap.xml`'i yeniden yazar; kart görseli için macOS'taki `sips` gerekir)
- Arşivde kayıt ve marka sayısı gösterilmez

## Eski tasarımdan kalan dosyalar

`style.css`, `polish.css`, `theme.css`, `theme.js`, `motion.js`, `intro.css`, `intro.js`, `assets/`, `horomania/app.js` ve `horomania/style.css` yeni sayfalarda kullanılmıyor.
