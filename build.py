#!/usr/bin/env python3
"""Builds the YojoFit static site. Edit SETTINGS, then run: python3 build.py"""
import json, os, datetime
from urllib.parse import quote

# ───────── SETTINGS ─────────
DOMAIN    = "https://www.yojofit.in"
PHONE     = "+91 91750 32336"
PHONE_RAW = "+919175032336"
WA        = "919175032336"
EMAIL     = "hello@yojofit.in"
INSTAGRAM = "https://www.instagram.com/yojofit_by_shilpi/"
CITY      = "Pune"
TODAY     = datetime.date.today().isoformat()
# ────────────────────────────
OUT = os.path.dirname(os.path.abspath(__file__))
def wa(text): return f"https://wa.me/{WA}?text=" + quote(text)
BOOK = wa("Hello Shilpi ma'am, I would like to book a 1-on-1 consultation with YojoFit.")
ROOT = wa("Hello Shilpi ma'am, I would like to book a root-cause consultation with YojoFit.")

ICON = {
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.9-4.45 9.9-9.91A9.84 9.84 0 0 0 12.04 2Zm0 18.15h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.23 8.25-8.23a8.2 8.2 0 0 1 8.23 8.24c0 4.54-3.7 8.23-8.23 8.23Zm4.51-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.24-.64.8-.78.97-.15.16-.29.18-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.01-.38.11-.5.11-.11.25-.29.37-.43.13-.15.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.13-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.42h-.48a.92.92 0 0 0-.66.31c-.23.25-.87.85-.87 2.07s.89 2.4 1.01 2.56c.12.17 1.75 2.67 4.24 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.06-.1-.22-.16-.47-.28Z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
 "play": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>',
 "leaf": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M8 56C8 26 26 8 56 8c0 30-18 48-48 48Z" fill="#A9C0A4"/><path d="M10 54 46 18" stroke="#7E9F7B" stroke-width="2.5" fill="none"/></svg>',
}

# ───────── Programmes ─────────
PROGRAMS = [
 {"slug": "menopause-weight-loss-dietitian-pune", "img": "program-menopause.jpg", "kick": "Hormonal Weight Balance",
  "name": "Pre & Post-Menopausal Weight Management",
  "card": "Specialized metabolic nutrition for stubborn mid-life weight shifts, estrogen balance, and sustained daily energy.",
  "title": "Menopause Weight Loss Dietitian in Pune | Pre & Post-Menopausal Nutrition | YojoFit",
  "desc": "Menopause and perimenopause weight management in Pune and online with functional dietitian Shilpi Dutta. Whole-food Indian nutrition for belly fat, energy, sleep and hormonal balance.",
  "intro": "Many women notice that the approach that once worked no longer does in their 40s and 50s. Metabolism slows, weight settles around the middle, energy dips and sleep and mood can shift. This programme looks at what is changing in your body — hormones, blood reports, routine and stress — and builds a nutrition plan around it.",
  "who": ["Women in perimenopause, menopause or post-menopause", "Stubborn belly or visceral fat that diet and exercise no longer shift", "Low energy, poor sleep, mood swings or sugar cravings", "Women who want a sustainable plan without starvation"],
  "inc": ["Detailed history and review of recent blood reports", "Personalised whole-food Indian meal plan", "Protein, fibre and micronutrient focus for mid-life metabolism", "Targeted supplement guidance only where reports show a need", "EFT and mind-body support for stress and emotional eating", "Regular follow-ups and plan adjustments"],
  "case": 2},
 {"slug": "pcos-pcod-thyroid-diet-pune", "img": "program-pcos-thyroid.jpg", "kick": "Endocrine & Metabolic Care",
  "name": "PCOS, PCOD & Thyroid Management",
  "card": "Root-cause hormone balancing, insulin management, and personalized whole-food protocols mapped to diagnostic blood chemistry.",
  "title": "PCOS, PCOD & Thyroid Dietitian in Pune | Hormone Balance Diet | YojoFit",
  "desc": "PCOS, PCOD, hypothyroidism and insulin-resistance nutrition in Pune and online. Functional dietitian Shilpi Dutta builds whole-food plans mapped to your blood reports.",
  "intro": "PCOS, PCOD and thyroid concerns are closely linked to insulin, inflammation, stress and nutrient status. Rather than a generic low-calorie chart, this programme reads your diagnostic reports and daily routine to support hormone balance, weight, cycles and energy through food.",
  "who": ["Women diagnosed with PCOS or PCOD", "Hypothyroidism or Hashimoto’s alongside weight gain or fatigue", "Insulin resistance, irregular cycles, acne or hair fall", "Anyone told to ‘just lose weight’ without a clear plan"],
  "inc": ["Review of thyroid profile, insulin, vitamin and hormone reports", "Blood-sugar-friendly Indian whole-food meal plan", "Micronutrient protocol based on your reports", "Lifestyle, sleep and stress guidance", "EFT support for cravings and emotional patterns around food", "Follow-ups as your reports and symptoms change"],
  "case": 0},
 {"slug": "gut-health-acid-reflux-dietitian-pune", "img": "program-gut-health.jpg", "kick": "Digestive Restoration",
  "name": "Functional Gut Health & Acid Reflux",
  "card": "A clinical root-cause approach to acid reflux, chronic bloating, IBS, gut microbiome restoration, and hair vitality with targeted micronutrients.",
  "title": "Gut Health, Acidity & IBS Dietitian in Pune | Acid Reflux Diet | YojoFit",
  "desc": "Functional nutrition for acid reflux, acidity, bloating, IBS and gut microbiome health in Pune and online. Root-cause, food-first plans by dietitian Shilpi Dutta.",
  "intro": "Chronic acidity, bloating, irregular digestion and IBS-type symptoms often have several contributing factors — meal timing, food choices, stress, sleep and gut microbiome balance. This programme takes a root-cause, food-first approach to calm digestion and rebuild gut comfort.",
  "who": ["Frequent acidity, heartburn or acid reflux", "Bloating, gas or heaviness after meals", "IBS-type symptoms or irregular bowel habits", "Hair fall or low energy linked to poor absorption"],
  "inc": ["Detailed digestive history and trigger mapping", "Gentle, practical Indian meal plan", "Fermented foods and fibre for microbiome support", "Targeted micronutrients where reports show a gap", "Stress and mind-body support with EFT", "Step-by-step reintroduction and follow-ups"],
  "case": 3},
 {"slug": "figure-posture-correction-pune", "img": "program-figure-posture.jpg", "kick": "Clinical Alignment & Toning",
  "name": "Natural Figure & Posture Correction",
  "card": "Targeted body toning, core muscle activation, spine alignment, and renewed postural confidence without starvation or extreme workouts.",
  "title": "Figure Correction & Posture Correction in Pune | Inch Loss Without Starvation | YojoFit",
  "desc": "Natural figure correction, inch loss, core activation and posture alignment in Pune with Shilpi Dutta — clinical nutrition plus targeted toning, without starvation or extreme workouts.",
  "intro": "Figure correction is about how your body is shaped and carried, not just a number on the scale. This programme combines clinical nutrition with targeted toning, core activation and posture work, so inch loss and body confidence can come without starvation diets or punishing workouts.",
  "who": ["Inch loss and toning goals around the waist, hips or arms", "Post-pregnancy body changes", "Rounded shoulders, slouching or weak core", "People who want results without crash diets or heavy gym routines"],
  "inc": ["Body measurements and posture assessment", "Whole-food clinical nutrition plan", "Targeted toning and core-activation routines", "Spine alignment and posture habits for daily life", "Coordination with physiotherapists where needed", "Progress tracking by inches, not just kilos"],
  "case": 1},
]

