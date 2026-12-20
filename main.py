from __future__ import annotations

import base64
import html
import mimetypes
from pathlib import Path
from urllib.parse import urlparse

import streamlit as st


# Add your own profile details, projects, and blogs
# here. Empty sections stay hidden or show an honest setup prompt rather than
# displaying invented portfolio content.
PROFILE = {
    "name": "ANIKET RATHOD",
    "headline": "",
    "introduction": "Full Stack Python developer",
    "about": "Technical professional with a strong focus on React.js development, experienced in building scalable applications that provide measurable value to the organization. Proficient in developing reusable React components. Skilled in integrating RESTful APIs, handling dynamic data, and implementing efficient front-end architectures. Familiar with back-end development using NodeJS,.NET technologies, including C, ASP.NET Core Web API, and Entity Framework, along with database management. Also familiar with Python programming concepts, including Python libraries, with training in Artificial Intelligence (AI), Machine Learning (ML), and Generative AI (LLMs). Committed to writing clean, maintainable code, solving complex technical challenges, and continuously enhancing application performance and user experience. Dedicated to continuous learning and applying innovative solutions to ensure excellence across the development lifecycle.",
    "interests": [],
    "philosophy": "",
    "goals": "",
    "location": "Pune, Mahrashtra",
    "email": "aniketrathod2709@gmail.com",
    "github": "https://github.com/Aniket27100709",
    "linkedin": "https://www.linkedin.com/in/aniket-rathod-530a80206/",
    "stackoverflow": "https://stackoverflow.com/users/16735253/aniket-rathod",
    "discord": "https://discord.com/channels/1584166974773137450/1584166975800610818",
    "image": "",
    "resume": "",
}

ROLES = [
    "Software Developer",
    "Full Stack Developer",
    "Python Developer",
    ".NET Developer",
    "React Developer",
]

SKILLS = {
    "Frontend": ["HTML", "CSS", "JavaScript", "React", "Angular"],
    "Backend": ["Python", "C#", "ASP.NET Core", "REST APIs"],
    "Database": ["MySQL", "SQL Server"],
    "Tools": ["Git", "GitHub", "VS Code", "Swagger", "Streamlit"],
}

BLOGS: list[dict[str, str]] = [
    {
        "title": "Beyond Automation: How AI Will Reshape Work, Creativity, and Human Potential",
        "description": "",
        "image": "https://miro.medium.com/v2/resize:fit:4800/format:webp/1*L5EnkIeY69KTu6r19QkNwg.png",
        "url": "https://medium.com/@aniketrathod2707/beyond-automation-how-ai-will-reshape-work-creativity-and-human-potential-576e16eba08e",
    },
    {
        "title":"Translate English to French Using Streamlit and Deep Translator",
        "description":"",
        "image":"https://miro.medium.com/v2/resize:fit:1100/format:webp/1*Os8TbC98J9v16LsnyJBpaw.jpeg",
        "url":"https://medium.com/@aniketrathod2707/translate-english-to-french-using-streamlit-and-deep-translator-a6df37140296"
    },
    {
        "title":"BlockChain a safebox",
        "description":"",
        "image":"https://miro.medium.com/v2/resize:fit:1100/format:webp/1*70Dy3bTsS9gTuqIWfexABg.jpeg",
        "url":"https://medium.com/@aniketrathod2707/blockchain-a-safebox-d60e0a63b553"
    },
    {
        "title":"AWS Cloud a predominent technology",
        "description":"",
        "image":"https://miro.medium.com/v2/resize:fit:1100/format:webp/1*ydY4UcY8e10puQUDW6moGw.jpeg",
        "url":"https://medium.com/@aniketrathod2707/aws-cloud-a-predominent-technology-532f15ca4137"
    },
    {
        "title":"Data Science is the future technology",
        "description":"",
        "image":"https://miro.medium.com/v2/resize:fit:1100/format:webp/1*oMQun4oLQWF6w-6XH617tw.jpeg",
        "url":"https://medium.com/@aniketrathod2707/data-science-is-the-future-technology-c0ae63e7954f"
    }
]

