# Mind XAI website

Source for **[mindxai.org](https://mindxai.org)**, the website of Mind XAI LLC: AI automation, websites and apps, and S-Node, an offline on-vehicle AI unit for logistics fleets.

## What's inside
- 11 pages: home, services & pricing, Fleet AI, about, contact, blog (3 guides), privacy, terms, 404
- Interactive 3D fleet demo (three.js) with a scroll-driven story and a live control room
- SEO: per-page meta, Open Graph share image, JSON-LD (Organization, FAQ, BlogPosting), sitemap, robots
- No framework: one Python build script generates static HTML

## Structure
```
src/build.py     page content and templates
src/assets/      CSS, JS (fleet3d.js, control.js), images, hero videos
site/            generated output (what Netlify serves)
netlify.toml     build settings
```

## Build locally
```
python3 src/build.py   # writes ./site
```
Netlify runs the same command on every push to `main`.

## Contact
founder@mindxai.org · WhatsApp +92 311 8530321