CASES = [
 {"img": "case-athlete-12kg.jpg", "t": "Client Case Study: Athlete Inflammation — Lost 12 KG", "d": "Overcame chronic athlete inflammation, rebuilt metabolic stamina, and achieved a 12 kg transformation through targeted whole-food clinical nutrition and root-cause recovery."},
 {"img": "case-figure-25kg.jpg", "t": "Client Case Study: Figure Correction & Lost 25 kg", "d": "Achieved a 25 kg transformation with natural figure correction, posture realignment, and sustainable whole-food clinical nutrition."},
 {"img": "case-post-pregnancy.jpg", "t": "Client Case Study: Post-Pregnancy Weight Loss", "d": "Rebuilt strength, balanced meals, and body confidence through gentle whole-food nutrition tailored to a new routine."},
 {"img": "case-gut-healing.jpg", "t": "Client Case Study: Chronic Gut Healing", "d": "Reduced bloating and digestive discomfort through a practical food-first plan that supported lasting gut comfort."},
]
TICKS = ["Targeted Clinical Nutrition", "Evidence-Based Protocol", "Natural Indian Diet"]
VIDEOS = [
 {"src": "client-story-3-month-transformation.mp4", "poster": "poster-transformation.jpg", "t": "Client Story: 3-Month Transformation & Inch Loss Journey", "dur": "PT1M6S"},
 {"src": "client-story-gut-healing.mp4", "poster": "poster-gut-healing.jpg", "t": "Client Story: Gut Healing & Natural Body Transformation", "dur": "PT44S"},
]
TESTIMONIALS = [
 ("PCOD Recovery • 12 Weeks", "I stopped fearing food. My cycle, energy, and confidence finally felt like mine again.", "Priya, Pune"),
 ("Thyroid Balance • 16 Weeks", "The plan was gentle, Indian, and possible even with a demanding work schedule.", "Ayesha, Mumbai"),
 ("Gut Health • 8 Weeks", "My bloating eased, my acidity settled, and I understood what my body was asking for.", "Rhea, London"),
]
STEPS = [
 ("Investigate", "Medical investigation and blood-type assessment, with naturopathy and Ayurveda food-color mapping."),
 ("Targeted Medical Nutrition & Supplement Protocol", "Targeted Micronutrient & Clinical Nutraceutical Protocol — Prescribing bioavailable vitamins and minerals mapped precisely to your blood chemistry reports alongside whole-food Indian nutrition."),
 ("Release", "Mind-body healing and EFT support for stress, binge eating, and emotional patterns around food."),
]
FAQ = [
 ("Will I need to take supplements?", "Not always. Supplements are suggested only when your blood reports and assessment show a specific need, and always alongside whole-food Indian nutrition — never as a replacement for food. Your current medicines and your doctor’s advice are taken into account."),
 ("How do online consultations work for global clients?", "Consultations happen over video call and WhatsApp. You share your history and recent blood reports beforehand, your plan is built around foods available where you live, and follow-ups are scheduled to suit your time zone."),
 ("Is this diet hard to follow with busy corporate schedules?", "No. Plans are built around everyday Indian home food and your real routine — office meals, travel and late meetings included — so they stay practical. There are no starvation diets."),
 ("Do you see clients in Pune in person?", "Yes — Shilpi Dutta consults with clients in Pune and online with clients across India and worldwide. Message on WhatsApp to arrange a time."),
]