# Add projects with: title, category, description, problem, features,
# technologies, role, github, live_demo, image, and featured. Project images
# link to live_demo when available, otherwise to github.
PROJECTS: list[dict[str, object]] = [
    {
        "title":"Mental Health Insights App",
        "description":"",
        "image":r"C:\Users\ar101\OneDrive\Desktop\streamlit\images\a.png",
        "url":"https://mental-health-insight-1.onrender.com/"
    },
    {
        "title":"RecapP",
        "description":"",
        "image":r"C:\Users\ar101\OneDrive\Desktop\streamlit\images\b.png",
        "url":"https://recapp-app.onrender.com"
    },
    {
        "title":"Spotify Recomendation app",
        "description":"",
        "image":r"C:\Users\ar101\OneDrive\Desktop\streamlit\images\c.png",
        "url":"https://aniket27100709-spotif2-app2-n0ycrn.streamlit.app/"
    },
    {
        "title":"Weather Forecast Application",
        "description":"",
        "image":r"C:\Users\ar101\OneDrive\Desktop\streamlit\images\d.png",
        "url":"https://aniket27100709-weather-forecast-fore-2n8roo.streamlit.app/"
    }
]
# Add blog entries with: title, description, image (an image URL), and url.
# Blog images link directly to the corresponding article.
st.set_page_config(
    page_title=f"{PROFILE['name'] or 'Developer'} | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def safe_url(value: object) -> str:
    """Return a URL only when it uses a supported, non-executable scheme."""
    candidate = str(value or "").strip()
    parsed = urlparse(candidate)
    if parsed.scheme in {"https", "http", "mailto"}:
        return candidate
    return ""


def image_source(value: object) -> str:
    """Return a browser-usable source for a remote or local image."""
    candidate = str(value or "").strip()
    remote_url = safe_url(candidate)
    if remote_url.startswith(("http://", "https://")):
        return remote_url
    if not candidate:
        return ""

    image_path = Path(candidate).expanduser()
    if not image_path.is_absolute():
        image_path = Path(__file__).resolve().parent / image_path
    if not image_path.is_file():
        st.warning(f"Image file not found: {image_path}")
        return ""

    mime_type, _ = mimetypes.guess_type(image_path.name)
    if not mime_type or not mime_type.startswith("image/"):
        st.warning(f"Unsupported image file type: {image_path.name}")
        return ""
    encoded_image = base64.b64encode(image_path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded_image}"


def escaped(value: object) -> str:
    return html.escape(str(value or ""), quote=True)


def render_link(label: str, url: object, css_class: str = "text-link") -> str:
    safe = safe_url(url)
    if not safe:
        return ""
    target = ' target="_blank" rel="noopener noreferrer"' if safe.startswith(("http://", "https://")) else ""
    return f'<a class="{css_class}" href="{html.escape(safe, quote=True)}"{target}>{escaped(label)} ↗</a>'


SOCIAL_ICONS = {
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5.2 3.5a2.1 2.1 0 1 0 0 4.2 2.1 2.1 0 0 0 0-4.2ZM3.4 9h3.6v11.5H3.4V9Zm5.8 0h3.4v1.6h.1c.5-.9 1.7-2 3.5-2 3.7 0 4.4 2.4 4.4 5.5v6.4H17v-5.7c0-1.4 0-3.2-2-3.2s-2.3 1.5-2.3 3.1v5.8H9.2V9Z"/></svg>',
    "github": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .8a11.2 11.2 0 0 0-3.54 21.83c.56.1.76-.24.76-.54v-2.1c-3.1.67-3.76-1.32-3.76-1.32-.5-1.28-1.23-1.62-1.23-1.62-1.01-.69.08-.68.08-.68 1.12.08 1.71 1.15 1.71 1.15.99 1.7 2.6 1.2 3.23.91.1-.72.39-1.2.7-1.48-2.48-.28-5.09-1.24-5.09-5.52 0-1.22.44-2.21 1.15-2.99-.12-.28-.5-1.42.11-2.96 0 0 .94-.3 3.08 1.14a10.7 10.7 0 0 1 5.6 0c2.14-1.44 3.07-1.14 3.07-1.14.61 1.54.23 2.68.12 2.96.72.78 1.14 1.77 1.14 2.99 0 4.29-2.62 5.23-5.11 5.51.4.35.75 1.02.75 2.06v3.08c0 .3.2.65.77.54A11.2 11.2 0 0 0 12 .8Z"/></svg>',
    "stackoverflow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6.3 17.1 11.1 1.2.2-2-11.1-1.2-.2 2Zm.8-4.1 10.8 2.7.5-1.9L7.6 11l-.5 2Zm1.7-4 9.9 5 .9-1.8-9.9-5-.9 1.8Zm3-3.2 8.3 7 .1-2-8.3-7-1.4 2ZM4 18.5V22h16v-3.5h-2V20H6v-1.5H4Z"/></svg>',
    "discord": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.7 5.2a18 18 0 0 0-4.4-1.4l-.6 1.2a16.5 16.5 0 0 0-5.4 0l-.6-1.2a18 18 0 0 0-4.4 1.4C1.5 9.3.8 13.3 1.2 17.3a18 18 0 0 0 5.4 2.7l1.2-2a11 11 0 0 1-1.9-.9l.5-.4a12.8 12.8 0 0 0 11.2 0l.5.4a11 11 0 0 1-1.9.9l1.2 2a18 18 0 0 0 5.4-2.7c.5-4.6-.8-8.6-3.1-12.1ZM8.7 14.8c-1 0-1.8-.9-1.8-2s.8-2 1.8-2 1.8.9 1.8 2-.8 2-1.8 2Zm6.6 0c-1 0-1.8-.9-1.8-2s.8-2 1.8-2 1.8.9 1.8 2-.8 2-1.8 2Z"/></svg>',
}


def render_empty_state(message: str) -> None:
    st.markdown(f'<div class="empty-state">{escaped(message)}</div>', unsafe_allow_html=True)


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    :root {
        --bg: #080b12;
        --panel: rgba(17, 23, 36, .76);
        --border: rgba(157, 176, 213, .13);
        --muted: #9aa8bf;
        --text: #edf2fb;
        --purple: #a78bfa;
        --cyan: #67e8f9;
    }
    html { scroll-behavior: smooth; }
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(ellipse at 18% 8%, rgba(108, 72, 196, .17), transparent 34rem),
            radial-gradient(ellipse at 84% 21%, rgba(28, 143, 177, .12), transparent 32rem),
            var(--bg);
        color: var(--text);
        font-family: 'DM Sans', sans-serif;
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stMain"] .block-container {
        max-width: 1160px;
        padding: 1.2rem 2rem 5rem;
    }
    h1, h2, h3, h4, p, li { color: var(--text); }
    h1, h2, h3, .brand, .hero-title { font-family: 'Space Grotesk', sans-serif; }
    h2 { font-size: clamp(1.7rem, 3vw, 2.45rem); letter-spacing: -.045em; }
    [data-testid="stMarkdownContainer"] p { color: var(--muted); line-height: 1.75; }
    .topbar {
        display:flex; align-items:center; justify-content:space-between;
        padding: 1rem 0 1.35rem; border-bottom: 1px solid var(--border);
    }
    .brand { color:var(--text); font-weight:700; font-size:1.05rem; text-decoration:none; }
    .brand-mark { color:var(--cyan); margin-right:.45rem; }
    .nav-links { display:flex; gap:1.35rem; flex-wrap:wrap; }
    .nav-links a, .text-link {
        color:#b8c5da; text-decoration:none; font-size:.86rem;
        transition: color .2s ease;
    }
    .nav-links a:hover, .text-link:hover { color:var(--cyan); }
    .hero {
        position:relative; overflow:hidden; display:grid;
        grid-template-columns:minmax(0, 1.45fr) minmax(210px, .55fr);
        align-items:center; gap:3rem; padding:6.4rem 0 6rem;
    }
    .hero:before {
        content:""; position:absolute; width:290px; height:290px; right:5%; top:13%;
        border-radius:50%; filter:blur(75px); background:rgba(112, 80, 223, .18);
        pointer-events:none;
    }
    .eyebrow {
        color:var(--cyan); text-transform:uppercase; font-weight:700;
        letter-spacing:.17em; font-size:.72rem;
    }
    .hero-title {
        position:relative; font-size:clamp(2.8rem, 7vw, 5.7rem);
        line-height:1.02; letter-spacing:-.07em; margin:.9rem 0 1rem;
    }
    .hero-title .gradient {
        background:linear-gradient(100deg, #c4b5fd 8%, #8b9cff 52%, #67e8f9 100%);
        -webkit-background-clip:text; background-clip:text; color:transparent;
    }
    .hero-copy { max-width:650px; font-size:1.05rem; }
    .role-line { min-height:2rem; margin:.4rem 0 1.2rem; font-size:1.1rem; color:#c7d2e5; }
    .role-wrap { display:inline-grid; position:relative; height:1.5em; vertical-align:bottom; }
    .role {
        grid-area:1 / 1; display:inline-block; overflow:hidden; white-space:nowrap;
        vertical-align:bottom; border-right:2px solid var(--cyan); width:0;
    }
    .hero-actions { display:flex; gap:.75rem; flex-wrap:wrap; margin-top:1.8rem; }
    .hero-actions a {
        display:inline-flex; align-items:center; padding:.78rem 1.05rem;
        border:1px solid var(--border); border-radius:10px; text-decoration:none;
        color:var(--text); font-size:.9rem; transition:transform .2s, border-color .2s, background .2s;
    }
    .hero-actions a.primary {
        border-color:transparent; color:#0a0c13; font-weight:700;
        background:linear-gradient(110deg, #c4b5fd, #67e8f9);
    }
    .hero-actions a:hover { transform:translateY(-2px); border-color:rgba(103,232,249,.6); }
    .avatar-wrap { position:relative; justify-self:center; width:230px; height:230px; }
    .avatar-glow {
        position:absolute; inset:-10px; border-radius:50%;
        background:linear-gradient(140deg, rgba(167,139,250,.8), rgba(103,232,249,.55));
        filter:blur(26px); opacity:.5;
    }
    .avatar {
        position:relative; width:100%; height:100%; border-radius:50%;
        object-fit:cover; border:1px solid rgba(255,255,255,.2);
        background:linear-gradient(145deg, #25213d, #122b38);
    }
    .section { padding:2.7rem 0; scroll-margin-top:1rem; }
    .section-heading { margin-bottom:1.5rem; }
    .section-kicker { color:var(--purple); font-size:.75rem; letter-spacing:.14em; text-transform:uppercase; font-weight:700; }
    .glass-card {
        height:100%; box-sizing:border-box; padding:1.35rem; border-radius:16px;
        background:linear-gradient(145deg, rgba(22,29,44,.82), rgba(13,18,29,.7));
        border:1px solid var(--border); transition:transform .22s ease, border-color .22s ease, box-shadow .22s ease;
    }
    .glass-card:hover { transform:translateY(-4px); border-color:rgba(167,139,250,.34); box-shadow:0 16px 38px rgba(0,0,0,.2); }
    .glass-card h3 { font-size:1.05rem; margin:.15rem 0 .45rem; }
    .glass-card p { margin:.3rem 0; font-size:.91rem; }
    .project-card, .blog-card { margin-bottom:1.5rem; }
    .about-grid { display:grid; grid-template-columns:1.5fr 1fr; gap:1rem; }
    .highlight { color:var(--cyan); font-size:.78rem; font-weight:600; }
    .skill-grid { display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:1rem; }
    .skill-list { display:flex; flex-wrap:wrap; gap:.5rem; margin-top:.85rem; }
    .badge {
        display:inline-flex; border:1px solid rgba(167,139,250,.19); border-radius:999px;
        padding:.38rem .68rem; background:rgba(139,112,214,.09);
        color:#d5d9ef; font-size:.78rem;
    }
    .project-tools { margin-bottom:1.2rem; }
    .project-image-link { display:block; }
    .project-image { width:100%; max-height:190px; object-fit:cover; border-radius:10px; margin-bottom:1rem; }
    .blog-image-link { display:block; margin-bottom:1rem; }
    .blog-image { display:block; width:100%; height:190px; object-fit:cover; border-radius:10px; }
    .project-meta { color:var(--muted); font-size:.8rem; margin-bottom:.55rem; }
    .project-links { display:flex; gap:1rem; margin-top:1rem; }
    .social-links { display:flex; justify-content:center; gap:.75rem; margin-top:1.2rem; }
    .social-icon {
        display:grid; place-items:center; width:2.7rem; height:2.7rem;
        border:1px solid var(--border); border-radius:50%; color:#c4b5fd;
        background:rgba(17,23,36,.55); transition:transform .2s, color .2s, border-color .2s;
    }
    a.social-icon:hover { transform:translateY(-3px); color:var(--cyan); border-color:rgba(103,232,249,.6); }
    .social-icon svg { width:1.25rem; height:1.25rem; fill:currentColor; }
    .social-icon-disabled { opacity:.55; }
    .detail-label { color:#c4b5fd; font-weight:600; font-size:.82rem; margin-top:.9rem; }
    .timeline-item { border-left:1px solid rgba(167,139,250,.45); padding:0 0 1.3rem 1rem; margin-left:.35rem; }
    .timeline-item:last-child { padding-bottom:0; }
    .empty-state {
        border:1px dashed rgba(157,176,213,.2); border-radius:14px; padding:1.2rem 1.35rem;
        background:rgba(17,23,36,.38); color:#aab7ca; font-size:.9rem; line-height:1.65;
    }
    .contact-card { text-align:center; padding:2rem; }
    .footer { margin-top:3rem; padding-top:1.5rem; border-top:1px solid var(--border); color:#7f8da5; font-size:.82rem; }
    @media (max-width:850px) {
        .hero { grid-template-columns:1fr; padding:4.5rem 0; gap:2.2rem; }
        .avatar-wrap { grid-row:1; width:170px; height:170px; }
        .skill-grid { grid-template-columns:repeat(2, minmax(0,1fr)); }
        .about-grid { grid-template-columns:1fr; }
        .nav-links { gap:.8rem; justify-content:flex-end; }
    }
    @media (max-width:560px) {
        [data-testid="stMain"] .block-container { padding:1rem 1.1rem 3rem; }
        .topbar { align-items:flex-start; gap:.7rem; }
        .nav-links { max-width:220px; font-size:.8rem; }
        .hero { padding:3.5rem 0; }
        .hero-title { font-size:clamp(2.4rem, 12vw, 3.8rem); }
        .skill-grid { grid-template-columns:1fr; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after { scroll-behavior:auto !important; animation-duration:.01ms !important; transition-duration:.01ms !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


nav_items = [
    ("About", "#about"),
    ("Skills", "#skills"),
    ("Projects", "#projects"),
    ("Blogs", "#blogs"),
    ("Contact", "#contact"),
]
navigation = "".join(f'<a href="{href}">{label}</a>' for label, href in nav_items)
st.markdown(
    f'<nav class="topbar"><a class="brand" href="#top"><span class="brand-mark">✦</span>{escaped(PROFILE["name"] or "Portfolio")}</a>'
    f'<div class="nav-links">{navigation}</div></nav><div id="top"></div>',
    unsafe_allow_html=True,
)

name = str(PROFILE["name"] or "").strip()
headline = str(PROFILE["headline"] or "").strip()
introduction = str(PROFILE["introduction"] or "").strip()
role_values = [str(role).strip() for role in ROLES if str(role).strip()]
if not role_values:
    role_values = ["Software Developer"]
cycle = len(role_values) * 3.2
role_rules: list[str] = []
role_spans: list[str] = []
for index, role in enumerate(role_values):
    start = index * 100 / len(role_values)
    type_end = (index + 0.25) * 100 / len(role_values)
    hold_end = (index + 0.82) * 100 / len(role_values)
    end = (index + 1) * 100 / len(role_values)
    width = max(1, len(role))
    role_rules.append(
        f"@keyframes role-{index} {{"
        f"0%,{start:.3f}%{{width:0}}"
        f"{type_end:.3f}%,{hold_end:.3f}%{{width:{width}ch}}"
        f"{end:.3f}%,100%{{width:0}}"
        "}"
    )
    role_spans.append(
        f'<span class="role" style="animation:role-{index} {cycle:.2f}s steps({width},end) infinite">{escaped(role)}</span>'
    )
role_markup = "".join(role_spans)
st.markdown(f"<style>{''.join(role_rules)}</style>", unsafe_allow_html=True)
hero_name = escaped(name) if name else "Your name belongs here."
hero_headline = escaped(headline) if headline else "Thoughtful Application. <span class=\"gradient\">Built with purpose.</span>"
hero_intro = escaped(introduction) if introduction else (
    "A personal space for the projects, skills, and experience that shape your work. "
    "Add your introduction in PROFILE at the top of main.py."
)
avatar_path = str(PROFILE["image"] or "").strip()
avatar = (
    f'<img class="avatar" src="{html.escape(safe_url(avatar_path), quote=True)}" alt="Profile photo">'
    if safe_url(avatar_path)
    else '<div class="avatar" role="img" aria-label="Profile image placeholder" style="display:grid;place-items:center;color:#c4b5fd;font-size:4rem">✦</div>'
)

social_links = "".join(
    link
    for label, key in (("GitHub", "github"), ("LinkedIn", "linkedin"))
    if (link := render_link(label, PROFILE[key]))
)
st.markdown(
    f"""
    <section class="hero">
      <div>
        <div class="eyebrow">Developer portfolio</div>
        <h1 class="hero-title">{hero_name}<br><span>{hero_headline}</span></h1>
        <div class="role-line"><span class="role-wrap">{role_markup}</span></div>
        <p class="hero-copy">{hero_intro}</p>
        <div class="hero-actions">
          <a class="primary" href="#projects">Explore my projects ↓</a>
          {social_links}
        
      </div>
      <div class="avatar-wrap"><div class="avatar-glow"></div>{avatar}</div>
    </section>
    """,
    unsafe_allow_html=True,
)

resume_path = Path(str(PROFILE["resume"] or "")).expanduser()
if str(PROFILE["resume"] or "").strip() and resume_path.is_file():
    st.download_button(
        "Download resume",
        data=resume_path.read_bytes(),
        file_name=resume_path.name,
        mime="application/pdf",
        key="resume_download",
    )
elif str(PROFILE["resume"] or "").strip():
    st.warning(f"Resume file not found: {resume_path}")


st.markdown(
    '<section class="section" id="about"><div class="section-heading"><div class="section-kicker">A little about me</div>'
    '<h2>About</h2></div></section>',
    unsafe_allow_html=True,
)
about = str(PROFILE["about"] or "").strip()
interests = [str(item).strip() for item in PROFILE["interests"] if str(item).strip()]
philosophy = str(PROFILE["philosophy"] or "").strip()
goals = str(PROFILE["goals"] or "").strip()
if about or interests or philosophy or goals:
    left, right = st.columns([1.5, 1], gap="medium")
    with left:
        if about:
            st.markdown(f'<div class="glass-card"><p>{escaped(about)}</p></div>', unsafe_allow_html=True)
        else:
            render_empty_state("Add your professional summary and career background in PROFILE['about'].")
        if interests:
            st.markdown(
                '<div class="glass-card" style="margin-top:1rem"><h3>Areas of interest</h3><div class="skill-list">'
                + "".join(f'<span class="badge">{escaped(item)}</span>' for item in interests)
                + "</div></div>",
                unsafe_allow_html=True,
            )
    with right:
        if philosophy:
            st.markdown(f'<div class="glass-card"><div class="highlight">DEVELOPMENT PHILOSOPHY</div><p>{escaped(philosophy)}</p></div>', unsafe_allow_html=True)
        if goals:
            st.markdown(f'<div class="glass-card" style="margin-top:1rem"><div class="highlight">CAREER GOALS</div><p>{escaped(goals)}</p></div>', unsafe_allow_html=True)
else:
    render_empty_state("Add your summary, background, technical interests, development philosophy, and career goals in PROFILE at the top of main.py.")


st.markdown(
    '<section class="section" id="skills"><div class="section-heading"><div class="section-kicker">My toolkit</div>'
    '<h2>Technical skills</h2></div></section>',
    unsafe_allow_html=True,
)
skill_columns = st.columns(4, gap="medium")
for column, (category, skills) in zip(skill_columns, SKILLS.items()):
    with column:
        st.markdown(
            f'<div class="glass-card"><div class="highlight">{escaped(category.upper())}</div><div class="skill-list">'
            + "".join(f'<span class="badge">{escaped(skill)}</span>' for skill in skills)
            + "</div></div>",
            unsafe_allow_html=True,
        )


st.markdown(
    '<section class="section" id="projects"><div class="section-heading"><div class="section-kicker">Selected work</div>'
    '<h2>Projects</h2><p>Search the work, or filter by category.</p></div></section>',
    unsafe_allow_html=True,
)
if PROJECTS:
    project_col, category_col = st.columns([2, 1], gap="medium")
    with project_col:
        search = st.text_input("Search projects", placeholder="Search title, description, or technology…", label_visibility="collapsed")
    categories = sorted({str(project.get("category") or "Other") for project in PROJECTS})
    with category_col:
        selected_category = st.selectbox("Filter category", ["All categories", *categories], label_visibility="collapsed")
    query = search.casefold().strip()
    visible_projects = [
        project for project in PROJECTS
        if (selected_category == "All categories" or str(project.get("category") or "Other") == selected_category)
        and (not query or query in " ".join(
            [str(project.get(key) or "") for key in ("title", "category", "description", "problem", "role")]
            + [str(value) for value in project.get("technologies", [])]
        ).casefold())
    ]
    featured = [project for project in visible_projects if project.get("featured")]
    if featured:
        st.markdown('<div class="section-kicker" style="margin:.5rem 0 1rem">Featured</div>', unsafe_allow_html=True)
    display_projects = featured + [project for project in visible_projects if project not in featured]
    if display_projects:
        for start in range(0, len(display_projects), 2):
            cards = st.columns(2, gap="medium")
            for column, project in zip(cards, display_projects[start:start + 2]):
                with column:
                    image = image_source(project.get("image"))
                    project_url = (
                        safe_url(project.get("live_demo"))
                        or safe_url(project.get("url"))
                        or safe_url(project.get("github"))
                    )
                    if not project_url.startswith(("http://", "https://")):
                        project_url = ""
                    project_image = (
                        f'<img class="project-image" src="{html.escape(image, quote=True)}" alt="{escaped(project.get("title"))} preview">'
                        if image else ""
                    )
                    image_html = (
                        f'<a class="project-image-link" href="{html.escape(project_url, quote=True)}" target="_blank" rel="noopener noreferrer">{project_image}</a>'
                        if image and project_url else project_image
                    )
                    technology_badges = "".join(
                        f'<span class="badge">{escaped(item)}</span>'
                        for item in project.get("technologies", [])
                    )
                    details = []
                    for label, key in (("The problem", "problem"), ("Key features", "features"), ("My role", "role")):
                        value = project.get(key)
                        if value:
                            if isinstance(value, list):
                                value_html = "<ul>" + "".join(f"<li>{escaped(item)}</li>" for item in value) + "</ul>"
                            else:
                                value_html = f"<p>{escaped(value)}</p>"
                            details.append(f'<div class="detail-label">{label}</div>{value_html}')
                    links = " ".join(
                        link
                        for label, url in (
                            ("GitHub", project.get("github")),
                            ("Live demo", project.get("live_demo") or project.get("url")),
                        )
                        if (link := render_link(label, url))
                    )
                    st.markdown(
                        f'<div class="glass-card project-card">{image_html}<div class="project-meta">{escaped(project.get("category") or "Project")}</div>'
                        f'<h3>{escaped(project.get("title") or "Untitled project")}</h3><p>{escaped(project.get("description"))}</p>'
                        f'<div class="skill-list">{technology_badges}</div><div class="project-links">{links}</div>'
                        f'{"".join(details)}</div>',
                        unsafe_allow_html=True,
                    )
    else:
        render_empty_state("No projects match that search. Try another term or category.")
else:
    render_empty_state("No projects have been added yet. Add project entries to PROJECTS near the top of main.py with a title, description, image URL, and live_demo or github URL. Images link to the live demo when available, otherwise to GitHub.")


st.markdown(
    '<section class="section" id="blogs"><div class="section-heading"><div class="section-kicker">Ideas & writing</div>'
    '<h2>Blogs</h2><p>My Articles posted on medium</p></div></section>',
    unsafe_allow_html=True,
)
if BLOGS:
    for start in range(0, len(BLOGS), 3):
        blog_columns = st.columns(3, gap="medium")
        for column, blog in zip(blog_columns, BLOGS[start:start + 3]):
            with column:
                blog_url = safe_url(blog.get("url"))
                if not blog_url.startswith(("http://", "https://")):
                    blog_url = ""
                image = safe_url(blog.get("image"))
                image_html = (
                    f'<a class="blog-image-link" href="{html.escape(blog_url, quote=True)}" target="_blank" rel="noopener noreferrer">'
                    f'<img class="blog-image" src="{html.escape(image, quote=True)}" alt="{escaped(blog.get("title") or "Blog")}"></a>'
                    if image and blog_url
                    else ""
                )
                article_link = render_link("Read article", blog_url)
                st.markdown(
                    f'<div class="glass-card blog-card">{image_html}<h3>{escaped(blog.get("title") or "Untitled blog")}</h3>'
                    f'<p>{escaped(blog.get("description"))}</p><div class="project-links">{article_link}</div></div>',
                    unsafe_allow_html=True,
                )
else:
    render_empty_state("No blogs have been added yet. Add entries to BLOGS near the top of main.py with a title, description, image URL, and article URL.")

st.markdown(
    '<section class="section" id="contact"><div class="section-heading"><div class="section-kicker">Let’s connect</div>'
    '<h2>Contact</h2></div></section>',
    unsafe_allow_html=True,
)
email = str(PROFILE["email"] or "").strip()
location = str(PROFILE["location"] or "").strip()
contact_social_links = []
for label, key in (
    ("LinkedIn", "linkedin"),
    ("GitHub", "github"),
    ("Stack Overflow", "stackoverflow"),
    ("Discord", "discord"),
):
    profile_url = safe_url(PROFILE[key])
    if not profile_url.startswith(("http://", "https://")):
        profile_url = ""
    icon = SOCIAL_ICONS[key]
    if profile_url:
        contact_social_links.append(
            f'<a class="social-icon" href="{html.escape(profile_url, quote=True)}" target="_blank" '
            f'rel="noopener noreferrer" aria-label="{escaped(label)}" title="{escaped(label)}">{icon}</a>'
        )
    else:
        contact_social_links.append(
            f'<span class="social-icon social-icon-disabled" aria-label="{escaped(label)} URL not configured" '
            f'title="Add your {escaped(label)} URL in PROFILE">{icon}</span>'
        )

st.markdown(
    '<div class="glass-card contact-card"><h3>Have a project in mind?</h3>'
    + (f"<p>{escaped(location)}</p>" if location else "")
    + (f'<p>{render_link(email, f"mailto:{email}" if "@" in email else "")}</p>' if email else "")
    + '<div class="social-links">' + "".join(contact_social_links) + "</div>"
    + "</div>",
    unsafe_allow_html=True,
)
if not (email or location or any(PROFILE[key] for key in ("github", "linkedin", "stackoverflow", "discord"))):
    st.caption("Add your contact details and social profile URLs in PROFILE at the top of main.py.")

st.markdown(
    f'<footer class="footer">Designed and built with Streamlit{(" · " + escaped(name)) if name else ""}</footer>',
    unsafe_allow_html=True,
)