NAV = [("index.html", "Home"), ("about.html", "About Shilpi"), ("index.html#programs", "Programs"), ("results.html", "Results"), ("contact.html", "Contact")]

# ───────── Schema ─────────
ORG = DOMAIN + "/#business"; PER = DOMAIN + "/#shilpi-dutta"
def org():
    return {"@type": ["MedicalBusiness", "LocalBusiness"], "@id": ORG, "name": "YojoFit by Shilpi Dutta", "alternateName": ["YojoFit", "Yojofit"],
            "description": "Functional dietitian, EFT practitioner and figure correction specialist in Pune offering root-cause clinical nutrition for weight loss, PCOS/PCOD, thyroid, menopause, gut health and posture — in person and online.",
            "url": DOMAIN + "/", "logo": DOMAIN + "/assets/img/logo.png", "image": DOMAIN + "/assets/img/og-image.jpg",
            "telephone": PHONE_RAW, "email": EMAIL, "priceRange": "₹₹", "medicalSpecialty": "DietNutrition",
            "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": "Maharashtra", "addressCountry": "IN"},
            "areaServed": [{"@type": "City", "name": "Pune"}, {"@type": "City", "name": "Pimpri-Chinchwad"}, {"@type": "Country", "name": "India"}, {"@type": "Place", "name": "Worldwide (online)"}],
            "founder": {"@id": PER}, "sameAs": [INSTAGRAM],
            "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_RAW, "email": EMAIL, "contactType": "customer service", "availableLanguage": ["English", "Hindi"]},
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Clinical Nutrition Programs", "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": p["name"], "url": DOMAIN + "/" + p["slug"] + ".html"}} for p in PROGRAMS]}}
def person():
    return {"@type": "Person", "@id": PER, "name": "Shilpi Dutta", "jobTitle": "Functional Dietitian, EFT Practitioner & Figure Correction Specialist",
            "image": DOMAIN + "/assets/img/shilpi-dutta.webp", "url": DOMAIN + "/about.html", "worksFor": {"@id": ORG}, "sameAs": [INSTAGRAM],
            "knowsAbout": ["Clinical nutrition", "Functional nutrition", "PCOS diet", "Thyroid diet", "Menopause nutrition", "Gut health", "Weight loss", "EFT (Emotional Freedom Techniques)", "Posture correction"],
            "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": n} for n in ["Clinical Dietitian", "Certified EFT Therapist"]],
            "alumniOf": {"@type": "Hospital", "name": "Inlaks & Budhrani Hospital, Pune"}}
def site(): return {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "YojoFit", "inLanguage": "en-IN", "publisher": {"@id": ORG}}
def page(f, t, d, kind="WebPage"):
    return {"@type": kind, "@id": DOMAIN + "/" + f + "#webpage", "url": DOMAIN + "/" + ("" if f == "index.html" else f), "name": t, "description": d,
            "isPartOf": {"@id": DOMAIN + "/#website"}, "about": {"@id": ORG}, "inLanguage": "en-IN"}
def faqs(q): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in q]}
def bc(items): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + "/" + u} for i, (u, n) in enumerate(items)]}
def videos():
    return [{"@type": "VideoObject", "name": v["t"], "description": v["t"] + " — a YojoFit client shares her experience with Shilpi Dutta's clinical nutrition programme.",
             "thumbnailUrl": DOMAIN + "/assets/img/" + v["poster"], "contentUrl": DOMAIN + "/assets/video/" + v["src"], "uploadDate": "2026-08-13", "duration": v["dur"]} for v in VIDEOS]

# ───────── Chrome ─────────
def head(f, t, d, schema, kw="", og="website"):
    canon = DOMAIN + "/" + ("" if f == "index.html" else f)
    g = json.dumps({"@context": "https://schema.org", "@graph": schema}, ensure_ascii=False, indent=1)
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="claude:search" content="A multi-page website for YojoFit, a functional nutrition and dietitian practice. Visitors explore clinical programs for weight, hormones and gut health, watch client video stories, see transformations and book a consultation on WhatsApp. Soft sage green, cream and terracotta with elegant serif headings.">
<meta name="description" content="{d}">
{f'<meta name="keywords" content="{kw}">' if kw else ''}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="author" content="Shilpi Dutta">
<link rel="canonical" href="{canon}">
<meta name="geo.region" content="IN-MH"><meta name="geo.placename" content="Pune">
<meta property="og:type" content="{og}"><meta property="og:site_name" content="YojoFit"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/assets/img/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{DOMAIN}/assets/img/og-image.jpg">
<meta name="theme-color" content="#1F3A2D">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png"><link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Public+Sans:wght@400;600;700&display=swap">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">
{g}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div><div class="page-fade" aria-hidden="true"></div>
'''
def header(active):
    items = "".join(f'<li><a href="{u}"{" aria-current=\"page\"" if u == active else ""}>{n}</a></li>' for u, n in NAV)
    return f'''<header class="hdr"><div class="wrap">
 <a class="brand" href="index.html" aria-label="YojoFit by Shilpi Dutta — home"><img src="assets/img/logo.png" alt="YojoFit logo — by Shilpi Dutta, Dietitian &amp; Nutritionist" width="700" height="700"></a>
 <nav aria-label="Main"><ul class="nav" id="nav">{items}<li class="m-cta"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book Consultation</a></li></ul></nav>
 <a class="btn cta-top" href="{BOOK}" target="_blank" rel="noopener">Book Consultation</a>
 <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
</div></header>
<main id="main">
'''
def cta(title="Begin with a root-cause consultation.", text="Share your concern and recent reports on WhatsApp. Shilpi will help you understand the right next step — in Pune or online, wherever you are."):
    return f'''<section style="padding-top:1rem"><div class="wrap"><div class="cta" data-reveal="zoom">
 <div><span class="eyebrow">Book 1-on-1</span><h2>{title}</h2><p style="max-width:34em">{text}</p>
 <div class="btns"><a class="btn" href="{ROOT}" target="_blank" rel="noopener">{ICON["wa"]}Book a Root-Cause Consultation</a><a class="btn light" href="tel:{PHONE_RAW}">Call {PHONE}</a></div></div>
 <span class="em">{ICON["leaf"]}</span>
</div></div></section>
'''
def footer():
    progs = "".join(f'<li><a href="{p["slug"]}.html">{p["name"].replace("&", "&amp;")}</a></li>' for p in PROGRAMS)
    return f'''</main>
<footer class="ftr"><div class="wrap">
 <div class="top">
  <div><img class="flogo" src="assets/img/logo.png" alt="YojoFit" width="700" height="700" loading="lazy"><span class="bn">Yojofit</span>
   <p style="max-width:22em">Root-cause clinical nutrition, mind-body healing, and targeted supplementation.</p>
   <div class="social"><a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="YojoFit on Instagram">{ICON["ig"]}</a><a href="{BOOK}" target="_blank" rel="noopener" aria-label="WhatsApp YojoFit">{ICON["wa"]}</a><a href="mailto:{EMAIL}" aria-label="Email YojoFit">{ICON["mail"]}</a></div></div>
  <div><h4>Programs</h4><ul>{progs}</ul></div>
  <div><h4>Explore</h4><ul><li><a href="about.html">About Shilpi Dutta</a></li><li><a href="results.html">Client Results</a></li><li><a href="contact.html">Contact</a></li></ul></div>
  <div><h4>Connect</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE_RAW}">{PHONE}</a></li><li>Pune · Online worldwide</li><li><a href="{INSTAGRAM}" target="_blank" rel="noopener">@yojofit_by_shilpi</a></li></ul>
   <div class="btns" style="margin-top:1rem"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">Book Consultation</a></div></div>
 </div>
 <div class="bottom"><span>© <span id="yr">{datetime.date.today().year}</span> Yojofit · Shilpi Dutta, Pune</span><span>Nutrition guidance complements, and does not replace, care from your doctor.</span></div>
</div></footer>
<a class="wa-float" href="{BOOK}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ICON["wa"]}</a>
<button class="to-top" aria-label="Back to top">↑</button>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''
def write(n, h):
    with open(os.path.join(OUT, n), "w", encoding="utf-8") as f: f.write(h)
def crumbs(items):
    return '<nav aria-label="Breadcrumb"><ol class="crumbs">' + "".join(f'<li><a href="{u}">{n}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{n}</li>' for i, (u, n) in enumerate(items)) + '</ol></nav>'
def faq_html(q): return '<div class="faq" data-stagger>' + "".join(f'<details><summary>{a}</summary><div class="ans"><p>{b}</p></div></details>' for a, b in q) + '</div>'
def ticks(): return '<ul class="ticks">' + "".join(f"<li>{t}</li>" for t in TICKS) + '</ul>'

# ───────── Blocks shared by home & results ─────────
def prog_cards():
    return '<div class="grid2" data-stagger>' + "".join(f'''<a class="prog" href="{p["slug"]}.html"><div class="pic"><img src="assets/img/{p["img"]}" alt="{p["name"]} — YojoFit clinical nutrition, Pune" width="390" height="210" loading="lazy"></div><div class="bd"><span class="k">{p["kick"]}</span><h3>{p["name"].replace("&", "&amp;")}</h3><p>{p["card"]}</p><span class="link">Explore program</span></div></a>''' for p in PROGRAMS) + '</div>'
def method():
    return f'''<section><div class="wrap"><div class="method center">
 <span class="eyebrow" data-reveal>The Yojofit Method</span><h2 data-reveal>Three steps to a plan your body can trust.</h2>
 <div class="grid3" style="margin-top:1.6rem;text-align:left;align-items:start" data-stagger>{"".join(f'<div class="step"><span class="n">{i+1:02d}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(STEPS))}</div>
</div></div></section>'''
def testimonials():
    return f'''<section style="padding-top:1rem"><div class="wrap">
 <h2 class="center" data-reveal style="max-width:20em;margin-inline:auto">Trusted by 2,000+ Clients Across Pune &amp; Worldwide (100% Referral-Based)</h2>
 <div class="grid3" style="margin-top:1.8rem" data-stagger>{"".join(f'<figure class="quote" style="margin:0"><span class="tg">{a}</span><blockquote>“{b}”</blockquote><figcaption><cite>— {c}</cite></figcaption></figure>' for a, b, c in TESTIMONIALS)}</div>
</div></section>'''
def video_block():
    cards = "".join(f'''<article class="vcard"><div class="vbox"><video src="assets/video/{v["src"]}" poster="assets/img/{v["poster"]}" controls playsinline preload="none" aria-label="{v["t"]}"></video><button class="vplay" aria-label="Play: {v["t"]}">{ICON["play"]}</button></div><h3>{v["t"]}</h3>{ticks().replace("Natural Indian Diet", "No Starvation Diets") if True else ""}</article>''' for v in VIDEOS)
    return f'''<section id="videos"><div class="wrap">
 <div class="center"><span class="eyebrow" data-reveal>Video Case Studies</span><h2 data-reveal>Patient reviews, shared with privacy and care.</h2></div>
 <div class="vids" style="margin-top:1.8rem" data-stagger>{cards}</div>
</div></section>'''
def cases_block():
    cards = "".join(f'''<article class="case"><div class="pic"><img src="assets/img/{c["img"]}" alt="Before and after — {c["t"].replace("Client Case Study: ", "")} with YojoFit" width="380" height="290" loading="lazy"></div><div class="bd"><h3>{c["t"]}</h3>{ticks()}<p>{c["d"]}</p></div></article>''' for c in CASES)
    return f'''<section id="transformations"><div class="wrap">
 <div class="center"><span class="eyebrow" data-reveal>Confidential Client Transformations</span><h2 data-reveal>Clinical outcomes, with every identity protected.</h2>
 <p class="muted" data-reveal>Every client story is shared anonymously, with outcomes focused on health, confidence, and sustainable change.</p></div>
 <div class="grid4" style="margin-top:1.8rem" data-stagger>{cards}</div>
 <p class="center muted" style="font-size:.82rem;margin-top:1.4rem">Shared with client consent. Individual results vary with health history, consistency and medical factors.</p>
</div></section>'''
def founder_block():
    return f'''<section><div class="wrap founder" data-reveal>
 <div class="ring"><div><b data-count="2000">2,000+</b>LIVES</div></div>
 <div><span class="eyebrow">Shilpi Dutta</span><h2>Functional Dietitian, EFT Practitioner &amp; Figure Correction Specialist</h2>
 <p>Working collaboratively alongside leading Physiotherapists, Clinical Psychologists, and Medical Doctors to deliver 360° mind-body care.</p>
 <p style="font-weight:700;font-size:.9rem">Pune</p>
 <div class="btns"><a class="btn" href="{ROOT}" target="_blank" rel="noopener">Book a Root-Cause Consultation</a><a class="link" href="about.html">About Shilpi</a></div></div>
</div></section>'''

# ───────── Pages ─────────
def home():
    t = "Shilpi Dutta — Functional Dietitian in Pune | PCOS, Thyroid, Menopause & Weight Loss | YojoFit"
    d = "Root-cause clinical nutrition in Pune & online with Shilpi Dutta — functional dietitian, EFT practitioner & figure correction specialist. 17+ years, 2,000+ clients. PCOS, thyroid, menopause, gut health & weight loss."
    kw = "dietitian in Pune, best dietitian Pune, functional dietitian Pune, nutritionist Pune, PCOS dietitian Pune, thyroid diet Pune, menopause weight loss Pune, gut health dietitian Pune, weight loss dietitian Pune, figure correction Pune, EFT therapist Pune, online dietitian India, Shilpi Dutta"
    h = head("index.html", t, d, [org(), person(), site(), page("index.html", t, d), faqs(FAQ)] + videos(), kw) + header("index.html")
    h += f'''
<section class="hero"><div class="wrap split">
 <div>
  <span class="eyebrow fade f1">Shilpi Dutta</span>
  <h1><span class="ln"><span>Functional Dietitian, EFT</span></span><span class="ln"><span>Practitioner &amp; Figure</span></span><span class="ln"><span>Correction Specialist</span></span></h1>
  <p class="lead fade f2">Root-cause healing through 17+ years of Holistic expertise and 2,000+ referral-based transformations. Combining personalized Indian whole-food nutrition, targeted micronutrient protocols, and mind-body alignment.</p>
  <div class="btns fade f3"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">{ICON["wa"]}Book 1-on-1 Consultation</a></div>
  <p class="creds fade f4">Clinical Dietitian • Certified EFT Therapist • Ex-Senior Dietitian, Inlakhs Budhrani Hospital</p>
 </div>
 <div class="hero-art"><span class="leaf l1">{ICON["leaf"]}</span><span class="leaf l2">{ICON["leaf"]}</span>
  <div class="arch"><img src="assets/img/shilpi-dutta.webp" alt="Shilpi Dutta, functional dietitian and EFT practitioner in Pune, founder of YojoFit" width="824" height="1600" fetchpriority="high"></div></div>
</div></section>
<div class="strip"><div class="wrap"><span>17+ Years Experience</span><span>Trusted by 2,000+ Clients Across Pune &amp; Worldwide (100% Referral-Based)</span><span>Ex-Senior Dietitian @ Inlakhs Budhrani Hospital</span><span>Guest Speaker @ Infosys</span></div></div>

<section id="programs"><div class="wrap">
 <span class="eyebrow" data-reveal>Clinical Programs</span><h2 data-reveal>Care that starts with your body’s own signals.</h2>
 <div style="margin-top:1.6rem">{prog_cards()}</div>
</div></section>
{method()}
{testimonials()}
{video_block()}
{cases_block()}
{founder_block()}
<section style="padding-top:1rem"><div class="wrap"><h2 class="center" data-reveal>A calmer way to get started.</h2>{faq_html(FAQ)}</div></section>
''' + cta() + footer()
    write("index.html", h)

def program_page(i, p):
    f = p["slug"] + ".html"
    c = CASES[p["case"]]
    pf = [(f"Who is the {p['name']} program for?", " ".join(x + "." for x in p["who"][:3]).replace("..", ".")),
          ("Can I do this program online?", "Yes. Consultations are available in Pune and online for clients across India and worldwide, with plans built around foods available where you live."),
          ("Will this replace my medicines or doctor’s advice?", "No. Nutrition and EFT support work alongside your doctor’s treatment. Please continue prescribed medicines; any changes should be discussed with your doctor."),
          FAQ[0]]
    srv = {"@type": "Service", "@id": DOMAIN + "/" + f + "#service", "name": p["name"], "serviceType": "Clinical nutrition", "description": p["intro"], "provider": {"@id": ORG},
           "areaServed": [{"@type": "City", "name": "Pune"}, {"@type": "Place", "name": "Online worldwide"}]}
    h = head(f, p["title"], p["desc"], [org(), person(), site(), page(f, p["title"], p["desc"]), srv, faqs(pf), bc([("", "Home"), ("index.html#programs", "Programs"), (f, p["name"])])]) + header("index.html#programs")
    others = "".join(f'<li><a href="{o["slug"]}.html"><span class="link">{o["name"].replace("&", "&amp;")}</span></a></li>' for o in PROGRAMS if o is not p)
    h += f'''
<section class="page-hero"><div class="wrap split">
 <div data-reveal>{crumbs([("index.html", "Home"), ("index.html#programs", "Programs"), ("#", p["kick"])])}
  <h1 style="font-size:clamp(2.2rem,4.4vw,3.4rem)">{p["name"].replace("&", "&amp;")}</h1>
  <p class="lead">{p["card"]}</p>
  <div class="btns"><a class="btn" href="{wa("Hello Shilpi ma'am, I would like to know more about the " + p["name"] + " program.")}" target="_blank" rel="noopener">{ICON["wa"]}Enquire on WhatsApp</a><a class="btn ghost" href="#how">How it works</a></div>
  <p class="creds">With Shilpi Dutta · Clinical Dietitian · Certified EFT Therapist · Pune &amp; online</p></div>
 <div class="photo" data-reveal style="aspect-ratio:16/10"><img src="assets/img/{p["img"]}" alt="{p["name"]} program by YojoFit, Pune" width="390" height="210"></div>
</div></section>
<section style="padding-top:0"><div class="wrap narrow" data-reveal><h2>A root-cause approach, not a generic diet chart.</h2><p>{p["intro"]}</p></div></section>
<section class="band-mist"><div class="wrap grid2" data-stagger>
 <div class="box"><h3>Who this program is for</h3><ul class="list">{"".join(f"<li>{x}</li>" for x in p["who"])}</ul></div>
 <div class="box"><h3>What your plan can include</h3><ul class="list">{"".join(f"<li>{x}</li>" for x in p["inc"])}</ul></div>
</div></section>
<div id="how">{method()}</div>
<section style="padding-top:1rem"><div class="wrap split">
 <article class="case" data-reveal style="max-width:420px"><div class="pic"><img src="assets/img/{c["img"]}" alt="Before and after — {c["t"].replace("Client Case Study: ", "")}" width="380" height="290" loading="lazy"></div><div class="bd"><h3>{c["t"]}</h3>{ticks()}<p>{c["d"]}</p></div></article>
 <div data-reveal><span class="eyebrow">Real client outcome</span><h2>Change that lasts comes from understanding your body.</h2><p>Every plan is built around your reports, routine and goals, with natural Indian food at its centre — no starvation diets.</p><a class="link" href="results.html">See more client results &amp; video stories</a></div>
</div></section>
<section><div class="wrap"><h2 class="center" data-reveal>Questions about this program</h2>{faq_html(pf)}
 <p class="note" style="max-width:44rem;margin-inline:auto;margin-top:1.6rem">Nutrition and EFT support complement, and do not replace, diagnosis and treatment by your doctor. Individual results vary.</p></div></section>
<section style="padding-top:0"><div class="wrap"><h3 data-reveal>Other programs</h3><ul class="list" style="list-style:none;display:flex;flex-wrap:wrap;gap:1.4rem" data-reveal>{others}</ul></div></section>
''' + cta() + footer()
    write(f, h)

def about():
    f = "about.html"; t = "About Shilpi Dutta — Functional Dietitian & EFT Practitioner, Pune | YojoFit"
    d = "Meet Shilpi Dutta: clinical & functional dietitian, certified EFT therapist and figure correction specialist in Pune. 17+ years, ex-Senior Dietitian at Inlaks & Budhrani Hospital, guest speaker at Infosys."
    h = head(f, t, d, [org(), person(), site(), page(f, t, d, "AboutPage"), bc([("", "Home"), (f, "About Shilpi")])], "Shilpi Dutta dietitian, dietitian Pune experience, EFT therapist Pune, clinical dietitian Pune") + header(f)
    h += f'''
<section class="page-hero"><div class="wrap split">
 <div data-reveal>{crumbs([("index.html", "Home"), (f, "About Shilpi")])}
  <span class="eyebrow">Shilpi Dutta</span><h1>New here. Not new to nutrition.</h1>
  <p class="lead">Shilpi Dutta is a clinical and functional dietitian, certified EFT therapist and figure correction specialist with over 17 years of holistic expertise. Her practice, YojoFit, has grown entirely through referrals — more than 2,000 clients across Pune and worldwide.</p>
  <div class="btns"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">{ICON["wa"]}Book 1-on-1 Consultation</a></div></div>
 <div class="hero-art"><div class="arch" style="opacity:1;animation:none"><img src="assets/img/shilpi-dutta.webp" alt="Portrait of Shilpi Dutta, functional dietitian, Pune" width="824" height="1600"></div></div>
</div></section>
<div class="strip"><div class="wrap"><span>17+ Years Experience</span><span>2,000+ Clients · 100% Referral-Based</span><span>Ex-Senior Dietitian @ Inlakhs Budhrani Hospital</span><span>Guest Speaker @ Infosys</span></div></div>
<section><div class="wrap split" style="align-items:start">
 <div data-reveal><h2>Root-cause healing, the Indian way.</h2>
  <p>Shilpi’s work begins with one question: <em>why</em> is your body responding this way? Rather than a one-size-fits-all chart, she reads your medical history and blood chemistry, maps your daily routine, and builds a personalised plan around natural Indian whole foods.</p>
  <p>Her approach combines clinical nutrition, targeted micronutrient protocols, naturopathy and Ayurveda-informed food mapping, figure and posture correction, and EFT (Emotional Freedom Techniques) for the stress and emotional patterns that so often sit behind eating habits.</p>
  <p>She works collaboratively alongside leading physiotherapists, clinical psychologists and medical doctors to deliver 360° mind-body care.</p></div>
 <div class="box" data-reveal><h3>Experience &amp; credentials</h3><ul class="list">
  <li>Clinical Dietitian</li><li>Certified EFT Therapist</li><li>Figure &amp; Posture Correction Specialist</li><li>Ex-Senior Dietitian, Inlakhs Budhrani Hospital, Pune</li><li>Guest Speaker, Infosys</li><li>17+ years of holistic nutrition practice</li><li>2,000+ clients across Pune &amp; worldwide</li></ul></div>
</div></section>
<section class="band-mist"><div class="wrap"><h2 data-reveal>What Shilpi helps with</h2>
 <ul class="chips" data-reveal><li>Weight loss</li><li>PCOS / PCOD</li><li>Thyroid</li><li>Pre &amp; post menopause</li><li>Gut health &amp; acidity</li><li>IBS &amp; bloating</li><li>Post-pregnancy weight</li><li>Figure &amp; posture correction</li><li>Emotional &amp; binge eating</li><li>Corporate wellness talks</li></ul>
 <div style="margin-top:1.6rem">{prog_cards()}</div></div></section>
{method()}
''' + cta() + footer()
    write(f, h)

def results():
    f = "results.html"; t = "Client Results & Video Reviews | Weight Loss & Gut Healing Stories | YojoFit Pune"
    d = "Real client transformations and video reviews from YojoFit, Pune — weight loss, figure correction, post-pregnancy and gut healing with Shilpi Dutta's clinical nutrition."
    h = head(f, t, d, [org(), site(), page(f, t, d, "CollectionPage"), bc([("", "Home"), (f, "Results")])] + videos(), "dietitian reviews Pune, weight loss results Pune, before after weight loss Pune, YojoFit reviews") + header(f)
    h += f'''<section class="page-hero" style="padding-bottom:0"><div class="wrap narrow" data-reveal>{crumbs([("index.html", "Home"), (f, "Results")])}
 <h1>Client results, shared with privacy and care.</h1><p class="lead">YojoFit has grown through referrals alone. These are some of the stories clients have chosen to share.</p></div></section>
{video_block()}{cases_block()}{testimonials()}''' + cta() + footer()
    write(f, h)

def contact():
    f = "contact.html"; t = "Book a Consultation with Shilpi Dutta | Dietitian in Pune & Online | YojoFit"
    d = f"Book a 1-on-1 clinical nutrition consultation with Shilpi Dutta in Pune or online. WhatsApp {PHONE} or email {EMAIL}."
    topics = [p["name"] for p in PROGRAMS] + ["General weight loss", "Corporate wellness talk", "Not sure yet"]
    h = head(f, t, d, [org(), site(), page(f, t, d, "ContactPage"), bc([("", "Home"), (f, "Contact")])], "book dietitian Pune, dietitian near me Pune, online dietitian consultation India") + header(f)
    h += f'''
<section class="page-hero"><div class="wrap">
 <div class="narrow" data-reveal>{crumbs([("index.html", "Home"), (f, "Contact")])}<h1>A calmer way to get started.</h1>
  <p class="lead">Message on WhatsApp with a little about your concern and any recent blood reports. Consultations are available in Pune and online worldwide.</p></div>
 <div class="grid2" style="margin-top:2.2rem;align-items:stretch">
  <div class="box contact-card" style="background:var(--mist);box-shadow:none" data-reveal><h2 style="font-size:2rem">Connect directly</h2>
   <dl><div><dt>WhatsApp &amp; phone</dt><dd><a href="tel:{PHONE_RAW}"><b>{PHONE}</b></a></dd></div><div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
   <div><dt>Instagram</dt><dd><a href="{INSTAGRAM}" target="_blank" rel="noopener">@yojofit_by_shilpi</a></dd></div><div><dt>Location</dt><dd>Pune, Maharashtra · Online consultations worldwide</dd></div></dl>
   <div class="btns" style="margin-top:0"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">{ICON["wa"]}Chat on WhatsApp</a></div></div>
  <div class="box" data-reveal><h2 style="font-size:2rem">Send an enquiry</h2><p class="muted">Your message opens in WhatsApp, ready to send.</p>
   <form id="enquiry" data-wa="{WA}" data-mail="{EMAIL}" novalidate>
    <div class="row2"><div class="field"><label for="f-name">Your name *</label><input id="f-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="f-phone">Phone / WhatsApp *</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div></div>
    <div class="row2"><div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
    <div class="field"><label for="f-mode">Consultation</label><select id="f-mode" name="mode"><option>Online</option><option>In person — Pune</option><option>Either</option></select></div></div>
    <div class="field"><label for="f-topic">I need help with</label><select id="f-topic" name="topic">{"".join(f"<option>{x}</option>" for x in topics)}</select></div>
    <div class="field"><label for="f-msg">Tell us a little (optional)</label><textarea id="f-msg" name="message" placeholder="Age, main concern, recent reports…"></textarea></div>
    <button class="btn" type="submit">{ICON["wa"]}Send on WhatsApp</button>
    <div class="sent" id="sent" role="status"><b>Your message is ready.</b> If WhatsApp didn’t open: <a class="wa link" href="#" target="_blank" rel="noopener">Send on WhatsApp</a> · <a class="ml link" href="#">Send by email</a></div>
   </form></div>
 </div></div></section>
<section style="padding-top:0"><div class="wrap"><h2 class="center" data-reveal>Before you book</h2>{faq_html(FAQ)}</div></section>
''' + footer()
    write(f, h)

def extras():
    h = head("404.html", "Page not found | YojoFit", "This page could not be found.", [site()]).replace("index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1", "noindex") + header("")
    h += '<section class="page-hero" style="min-height:50vh"><div class="wrap narrow"><h1>This page took a different path.</h1><div class="btns"><a class="btn" href="index.html">Back to home</a></div></div></section>' + footer()
    write("404.html", h)
    pages = [("", "1.0"), ("about.html", "0.8"), ("results.html", "0.8"), ("contact.html", "0.8")] + [(p["slug"] + ".html", "0.9") for p in PROGRAMS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
    for u, pr in pages:
        vx = ""
        if u in ("", "results.html"):
            vx = "".join(f'<video:video><video:thumbnail_loc>{DOMAIN}/assets/img/{v["poster"]}</video:thumbnail_loc><video:title>{v["t"].replace("&", "&amp;")}</video:title><video:description>{v["t"].replace("&", "&amp;")} — YojoFit client review</video:description><video:content_loc>{DOMAIN}/assets/video/{v["src"]}</video:content_loc></video:video>' for v in VIDEOS)
        sm += f"<url><loc>{DOMAIN}/{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>{vx}</url>\n"
    write("sitemap.xml", sm + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /build.py\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    write("site.webmanifest", json.dumps({"name": "YojoFit by Shilpi Dutta", "short_name": "YojoFit", "start_url": "/", "display": "standalone", "background_color": "#F6F3EE", "theme_color": "#1F3A2D",
        "icons": [{"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    write("CNAME", "www.yojofit.in\n")

if __name__ == "__main__":
    home(); about(); results(); contact()
    for i, p in enumerate(PROGRAMS): program_page(i, p)
    extras(); print("Built.")
