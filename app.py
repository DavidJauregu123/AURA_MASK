import streamlit as st
import base64
import os

st.set_page_config(
    page_title="AURA — Somnia Mask G1",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Load video as base64 ─────────────────────────────────────────────────────
_base_dir = os.path.dirname(os.path.abspath(__file__))
_video_path = os.path.join(_base_dir, "Imagenes", "video_promocional.mp4")
_video_b64 = ""
if os.path.exists(_video_path):
    with open(_video_path, "rb") as _f:
        _video_b64 = base64.b64encode(_f.read()).decode()

# ── Global CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Inter:wght@300;400;500;600&display=swap');

  /* Reset & base */
  html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #FAFAF7;
    color: #2C2C2C;
  }

  /* Hide default Streamlit chrome */
  #MainMenu, footer, header { visibility: hidden; }
  .block-container { padding: 0 !important; max-width: 100% !important; }
  .stApp { background: #FAFAF7; }

  /* ── Navbar (Tiendanube-style) ── */
  .navbar {
    position: fixed; top: 0; left: 0; right: 0; z-index: 1000;
    background: rgba(8, 8, 20, 0.55);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-bottom: 1px solid rgba(255,255,255,.08);
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 60px; height: 68px;
    transition: background .3s;
  }
  .navbar.scrolled {
    background: rgba(250,250,247,0.97);
    border-bottom: 1px solid #E8E4DC;
  }
  .navbar-left { display:flex; align-items:center; gap:10px; }
  .navbar-logo {
    font-family:'Playfair Display',serif; font-size:1.5rem; font-weight:700;
    color:#fff; letter-spacing:5px; text-decoration:none;
  }
  .navbar.scrolled .navbar-logo { color:#2C2C2C; }
  .navbar-center { display:flex; align-items:center; gap:8px; }
  .navbar-center a {
    text-decoration:none; color:rgba(255,255,255,.85); font-size:.875rem;
    font-weight:500; padding:7px 16px; border-radius:100px;
    transition: background .2s, color .2s;
  }
  .navbar-center a:hover { background:rgba(255,255,255,.12); color:#fff; }
  .navbar.scrolled .navbar-center a { color:#444; }
  .navbar.scrolled .navbar-center a:hover { background:#F2EFE9; color:#2C2C2C; }
  .navbar-right { display:flex; align-items:center; gap:12px; }
  .navbar-login {
    color:rgba(255,255,255,.8); font-size:.875rem; font-weight:500;
    text-decoration:none; display:flex; align-items:center; gap:6px;
    padding:7px 14px; border-radius:100px; transition: all .2s;
  }
  .navbar-login:hover { background:rgba(255,255,255,.12); color:#fff; }
  .navbar.scrolled .navbar-login { color:#555; }
  .navbar.scrolled .navbar-login:hover { background:#F2EFE9; color:#2C2C2C; }
  .navbar-cta {
    background:#fff; color:#2C2C2C !important; padding:9px 22px; border-radius:100px;
    font-size:.82rem; font-weight:700; letter-spacing:.3px; text-decoration:none;
    transition: all .2s; box-shadow: 0 2px 12px rgba(0,0,0,.15);
    border: none; cursor: pointer;
  }
  .navbar-cta:hover { background:#7A9E7E; color:#fff !important; transform:translateY(-1px); box-shadow:0 6px 20px rgba(122,158,126,.4); }
  .navbar.scrolled .navbar-cta { background:#2C2C2C; color:#fff !important; }
  .navbar.scrolled .navbar-cta:hover { background:#7A9E7E; }
  .lang-toggle {
    font-size:.78rem; color:rgba(255,255,255,.7); cursor:pointer;
    border:1px solid rgba(255,255,255,.3); border-radius:100px; padding:4px 12px;
    transition: all .2s;
  }
  .lang-toggle:hover { border-color:rgba(255,255,255,.6); color:#fff; }
  .navbar.scrolled .lang-toggle { color:#777; border-color:#ddd; }
  /* Spacer below fixed navbar */
  .navbar-spacer { height: 68px; }
  /* Nav spans behave like buttons — no Streamlit link interception */
  .nav-btn { cursor: pointer; user-select: none; }
  .navbar-center .nav-btn {
    text-decoration:none; color:rgba(255,255,255,.85); font-size:.875rem;
    font-weight:500; padding:7px 16px; border-radius:100px;
    transition: background .2s, color .2s; display:inline-block;
  }
  .navbar-center .nav-btn:hover { background:rgba(255,255,255,.12); color:#fff; }
  .navbar.scrolled .navbar-center .nav-btn { color:#444; }
  .navbar.scrolled .navbar-center .nav-btn:hover { background:#F2EFE9; color:#2C2C2C; }
  /* CTA buttons in body as spans/buttons */
  .cta-span {
    display:inline-block; cursor:pointer; user-select:none;
  }

  /* ── Section wrappers ── */
  .section { padding: 100px 80px; }
  .section-sm { padding: 70px 80px; }
  .section-alt { background:#F2EFE9; }
  .section-dark { background:#1E1E1E; color:#F5F0E8; }

  /* ── Typography ── */
  .eyebrow {
    font-size:.75rem; font-weight:600; letter-spacing:3px; text-transform:uppercase;
    color:#7A9E7E; margin-bottom:16px; display:block;
  }
  .eyebrow-light { color:#9BC49E; }
  h1.display { font-family:'Playfair Display',serif; font-size:clamp(2.8rem,6vw,5rem); font-weight:700; line-height:1.1; margin:0 0 24px; }
  h2.section-title { font-family:'Playfair Display',serif; font-size:clamp(2rem,4vw,3rem); font-weight:600; line-height:1.2; margin:0 0 20px; }
  h3.card-title { font-family:'Playfair Display',serif; font-size:1.35rem; font-weight:600; margin:0 0 10px; }
  p.lead { font-size:1.15rem; line-height:1.75; color:#555; max-width:600px; }
  p.body { font-size:.95rem; line-height:1.7; color:#666; }

  /* ── Buttons ── */
  button { font-family:'Inter',sans-serif; }
  .btn-primary {
    display:inline-block; background:#2C2C2C; color:#fff; padding:15px 36px;
    border-radius:100px; font-size:.9rem; font-weight:600; letter-spacing:.8px;
    text-decoration:none; transition:all .25s; cursor:pointer; border:none;
  }
  .btn-primary:hover { background:#7A9E7E; transform:translateY(-2px); box-shadow:0 8px 24px rgba(122,158,126,.35); }
  .btn-outline {
    display:inline-block; border:1.5px solid #2C2C2C; color:#2C2C2C; padding:14px 34px;
    border-radius:100px; font-size:.9rem; font-weight:600; letter-spacing:.8px;
    text-decoration:none; transition:all .25s; cursor:pointer; background:transparent; margin-left:14px;
  }
  .btn-outline:hover { background:#2C2C2C; color:#fff; transform:translateY(-2px); }
  .btn-light {
    display:inline-block; background:#F5F0E8; color:#2C2C2C; padding:15px 36px;
    border-radius:100px; font-size:.9rem; font-weight:600; letter-spacing:.8px;
    text-decoration:none; transition:all .25s; cursor:pointer; border:none; margin-left:14px;
  }
  .btn-light:hover { background:#fff; transform:translateY(-2px); }

  /* ── Hero (video background) ── */
  .hero {
    position: relative;
    min-height: 100vh;
    display: flex; align-items: center;
    padding: 0 80px;
    overflow: hidden;
  }
  .hero-video {
    position: absolute; inset: 0; z-index: 0;
    width: 100%; height: 100%; object-fit: cover;
    object-position: center;
  }
  /* Dark gradient overlay like Tiendanube */
  .hero-overlay {
    position: absolute; inset: 0; z-index: 1;
    background: linear-gradient(
      105deg,
      rgba(8,8,20,.78) 0%,
      rgba(8,8,20,.55) 55%,
      rgba(8,8,20,.20) 100%
    );
  }
  /* Subtle green tint layer */
  .hero-tint {
    position: absolute; inset: 0; z-index: 1;
    background: radial-gradient(ellipse at 20% 60%, rgba(90,138,94,.18) 0%, transparent 60%);
  }
  .hero-content { max-width:680px; position:relative; z-index:2; }
  .hero-badge {
    display:inline-flex; align-items:center; gap:8px;
    background:rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.25);
    backdrop-filter: blur(8px);
    border-radius:100px; padding:6px 16px; font-size:.78rem; font-weight:500; color:rgba(255,255,255,.9);
    margin-bottom:32px;
  }
  .hero-badge .dot { width:6px; height:6px; border-radius:50%; background:#9BC49E; }
  /* Override display heading color for hero */
  .hero-content h1.display { color:#fff; text-shadow: 0 2px 20px rgba(0,0,0,.3); }
  .hero-content h1.display em { color:#9BC49E; font-style:italic; }
  .hero-content p.lead { color:rgba(255,255,255,.82); }
  .hero-stats {
    display:flex; gap:48px; margin-top:48px; padding-top:40px;
    border-top:1px solid rgba(255,255,255,.18);
  }
  .hero-stat-num {
    font-family:'Playfair Display',serif; font-size:2rem; font-weight:700; color:#9BC49E;
  }
  .hero-stat-label { font-size:.78rem; color:rgba(255,255,255,.6); margin-top:2px; }
  /* Scroll hint */
  .scroll-hint {
    position:absolute; bottom:36px; left:50%; transform:translateX(-50%);
    z-index:2; display:flex; flex-direction:column; align-items:center; gap:8px;
    color:rgba(255,255,255,.5); font-size:.72rem; letter-spacing:2px; text-transform:uppercase;
    animation: bounceDown 2s infinite;
  }
  @keyframes bounceDown {
    0%,100%{ transform:translateX(-50%) translateY(0); }
    50%{ transform:translateX(-50%) translateY(6px); }
  }
  /* Hero buttons override */
  .hero-content .btn-primary { background:#7A9E7E; color:#fff; }
  .hero-content .btn-primary:hover { background:#5A8A5E; }
  .hero-content .btn-outline { border-color:rgba(255,255,255,.5); color:#fff; }
  .hero-content .btn-outline:hover { background:rgba(255,255,255,.12); color:#fff; }
  /* Floating tags (keep for decoration) */
  .hero-visual { display:none; }

  /* ── Stats bar ── */
  .stats-bar {
    background:#2C2C2C; padding:36px 80px;
    display:grid; grid-template-columns:repeat(4,1fr); gap:20px;
  }
  .stat-item { text-align:center; padding:0 20px; border-right:1px solid #444; }
  .stat-item:last-child { border-right:none; }
  .stat-num { font-family:'Playfair Display',serif; font-size:2.2rem; font-weight:700; color:#9BC49E; }
  .stat-label { font-size:.8rem; color:#aaa; margin-top:4px; line-height:1.4; }

  /* ── Problem ── */
  .problem-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:28px; margin-top:60px; }
  .problem-card {
    background:#fff; border-radius:20px; padding:40px 32px;
    border:1px solid #EAE7E0; transition:transform .25s, box-shadow .25s;
  }
  .problem-card:hover { transform:translateY(-6px); box-shadow:0 20px 48px rgba(0,0,0,.08); }
  .problem-icon { font-size:2.5rem; margin-bottom:20px; }
  .problem-stat { font-family:'Playfair Display',serif; font-size:2.8rem; font-weight:700; color:#2C2C2C; margin-bottom:8px; }
  .problem-stat span { color:#7A9E7E; }

  /* ── Product features ── */
  .features-grid { display:grid; grid-template-columns:repeat(2,1fr); gap:24px; margin-top:48px; }
  .feature-item {
    display:flex; gap:20px; align-items:flex-start;
    background:#fff; border-radius:16px; padding:28px 24px;
    border:1px solid #EAE7E0; transition:all .25s;
  }
  .feature-item:hover { border-color:#7A9E7E; box-shadow:0 8px 24px rgba(122,158,126,.12); }
  .feature-icon {
    width:48px; height:48px; min-width:48px; border-radius:12px;
    background: linear-gradient(135deg, #E8F0E9, #D4E4D6);
    display:flex; align-items:center; justify-content:center; font-size:1.4rem;
  }

  /* ── How it works ── */
  .steps-container { display:grid; grid-template-columns:repeat(4,1fr); gap:0; margin-top:60px; position:relative; }
  .steps-container::before {
    content:''; position:absolute; top:44px; left:12.5%; right:12.5%;
    height:1px; background: linear-gradient(90deg, #7A9E7E, #C8DCC8);
    z-index:0;
  }
  .step { text-align:center; padding:0 20px; position:relative; z-index:1; }
  .step-num {
    width:88px; height:88px; border-radius:50%;
    background: linear-gradient(135deg, #E8F0E9, #D0E4D2);
    display:inline-flex; align-items:center; justify-content:center;
    font-size:1.8rem; margin-bottom:24px;
    box-shadow:0 8px 24px rgba(122,158,126,.2);
    border:3px solid #fff;
  }
  .step-label { font-size:.7rem; font-weight:600; letter-spacing:2px; text-transform:uppercase; color:#7A9E7E; margin-bottom:8px; }

  /* ── Comparison table ── */
  .compare-table { width:100%; border-collapse:collapse; margin-top:48px; border-radius:20px; overflow:hidden; box-shadow:0 4px 32px rgba(0,0,0,.06); }
  .compare-table th { background:#2C2C2C; color:#F5F0E8; padding:18px 20px; font-size:.82rem; font-weight:600; letter-spacing:.5px; text-align:center; }
  .compare-table th:first-child { text-align:left; background:#1a1a1a; }
  .compare-table th.aura-col { background:#7A9E7E; }
  .compare-table td { padding:16px 20px; text-align:center; font-size:.88rem; border-bottom:1px solid #F0EDE8; }
  .compare-table td:first-child { text-align:left; font-weight:500; color:#444; background:#FAFAF7; }
  .compare-table tr:last-child td { border-bottom:none; }
  .compare-table tr:hover td { background:#F7F4EF; }
  .compare-table tr:hover td:first-child { background:#F2EFE9; }
  .compare-table .aura-col { background:rgba(122,158,126,.07); }
  .check { color:#7A9E7E; font-size:1.1rem; font-weight:700; }
  .cross { color:#C9A8A8; font-size:1rem; }
  .aura-row-header { font-weight:700 !important; color:#2C2C2C !important; }

  /* ── Market ── */
  .market-grid { display:grid; grid-template-columns:1fr 1fr; gap:60px; align-items:center; }
  .market-visual {
    background: linear-gradient(135deg, #2C2C2C, #404040);
    border-radius:24px; padding:48px; text-align:center;
  }
  .market-big { font-family:'Playfair Display',serif; font-size:4rem; font-weight:700; color:#9BC49E; }
  .market-sub { font-size:.85rem; color:#aaa; margin-top:4px; }
  .market-arrow { font-size:3rem; color:#7A9E7E; margin:16px 0; }
  .market-big-2 { font-family:'Playfair Display',serif; font-size:4.5rem; font-weight:700; color:#fff; }

  /* ── Pricing ── */
  .pricing-grid { display:grid; grid-template-columns:1fr 1fr; gap:28px; margin-top:48px; max-width:900px; margin-left:auto; margin-right:auto; }
  .price-card {
    background:#fff; border-radius:24px; padding:44px 36px;
    border:1px solid #EAE7E0; position:relative;
    transition:transform .25s, box-shadow .25s;
  }
  .price-card:hover { transform:translateY(-6px); box-shadow:0 24px 60px rgba(0,0,0,.1); }
  .price-card.featured { background:#2C2C2C; color:#F5F0E8; border-color:transparent; }
  .price-card.featured .body { color:#aaa; }
  .price-badge {
    position:absolute; top:-12px; left:50%; transform:translateX(-50%);
    background:#7A9E7E; color:#fff; font-size:.72rem; font-weight:700;
    letter-spacing:1.5px; text-transform:uppercase; padding:5px 18px; border-radius:100px;
  }
  .price-num {
    font-family:'Playfair Display',serif; font-size:3.5rem; font-weight:700;
    margin:20px 0 4px; color:#2C2C2C;
  }
  .price-card.featured .price-num { color:#9BC49E; }
  .price-period { font-size:.82rem; color:#999; }
  .price-card.featured .price-period { color:#888; }
  .price-features { list-style:none; padding:0; margin:28px 0 0; }
  .price-features li {
    padding:10px 0; border-bottom:1px solid #F0EDE8;
    font-size:.88rem; display:flex; align-items:center; gap:10px;
  }
  .price-card.featured .price-features li { border-color:#3a3a3a; color:#ccc; }
  .price-features li::before { content:'✓'; color:#7A9E7E; font-weight:700; }

  /* ── Team ── */
  .team-grid { display:grid; grid-template-columns:repeat(5,1fr); gap:24px; margin-top:48px; }
  .team-card {
    background:#fff; border-radius:20px; padding:32px 20px; text-align:center;
    border:1px solid #EAE7E0; transition:all .25s;
  }
  .team-card:hover { transform:translateY(-4px); box-shadow:0 16px 40px rgba(0,0,0,.08); }
  .team-avatar {
    width:72px; height:72px; border-radius:50%; margin:0 auto 16px;
    background: linear-gradient(135deg, #E8F0E9, #C8DCC8);
    display:flex; align-items:center; justify-content:center;
    font-size:1.6rem; font-family:'Playfair Display',serif; font-weight:700; color:#5A8A5E;
  }
  .team-name { font-weight:600; font-size:.92rem; margin-bottom:4px; }
  .team-role { font-size:.78rem; color:#999; }

  /* ── Contact form ── */
  .contact-container { max-width:640px; margin:0 auto; text-align:center; }
  .form-wrapper {
    background:#fff; border-radius:24px; padding:48px;
    border:1px solid #EAE7E0; box-shadow:0 8px 40px rgba(0,0,0,.06);
    margin-top:40px; text-align:left;
  }
  .form-group { margin-bottom:20px; }
  .form-label { display:block; font-size:.82rem; font-weight:600; color:#444; margin-bottom:8px; letter-spacing:.3px; }
  .form-input {
    width:100%; padding:13px 18px; border:1.5px solid #E8E4DC; border-radius:12px;
    font-family:'Inter',sans-serif; font-size:.9rem; color:#2C2C2C;
    background:#FAFAF7; transition:border-color .2s, box-shadow .2s; outline:none; box-sizing:border-box;
  }
  .form-input:focus { border-color:#7A9E7E; box-shadow:0 0 0 3px rgba(122,158,126,.15); }
  .form-row { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
  .form-submit {
    width:100%; padding:16px; background:#2C2C2C; color:#fff; border:none; border-radius:100px;
    font-family:'Inter',sans-serif; font-size:.92rem; font-weight:600; letter-spacing:.8px;
    cursor:pointer; transition:all .25s; margin-top:8px;
  }
  .form-submit:hover { background:#7A9E7E; transform:translateY(-2px); box-shadow:0 8px 24px rgba(122,158,126,.3); }

  /* ── Footer ── */
  .footer { background:#1A1A1A; color:#aaa; padding:60px 80px 36px; }
  .footer-grid { display:grid; grid-template-columns:2fr 1fr 1fr 1fr; gap:48px; margin-bottom:48px; }
  .footer-logo { font-family:'Playfair Display',serif; font-size:1.4rem; color:#fff; letter-spacing:4px; margin-bottom:16px; }
  .footer-desc { font-size:.85rem; line-height:1.7; color:#777; }
  .footer-heading { font-size:.78rem; font-weight:700; letter-spacing:2px; text-transform:uppercase; color:#fff; margin-bottom:20px; }
  .footer-links { list-style:none; padding:0; margin:0; }
  .footer-links li { margin-bottom:10px; }
  .footer-links a { color:#777; text-decoration:none; font-size:.85rem; transition:color .2s; }
  .footer-links a:hover { color:#9BC49E; }
  .footer-bottom { border-top:1px solid #2a2a2a; padding-top:28px; display:flex; justify-content:space-between; align-items:center; }
  .footer-copy { font-size:.8rem; color:#555; }
  .footer-socials { display:flex; gap:16px; }
  .social-btn {
    width:36px; height:36px; border-radius:50%; background:#2a2a2a;
    display:flex; align-items:center; justify-content:center; font-size:.85rem;
    transition:background .2s; cursor:pointer;
  }
  .social-btn:hover { background:#7A9E7E; }

  /* ── Divider ── */
  .divider { height:1px; background: linear-gradient(90deg, transparent, #E0DDD6, transparent); margin:0; }

  /* ── Responsive tweaks ── */
  @media (max-width:900px) {
    .navbar { padding:0 24px; }
    .section { padding:60px 24px; }
    .stats-bar { grid-template-columns:repeat(2,1fr); padding:36px 24px; }
    .problem-grid,.features-grid,.steps-container,.team-grid { grid-template-columns:1fr 1fr; }
    .steps-container::before { display:none; }
    .market-grid,.pricing-grid { grid-template-columns:1fr; }
    .hero { padding:80px 24px; min-height:auto; }
    .hero-visual { display:none; }
    .footer-grid { grid-template-columns:1fr 1fr; }
  }

  /* Scroll animation stub */
  .fade-in { animation: fadeUp .6s ease both; }
  @keyframes fadeUp { from { opacity:0; transform:translateY(24px); } to { opacity:1; transform:translateY(0); } }

  /* Notification banner */
  .notify-banner {
    background: linear-gradient(90deg, #7A9E7E, #5A8A5E);
    color:#fff; text-align:center; padding:10px; font-size:.82rem; font-weight:500; letter-spacing:.3px;
  }
  .notify-banner a { color:#E8F0E9; text-decoration:underline; }

  /* Divider dot */
  .dot-divider { text-align:center; color:#D0CCC6; font-size:1.2rem; letter-spacing:8px; margin:0; }
</style>
""", unsafe_allow_html=True)

# ── Navbar ──────────────────────────────────────────────────────────────────
st.markdown("""
<nav class="navbar" id="main-navbar">
  <div class="navbar-left">
    <span class="navbar-logo nav-btn" data-scroll-to="top">AURA</span>
  </div>
  <div class="navbar-center">
    <span class="nav-btn" data-scroll-to="top">Inicio</span>
    <span class="nav-btn" data-scroll-to="producto">Producto</span>
    <span class="nav-btn" data-scroll-to="como-funciona">Cómo funciona</span>
    <span class="nav-btn" data-scroll-to="competencia">Comparativa</span>
    <span class="nav-btn" data-scroll-to="mercado">Mercado</span>
    <span class="nav-btn" data-scroll-to="precios">Precios</span>
    <span class="nav-btn" data-scroll-to="nosotros">Nosotros</span>
  </div>
  <div class="navbar-right">
    <span class="lang-toggle">ES / EN</span>
    <span class="navbar-login nav-btn" data-scroll-to="nosotros">👤 Equipo</span>
    <span class="navbar-cta nav-btn" data-scroll-to="preregistro">Unirme a la lista</span>
  </div>
</nav>
""", unsafe_allow_html=True)

# ── JavaScript via components.html (única forma de ejecutar JS en Streamlit) ─
import streamlit.components.v1 as _components
_components.html("""
<script>
var _doc = window.parent.document;

// Scroll suave a sección o al tope
function _scrollTo(target) {
  if (target === 'top') {
    window.parent.scrollTo({ top: 0, behavior: 'smooth' });
  } else {
    var el = _doc.getElementById(target);
    if (el) el.scrollIntoView({ behavior: 'smooth' });
  }
}

// Event delegation en el documento padre
_doc.addEventListener('click', function(e) {
  var el = e.target.closest('[data-scroll-to]');
  if (!el) return;
  _scrollTo(el.getAttribute('data-scroll-to'));
});

// Efecto de scroll en navbar
var _nav = _doc.getElementById('main-navbar');
window.parent.addEventListener('scroll', function() {
  if (!_nav) return;
  if (window.parent.scrollY > 60) _nav.classList.add('scrolled');
  else _nav.classList.remove('scrolled');
});
</script>
""", height=0)

# ══════════════════════════════════════════════════════════════════════════════
# 1 — HERO (video background)
# ══════════════════════════════════════════════════════════════════════════════
_video_src = f"data:video/mp4;base64,{_video_b64}" if _video_b64 else ""
_video_tag = f'<video class="hero-video" autoplay loop muted playsinline><source src="{_video_src}" type="video/mp4"></video>' if _video_src else '<div class="hero-video" style="background:linear-gradient(135deg,#0a0a14,#1a2a1e);"></div>'

st.markdown(f"""
<section class="hero" id="inicio">
  {_video_tag}
  <div class="hero-overlay"></div>
  <div class="hero-tint"></div>

  <div class="hero-content fade-in">
    <div class="hero-badge">
      <span class="dot"></span>
      Somnia Neuro-Tech S.A. · Cancún, México
    </div>
    <span class="eyebrow eyebrow-light">Neurotecnología del sueño</span>
    <h1 class="display">Donde tu día&nbsp;termina,<br><em>tu recuperación comienza.</em></h1>
    <p class="lead">Tu refugio neurológico. Duerme como nunca,&nbsp;<strong style="color:#9BC49E;">rinde como siempre.</strong></p>
    <div style="margin-top:36px; display:flex; gap:0; flex-wrap:wrap;">
      <button data-scroll-to="preregistro" class="btn-primary">Unirme a la lista de espera</button>
      <button data-scroll-to="producto" class="btn-outline">Ver el producto</button>
    </div>
    <div class="hero-stats">
      <div>
        <div class="hero-stat-num">$26.98B</div>
        <div class="hero-stat-label">Mercado global<br>sleep tech 2025</div>
      </div>
      <div>
        <div class="hero-stat-num">852M</div>
        <div class="hero-stat-label">Adultos con<br>insomnio crónico</div>
      </div>
      <div>
        <div class="hero-stat-num">82%</div>
        <div class="hero-stat-label">Trabajadores en<br>riesgo de burnout</div>
      </div>
    </div>
  </div>

  <div class="scroll-hint">
    <span>↓</span>
    <span>Descubre</span>
  </div>
</section>
""", unsafe_allow_html=True)

# ── Stats bar ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="stats-bar">
  <div class="stat-item">
    <div class="stat-num">$1B+</div>
    <div class="stat-label">Pérdidas anuales en productividad por falta de sueño</div>
  </div>
  <div class="stat-item">
    <div class="stat-num">74%</div>
    <div class="stat-label">Consumidores prefieren tech con bienestar integrado</div>
  </div>
  <div class="stat-item">
    <div class="stat-num">18.5%</div>
    <div class="stat-label">CAGR proyectado del sector sleep tech 2025–2034</div>
  </div>
  <div class="stat-item">
    <div class="stat-num">5 en 1</div>
    <div class="stat-label">Único dispositivo con EEG + audio + aromas + app + apagado auto</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 2 — EL PROBLEMA
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<section class="section" id="problema">
  <div style="max-width:700px; margin:0 auto; text-align:center;">
    <span class="eyebrow">El problema</span>
    <h2 class="section-title">La crisis silenciosa del sueño moderno</h2>
    <p class="lead" style="margin:0 auto;">El mundo vive una epidemia de insomnio y burnout que drena la salud, la productividad y la calidad de vida de millones. Hasta ahora, ningún dispositivo había resuelto el problema de raíz.</p>
  </div>

  <div class="problem-grid">
    <div class="problem-card">
      <div class="problem-icon">😴</div>
      <div class="problem-stat">852<span>M</span></div>
      <h3 class="card-title">Adultos con insomnio</h3>
      <p class="body">El insomnio crónico afecta al 10–30% de la población mundial adulta, reduciendo expectativa de vida y salud cognitiva.</p>
    </div>
    <div class="problem-card">
      <div class="problem-icon">🔥</div>
      <div class="problem-stat">82<span>%</span></div>
      <h3 class="card-title">Trabajadores en burnout</h3>
      <p class="body">4 de cada 5 trabajadores globales reportan síntomas de burnout. La privación de sueño es el principal detonante.</p>
    </div>
    <div class="problem-card">
      <div class="problem-icon">💸</div>
      <div class="problem-stat">$1<span>B+</span></div>
      <h3 class="card-title">USD en pérdidas anuales</h3>
      <p class="body">Las empresas pierden más de 1 billón de dólares al año en productividad perdida por empleados que no duermen bien.</p>
    </div>
  </div>

  <div style="margin-top:60px; background:linear-gradient(135deg,#E8F0E9,#F0EDE8); border-radius:24px; padding:48px; display:grid; grid-template-columns:1fr 1fr; gap:40px; align-items:center;">
    <div>
      <span class="eyebrow">La solución existente falla</span>
      <h3 class="card-title" style="font-size:1.6rem;">Las pastillas adormecen. Los rastreadores informan.<br><em>AURA te recupera.</em></h3>
      <p class="body">Los somníferos tienen efectos secundarios. Los wearables solo monitorean. Ningún dispositivo en el mercado actúa proactivamente sobre el estado neurológico del usuario para inducir y optimizar el sueño.</p>
    </div>
    <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px;">
      <div style="background:#fff; border-radius:16px; padding:24px; text-align:center; box-shadow:0 4px 16px rgba(0,0,0,.05);">
        <div style="font-size:1.8rem; margin-bottom:8px;">💊</div>
        <div style="font-weight:600; font-size:.9rem; color:#2C2C2C;">Pastillas</div>
        <div style="font-size:.78rem; color:#C9A8A8; margin-top:4px;">Dependencia · Efectos 2°</div>
      </div>
      <div style="background:#fff; border-radius:16px; padding:24px; text-align:center; box-shadow:0 4px 16px rgba(0,0,0,.05);">
        <div style="font-size:1.8rem; margin-bottom:8px;">📊</div>
        <div style="font-weight:600; font-size:.9rem; color:#2C2C2C;">Wearables</div>
        <div style="font-size:.78rem; color:#C9A8A8; margin-top:4px;">Solo monitorean</div>
      </div>
      <div style="background:#fff; border-radius:16px; padding:24px; text-align:center; box-shadow:0 4px 16px rgba(0,0,0,.05);">
        <div style="font-size:1.8rem; margin-bottom:8px;">🎵</div>
        <div style="font-weight:600; font-size:.9rem; color:#2C2C2C;">Apps de meditación</div>
        <div style="font-size:.78rem; color:#C9A8A8; margin-top:4px;">Sin activación sensorial</div>
      </div>
      <div style="background: linear-gradient(135deg, #2C2C2C, #404040); border-radius:16px; padding:24px; text-align:center; box-shadow:0 4px 16px rgba(0,0,0,.15);">
        <div style="font-size:1.8rem; margin-bottom:8px;">🌙</div>
        <div style="font-weight:700; font-size:.9rem; color:#9BC49E;">AURA G1</div>
        <div style="font-size:.78rem; color:#7A9E7E; margin-top:4px;">Actúa · Detecta · Optimiza</div>
      </div>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 3 — EL PRODUCTO
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div id="producto" class="section section-alt">', unsafe_allow_html=True)

_prod_col_left, _prod_col_right = st.columns([1, 1], gap="large")

with _prod_col_left:
    st.markdown("""
    <span class="eyebrow">Somnia Mask G1</span>
    <h2 class="section-title">Ingeniería del sueño.<br>Rediseñada desde cero.</h2>
    <p class="lead">La primera máscara facial que combina neurotecnología EEG, audio adaptativo, aromaterapia inteligente y apagado automático en un solo dispositivo ergonómico y ultra-ligero.</p>
    <div class="features-grid" style="margin-top:36px;">
      <div class="feature-item">
        <div class="feature-icon">🧠</div>
        <div>
          <h3 class="card-title" style="font-size:1rem;">Biosensores EEG</h3>
          <p class="body" style="font-size:.82rem;">Lectura en tiempo real de ondas cerebrales para detectar tu estado neurológico preciso.</p>
        </div>
      </div>
      <div class="feature-item">
        <div class="feature-icon">🎵</div>
        <div>
          <h3 class="card-title" style="font-size:1rem;">Audio personalizado</h3>
          <p class="body" style="font-size:.82rem;">Frecuencias binaurales y sonidos de calma adaptados a tu perfil de sueño único.</p>
        </div>
      </div>
      <div class="feature-item">
        <div class="feature-icon">🌿</div>
        <div>
          <h3 class="card-title" style="font-size:1rem;">Aromaterapia integrada</h3>
          <p class="body" style="font-size:.82rem;">Microdifusión de lavanda y eucalipto con liberación cronometrada y controlada.</p>
        </div>
      </div>
      <div class="feature-item">
        <div class="feature-icon">⚡</div>
        <div>
          <h3 class="card-title" style="font-size:1rem;">Apagado automático</h3>
          <p class="body" style="font-size:.82rem;">El dispositivo detecta el momento exacto en que concilias el sueño y se apaga solo.</p>
        </div>
      </div>
      <div class="feature-item">
        <div class="feature-icon">📱</div>
        <div>
          <h3 class="card-title" style="font-size:1rem;">App AURA (iOS/Android)</h3>
          <p class="body" style="font-size:.82rem;">Dashboard de sueño, historial neurológico y recomendaciones personalizadas con IA.</p>
        </div>
      </div>
      <div class="feature-item">
        <div class="feature-icon">🌙</div>
        <div>
          <h3 class="card-title" style="font-size:1rem;">Diseño ergonómico</h3>
          <p class="body" style="font-size:.82rem;">Ultra-ligera (menos de 180g), memoria de forma, materiales hipoalergénicos certificados.</p>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with _prod_col_right:
    st.markdown("""
    <div style="background:linear-gradient(135deg,#E8F0E9,#D0E4D2);border-radius:40px;padding:60px;text-align:center;box-shadow:0 40px 80px rgba(122,158,126,.2);margin-top:20px;">
      <div style="font-size:8rem;line-height:1;">🌙</div>
      <div style="font-family:'Playfair Display',serif;font-size:1.4rem;font-weight:700;color:#2C2C2C;margin-top:24px;">Somnia Mask G1</div>
      <div style="font-size:.85rem;color:#7A9E7E;margin-top:6px;font-weight:500;">by AURA</div>
      <div style="display:flex;gap:10px;justify-content:center;margin-top:28px;flex-wrap:wrap;">
        <span style="background:#fff;border-radius:100px;padding:6px 16px;font-size:.75rem;font-weight:500;color:#555;box-shadow:0 2px 8px rgba(0,0,0,.06);">EEG activo</span>
        <span style="background:#fff;border-radius:100px;padding:6px 16px;font-size:.75rem;font-weight:500;color:#555;box-shadow:0 2px 8px rgba(0,0,0,.06);">Audio binaural</span>
        <span style="background:#fff;border-radius:100px;padding:6px 16px;font-size:.75rem;font-weight:500;color:#555;box-shadow:0 2px 8px rgba(0,0,0,.06);">Aromaterapia</span>
        <span style="background:#2C2C2C;border-radius:100px;padding:6px 16px;font-size:.75rem;font-weight:500;color:#9BC49E;">Apagado auto</span>
      </div>
    </div>
    <div style="background:#fff;border-radius:16px;padding:20px 24px;box-shadow:0 8px 32px rgba(0,0,0,.1);margin-top:16px;">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <div>
          <div style="font-size:.75rem;color:#999;">Precio de lanzamiento desde</div>
          <div style="font-family:'Playfair Display',serif;font-size:1.8rem;font-weight:700;color:#2C2C2C;">$349 USD</div>
        </div>
        <button data-scroll-to="preregistro" class="btn-primary" style="font-size:.82rem;padding:12px 24px;">Pre-reservar</button>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 4 — CÓMO FUNCIONA
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<section class="section" id="como-funciona">
  <div style="text-align:center; max-width:600px; margin:0 auto;">
    <span class="eyebrow">Proceso</span>
    <h2 class="section-title">Cuatro pasos hacia el sueño perfecto</h2>
    <p class="lead" style="margin:0 auto;">Tecnología invisible que trabaja mientras tú descansas.</p>
  </div>

  <div class="steps-container">
    <div class="step">
      <div class="step-num">😌</div>
      <div class="step-label">Paso 01</div>
      <h3 class="card-title">Te colocas la máscara</h3>
      <p class="body">La máscara ergonómica se ajusta con memoria de forma. Ultra-ligera, silenciosa y lista en segundos.</p>
    </div>
    <div class="step">
      <div class="step-num">🧠</div>
      <div class="step-label">Paso 02</div>
      <h3 class="card-title">EEG detecta tu estado</h3>
      <p class="body">Los biosensores leen tus ondas cerebrales en tiempo real y determinan tu nivel de activación neurológica.</p>
    </div>
    <div class="step">
      <div class="step-num">🌿</div>
      <div class="step-label">Paso 03</div>
      <h3 class="card-title">Audio y aromas actúan</h3>
      <p class="body">El sistema adapta frecuencias binaurales y la difusión aromática para llevarte suavemente al estado de sueño.</p>
    </div>
    <div class="step">
      <div class="step-num">✨</div>
      <div class="step-label">Paso 04</div>
      <h3 class="card-title">Se apaga solo</h3>
      <p class="body">Al detectar que cruzaste al sueño profundo, el dispositivo se desactiva automáticamente. Sin interrupciones.</p>
    </div>
  </div>

  <div style="margin-top:80px; background: linear-gradient(135deg, #1E1E1E, #2C2C2C); border-radius:28px; padding:56px; display:grid; grid-template-columns:1fr 1fr; gap:60px; align-items:center;">
    <div>
      <span class="eyebrow eyebrow-light">App AURA</span>
      <h3 class="card-title" style="font-size:1.8rem; color:#F5F0E8; font-family:'Playfair Display',serif;">Tu centro de control del sueño</h3>
      <p class="body" style="color:#aaa; margin-top:12px;">Disponible para iOS y Android. Sincronización automática con tu máscara vía Bluetooth 5.0.</p>
      <ul style="list-style:none; padding:0; margin:24px 0 0;">
        <li style="padding:10px 0; border-bottom:1px solid #333; color:#ccc; font-size:.88rem; display:flex; gap:12px;"><span style="color:#7A9E7E; font-weight:700;">✓</span> Dashboard de arquitectura del sueño</li>
        <li style="padding:10px 0; border-bottom:1px solid #333; color:#ccc; font-size:.88rem; display:flex; gap:12px;"><span style="color:#7A9E7E; font-weight:700;">✓</span> Historial neurológico y tendencias</li>
        <li style="padding:10px 0; border-bottom:1px solid #333; color:#ccc; font-size:.88rem; display:flex; gap:12px;"><span style="color:#7A9E7E; font-weight:700;">✓</span> Recomendaciones personalizadas con IA</li>
        <li style="padding:10px 0; color:#ccc; font-size:.88rem; display:flex; gap:12px;"><span style="color:#7A9E7E; font-weight:700;">✓</span> Perfiles de aroma y audio configurables</li>
      </ul>
    </div>
    <div style="background:#1a1a1a; border-radius:24px; padding:32px; border:1px solid #333;">
      <div style="display:flex; align-items:center; gap:12px; margin-bottom:24px;">
        <div style="width:36px; height:36px; background:linear-gradient(135deg,#7A9E7E,#5A8A5E); border-radius:10px; display:flex; align-items:center; justify-content:center; font-size:.9rem; font-weight:700; color:#fff; font-family:'Playfair Display',serif;">A</div>
        <div>
          <div style="font-weight:600; font-size:.88rem; color:#fff;">App AURA</div>
          <div style="font-size:.72rem; color:#666;">Esta noche · 22:34</div>
        </div>
      </div>
      <div style="background:#222; border-radius:16px; padding:20px; margin-bottom:16px;">
        <div style="font-size:.72rem; color:#666; margin-bottom:6px;">Calidad del sueño</div>
        <div style="font-family:'Playfair Display',serif; font-size:2.4rem; font-weight:700; color:#9BC49E;">94<span style="font-size:1rem; color:#7A9E7E;">/100</span></div>
        <div style="height:4px; background:#333; border-radius:100px; margin-top:10px;"><div style="height:100%; width:94%; background:linear-gradient(90deg,#7A9E7E,#9BC49E); border-radius:100px;"></div></div>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px;">
        <div style="background:#222; border-radius:12px; padding:14px; text-align:center;">
          <div style="font-size:.65rem; color:#555; margin-bottom:4px;">REM</div>
          <div style="font-size:1.1rem; font-weight:700; color:#A89BC9;">2.1h</div>
        </div>
        <div style="background:#222; border-radius:12px; padding:14px; text-align:center;">
          <div style="font-size:.65rem; color:#555; margin-bottom:4px;">Profundo</div>
          <div style="font-size:1.1rem; font-weight:700; color:#7B9FBF;">1.8h</div>
        </div>
        <div style="background:#222; border-radius:12px; padding:14px; text-align:center;">
          <div style="font-size:.65rem; color:#555; margin-bottom:4px;">Latencia</div>
          <div style="font-size:1.1rem; font-weight:700; color:#9BC49E;">8m</div>
        </div>
      </div>
    </div>
  </div>
</section>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 5 — COMPARATIVA
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<section class="section section-alt" id="competencia">
  <div style="text-align:center; max-width:600px; margin:0 auto 0;">
    <span class="eyebrow">Diferenciación</span>
    <h2 class="section-title">El único que lo hace todo</h2>
    <p class="lead" style="margin:0 auto;">Comparado con los líderes actuales del mercado, AURA es la única solución que integra todas las dimensiones del sueño en un solo dispositivo.</p>
  </div>

  <table class="compare-table">
    <thead>
      <tr>
        <th>Característica</th>
        <th class="aura-col">🌙 AURA G1</th>
        <th>Oura Ring<br><small style="font-weight:400;opacity:.7;">$349</small></th>
        <th>Muse S<br><small style="font-weight:400;opacity:.7;">$399</small></th>
        <th>Kokoon<br><small style="font-weight:400;opacity:.7;">$229</small></th>
        <th>WHOOP 5.0<br><small style="font-weight:400;opacity:.7;">$239</small></th>
        <th>Bia Sleep<br><small style="font-weight:400;opacity:.7;">$269</small></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Biosensores EEG</td>
        <td class="aura-col"><span class="check">✓</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
      </tr>
      <tr>
        <td>Audio personalizado / binaural</td>
        <td class="aura-col"><span class="check">✓</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
      </tr>
      <tr>
        <td>Aromaterapia integrada</td>
        <td class="aura-col"><span class="check">✓</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
      </tr>
      <tr>
        <td>Apagado automático al dormir</td>
        <td class="aura-col"><span class="check">✓</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="cross">✗</span></td>
        <td><span class="cross">✗</span></td>
      </tr>
      <tr>
        <td>App con IA y recomendaciones</td>
        <td class="aura-col"><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
      </tr>
      <tr>
        <td>Monitoreo de sueño</td>
        <td class="aura-col"><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
        <td><span class="check">✓</span></td>
      </tr>
      <tr>
        <td style="font-weight:700; color:#2C2C2C; font-family:'Playfair Display',serif;">Precio de lanzamiento</td>
        <td class="aura-col" style="font-weight:700; color:#2C2C2C;">$349–$449</td>
        <td>$349</td>
        <td>$399</td>
        <td>$229</td>
        <td>$239</td>
        <td>$269</td>
      </tr>
    </tbody>
  </table>

  <div style="text-align:center; margin-top:40px; padding:28px; background:#fff; border-radius:16px; border:1px solid #EAE7E0; max-width:700px; margin-left:auto; margin-right:auto;">
    <p style="font-family:'Playfair Display',serif; font-size:1.2rem; color:#2C2C2C; margin:0;">AURA es el <strong>único dispositivo en el mercado</strong> que combina las 4 dimensiones del sueño: <span style="color:#7A9E7E;">EEG + audio + aromaterapia + apagado automático.</span></p>
  </div>
</section>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 6 — MERCADO
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div id="mercado" class="section">', unsafe_allow_html=True)
st.markdown("""
  <div style="text-align:center; max-width:600px; margin:0 auto 60px;">
    <span class="eyebrow">Oportunidad de mercado</span>
    <h2 class="section-title">¿Por qué ahora?</h2>
    <p class="lead" style="margin:0 auto;">El mercado global de tecnología del sueño está en un punto de inflexión. La confluencia de demanda, tecnología disponible y conciencia de bienestar crea la ventana perfecta.</p>
  </div>
""", unsafe_allow_html=True)

_mkt_left, _mkt_right = st.columns([1, 1], gap="large")

with _mkt_left:
    st.markdown("""
    <div style="margin-bottom:32px;">
      <div style="display:flex;align-items:baseline;gap:12px;margin-bottom:8px;">
        <span style="font-family:'Playfair Display',serif;font-size:3.2rem;font-weight:700;color:#2C2C2C;">$26.98B</span>
        <span style="font-size:.85rem;color:#7A9E7E;font-weight:600;">2025</span>
      </div>
      <p class="body">Valoración actual del mercado global de sleep tech.</p>
    </div>
    <div style="height:2px;background:linear-gradient(90deg,#7A9E7E,#C8DCC8);border-radius:100px;margin:24px 0;"></div>
    <div style="margin-bottom:32px;">
      <div style="display:flex;align-items:baseline;gap:12px;margin-bottom:8px;">
        <span style="font-family:'Playfair Display',serif;font-size:3.2rem;font-weight:700;color:#7A9E7E;">$113–134B</span>
        <span style="font-size:.85rem;color:#7A9E7E;font-weight:600;">2034</span>
      </div>
      <p class="body">Proyección a 2034 con CAGR del 15.5–18.5%. El mayor boom de la industria wellness.</p>
    </div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:40px;">
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:700;color:#2C2C2C;">74%</div>
        <p class="body" style="font-size:.82rem;margin-top:6px;">Consumidores prefieren tech con funciones de salud integradas.</p>
      </div>
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:700;color:#2C2C2C;">15.5%</div>
        <p class="body" style="font-size:.82rem;margin-top:6px;">CAGR mínimo proyectado para el sector hasta 2034.</p>
      </div>
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:700;color:#2C2C2C;">Gen Z</div>
        <p class="body" style="font-size:.82rem;margin-top:6px;">La generación con mayor conciencia sobre salud del sueño.</p>
      </div>
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:700;color:#2C2C2C;">LATAM</div>
        <p class="body" style="font-size:.82rem;margin-top:6px;">Mercado emergente con adopción tecnológica acelerada.</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

with _mkt_right:
    st.markdown("""
    <div class="market-visual">
      <div style="font-size:.75rem;letter-spacing:3px;text-transform:uppercase;color:#7A9E7E;margin-bottom:8px;font-weight:600;">Mercado sleep tech</div>
      <div class="market-big">$26.98B</div>
      <div class="market-sub">Valor actual · 2025</div>
      <div class="market-arrow">↓</div>
      <div style="font-size:.7rem;color:#7A9E7E;letter-spacing:2px;margin-bottom:8px;font-weight:600;">CAGR 15.5–18.5% · 9 años</div>
      <div class="market-big-2">$113–134B</div>
      <div style="font-size:.82rem;color:#aaa;margin-top:4px;">Proyección 2034</div>
    </div>
    <div style="margin-top:24px;background:#F2EFE9;border-radius:20px;padding:32px;">
      <div style="font-size:.75rem;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#7A9E7E;margin-bottom:16px;">Factores de impulso</div>
      <ul style="list-style:none;padding:0;margin:0;">
        <li style="padding:10px 0;border-bottom:1px solid #E0DDD6;font-size:.88rem;color:#555;display:flex;gap:12px;align-items:flex-start;"><span>🌐</span>Pandemia post-COVID: explosión de demanda de bienestar digital</li>
        <li style="padding:10px 0;border-bottom:1px solid #E0DDD6;font-size:.88rem;color:#555;display:flex;gap:12px;align-items:flex-start;"><span>📱</span>Madurez de IA embebida en dispositivos de consumo masivo</li>
        <li style="padding:10px 0;border-bottom:1px solid #E0DDD6;font-size:.88rem;color:#555;display:flex;gap:12px;align-items:flex-start;"><span>💼</span>Empresas invirtiendo en bienestar laboral por ROI demostrado</li>
        <li style="padding:10px 0;font-size:.88rem;color:#555;display:flex;gap:12px;align-items:flex-start;"><span>🇲🇽</span>LATAM: mercado con alta adopción tech y menor competencia directa</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 7 — PRECIOS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div id="precios" class="section section-alt">', unsafe_allow_html=True)
st.markdown("""
  <div style="text-align:center; max-width:600px; margin:0 auto 40px;">
    <span class="eyebrow">Precios</span>
    <h2 class="section-title">Invierte en tu recuperación</h2>
    <p class="lead" style="margin:0 auto;">Dos opciones para empezar. Un solo objetivo: dormir como nunca.</p>
  </div>
""", unsafe_allow_html=True)

_p1, _p2, _p3 = st.columns([1, 1, 1], gap="medium")

with _p1:
    st.markdown("")  # spacer

with _p2:
    _pc1, _pc2 = st.columns([1, 1], gap="medium")
    with _pc1:
        st.markdown("""
        <div class="price-card">
          <div style="font-size:.8rem;font-weight:600;letter-spacing:1px;text-transform:uppercase;color:#999;margin-bottom:8px;">Somnia Mask G1</div>
          <div style="font-family:'Playfair Display',serif;font-size:1.4rem;font-weight:700;color:#2C2C2C;">Dispositivo base</div>
          <div class="price-num">$349</div>
          <div class="price-period">USD · precio de lanzamiento</div>
          <ul class="price-features">
            <li>Máscara ergonómica G1</li>
            <li>Biosensores EEG integrados</li>
            <li>Sistema de audio binaural</li>
            <li>Aromaterapia (lavanda + eucalipto)</li>
            <li>Apagado automático inteligente</li>
            <li>App AURA gratuita (básica)</li>
            <li>Garantía 12 meses</li>
          </ul>
          <button data-scroll-to="preregistro" class="btn-outline" style="display:block;text-align:center;margin-top:28px;">Pre-registrarme</button>
        </div>
        """, unsafe_allow_html=True)
    with _pc2:
        st.markdown("""
        <div class="price-card featured">
          <div class="price-badge">⭐ Más popular</div>
          <div style="font-size:.8rem;font-weight:600;letter-spacing:1px;text-transform:uppercase;color:#7A9E7E;margin-bottom:8px;">AURA Pioneer</div>
          <div style="font-family:'Playfair Display',serif;font-size:1.4rem;font-weight:700;color:#F5F0E8;">Dispositivo + Membresía</div>
          <div class="price-num">$449</div>
          <div style="font-size:.82rem;color:#888;">USD · + $8.99/mes membresía</div>
          <ul class="price-features">
            <li>Todo lo del plan base</li>
            <li>Acceso anticipado (Pioneer)</li>
            <li>Descuento exclusivo 20% en preventa</li>
            <li>App AURA Premium (IA avanzada)</li>
            <li>Análisis neurológico profundo</li>
            <li>Soporte prioritario 24/7</li>
            <li>Garantía extendida 24 meses</li>
            <li>Comunidad privada Pioneer</li>
          </ul>
          <button data-scroll-to="preregistro" class="btn-light" style="display:block;text-align:center;margin-top:28px;">Quiero ser Pioneer</button>
        </div>
        """, unsafe_allow_html=True)

with _p3:
    st.markdown("")  # spacer

# Banner Pioneer (ancho completo)
_ban1, _ban2, _ban3 = st.columns([1, 6, 1])
with _ban2:
    st.markdown("""
    <div style="margin-top:32px;background:#fff;border-radius:20px;padding:32px 40px;border:1px solid #EAE7E0;display:flex;gap:24px;align-items:center;">
      <div style="font-size:2.5rem;flex-shrink:0;">🏆</div>
      <div>
        <div style="font-family:'Playfair Display',serif;font-size:1.2rem;font-weight:700;color:#2C2C2C;margin-bottom:6px;">Programa Pioneer — Primeros 500 compradores</div>
        <p class="body">Los primeros 500 usuarios que se pre-registren obtienen: <strong>20% de descuento en el precio final</strong>, acceso al dispositivo antes que nadie, nombre en los créditos de la app, y acceso vitalicio al tier de membresía durante el primer año.</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 8 — NOSOTROS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div id="nosotros" class="section">', unsafe_allow_html=True)

_nos_left, _nos_right = st.columns([1, 1], gap="large")

with _nos_left:
    st.markdown("""
    <span class="eyebrow">La empresa</span>
    <h2 class="section-title">Somnia Neuro-Tech S.A.</h2>
    <p class="lead">Somos una startup de neurotecnología con sede en <strong>Cancún, México</strong>. Fundada por 5 socios apasionados por la intersección de la neurociencia, el diseño y la tecnología de bienestar.</p>
    <p class="body" style="margin-top:20px;">Constituida como Sociedad Anónima, nuestra misión es <strong>democratizar el descanso inteligente</strong>: hacer que la tecnología de sueño de nivel clínico sea accesible para el profesionista moderno, no solo para laboratorios de investigación.</p>
    <div style="margin-top:36px;display:grid;grid-template-columns:1fr 1fr;gap:20px;">
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-size:1.5rem;margin-bottom:8px;">📍</div>
        <div style="font-weight:600;font-size:.88rem;color:#2C2C2C;">Sede</div>
        <div class="body" style="font-size:.82rem;">Cancún, Quintana Roo, México</div>
      </div>
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-size:1.5rem;margin-bottom:8px;">⚖️</div>
        <div style="font-weight:600;font-size:.88rem;color:#2C2C2C;">Figura legal</div>
        <div class="body" style="font-size:.82rem;">Sociedad Anónima (S.A.)</div>
      </div>
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-size:1.5rem;margin-bottom:8px;">👥</div>
        <div style="font-weight:600;font-size:.88rem;color:#2C2C2C;">Socios fundadores</div>
        <div class="body" style="font-size:.82rem;">5 socios fundadores</div>
      </div>
      <div style="background:#F2EFE9;border-radius:16px;padding:24px;">
        <div style="font-size:1.5rem;margin-bottom:8px;">🎯</div>
        <div style="font-weight:600;font-size:.88rem;color:#2C2C2C;">Misión</div>
        <div class="body" style="font-size:.82rem;">Democratizar el descanso inteligente</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with _nos_right:
    st.markdown("""
    <div style="font-size:.75rem;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#999;margin-bottom:24px;">Equipo fundador</div>
    <div class="team-grid" style="grid-template-columns:1fr 1fr 1fr;">
      <div class="team-card">
        <div class="team-avatar">CEO</div>
        <div class="team-name">David M.</div>
        <div class="team-role">CEO &amp; Co-Founder</div>
      </div>
      <div class="team-card">
        <div class="team-avatar">CTO</div>
        <div class="team-name">Neuro Engineer</div>
        <div class="team-role">CTO &amp; Co-Founder</div>
      </div>
      <div class="team-card">
        <div class="team-avatar">CPO</div>
        <div class="team-name">Product Lead</div>
        <div class="team-role">CPO &amp; Co-Founder</div>
      </div>
      <div class="team-card">
        <div class="team-avatar">CMO</div>
        <div class="team-name">Growth Lead</div>
        <div class="team-role">CMO &amp; Co-Founder</div>
      </div>
      <div class="team-card">
        <div class="team-avatar">CFO</div>
        <div class="team-name">Finance Lead</div>
        <div class="team-role">CFO &amp; Co-Founder</div>
      </div>
    </div>
    <div style="background:linear-gradient(135deg,#E8F0E9,#D4E4D6);border-radius:20px;padding:32px;margin-top:24px;">
      <div style="font-family:'Playfair Display',serif;font-size:1.15rem;font-style:italic;color:#2C2C2C;line-height:1.6;">"Creemos que el sueño no es un lujo. Es el activo más valioso de un ser humano productivo. AURA nació para protegerlo."</div>
      <div style="font-size:.8rem;color:#7A9E7E;font-weight:600;margin-top:12px;">— Equipo fundador, Somnia Neuro-Tech S.A.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# 9 — CONTACTO / CTA
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<section class="section" id="preregistro" style="background: linear-gradient(135deg, #FAFAF7, #F0EDE8);">
  <div class="contact-container">
    <span class="eyebrow">Pre-registro</span>
    <h2 class="section-title">Sé el primero en experimentar AURA</h2>
    <p class="lead" style="margin:0 auto 0;">Únete a los primeros 500 Pioneer y asegura tu descuento exclusivo. <br>El sueño de calidad no debería ser un privilegio.</p>
  </div>
</section>
""", unsafe_allow_html=True)

# ── Streamlit form ────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("""
    <div class="form-wrapper">
      <div style="text-align:center; margin-bottom:28px;">
        <div style="width:56px; height:56px; background:linear-gradient(135deg,#E8F0E9,#D0E4D2); border-radius:16px; display:inline-flex; align-items:center; justify-content:center; font-size:1.6rem; margin-bottom:12px;">🌙</div>
        <div style="font-family:'Playfair Display',serif; font-size:1.3rem; font-weight:700; color:#2C2C2C;">Lista de espera Pioneer</div>
        <div style="font-size:.82rem; color:#999; margin-top:4px;">Ya <strong style="color:#7A9E7E;">342 personas</strong> se han unido · Solo quedan <strong style="color:#C97B7B;">158 lugares Pioneer</strong></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    with st.form("waitlist_form", clear_on_submit=True):
        st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

        col_a, col_b = st.columns(2)
        with col_a:
            nombre = st.text_input("Nombre", placeholder="Tu nombre")
        with col_b:
            apellido = st.text_input("Apellido", placeholder="Tu apellido")

        email = st.text_input("Correo electrónico", placeholder="tu@email.com")

        pais_options = ["México", "Estados Unidos", "España", "Argentina", "Colombia", "Chile", "Otro"]
        pais = st.selectbox("País", pais_options)

        perfil_options = [
            "Profesionista con estrés laboral",
            "Emprendedor / Startup",
            "Ejecutivo / Manager",
            "Estudiante universitario",
            "Atleta / Deportista",
            "Otro"
        ]
        perfil = st.selectbox("¿Cuál describe mejor tu situación?", perfil_options)

        interes = st.multiselect(
            "¿Qué te interesa más de AURA?",
            ["EEG / Monitoreo neurológico", "Audio binaural", "Aromaterapia", "App y datos de sueño", "Programa Pioneer (descuento)"],
            default=["App y datos de sueño"]
        )

        acepto = st.checkbox("Acepto recibir actualizaciones sobre AURA y el lanzamiento de Somnia Mask G1")

        submitted = st.form_submit_button(
            "✨ Unirme al programa Pioneer",
            use_container_width=True,
        )

        if submitted:
            if not nombre or not email:
                st.error("Por favor completa tu nombre y correo electrónico.")
            elif not acepto:
                st.warning("Necesitas aceptar recibir actualizaciones para continuar.")
            else:
                st.success(f"¡Bienvenido/a, {nombre}! 🌙 Ya eres parte del programa Pioneer. Revisa tu correo {email} para confirmar tu lugar.")
                st.balloons()

# ── Cierre aspiracional ───────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#1E1E1E,#2C2C2C); padding:80px; text-align:center; margin-top:0;">
  <div style="font-family:'Playfair Display',serif; font-size:clamp(1.8rem,4vw,3rem); color:#F5F0E8; font-weight:700; max-width:700px; margin:0 auto; line-height:1.3;">
    "El sueño no es el final del día.<br><em style="color:#9BC49E;">Es el inicio de tu mejor versión."</em>
  </div>
  <div style="font-size:.85rem; color:#666; margin-top:24px; letter-spacing:2px;">— AURA · Somnia Neuro-Tech S.A.</div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<footer class="footer">
  <div class="footer-grid">
    <div>
      <div class="footer-logo">AURA</div>
      <p class="footer-desc">Somnia Neuro-Tech S.A. — Startup de neurotecnología del sueño con sede en Cancún, México. Democratizando el descanso inteligente.</p>
      <div style="margin-top:20px; display:flex; gap:10px;">
        <div class="social-btn">𝕏</div>
        <div class="social-btn">in</div>
        <div class="social-btn">📷</div>
        <div class="social-btn">▶</div>
      </div>
    </div>
    <div>
      <div class="footer-heading">Producto</div>
      <ul class="footer-links">
        <li><button data-scroll-to="producto">Somnia Mask G1</button></li>
        <li><button data-scroll-to="como-funciona">Cómo funciona</button></li>
        <li><button data-scroll-to="competencia">Comparativa</button></li>
        <li><button data-scroll-to="precios">Precios</button></li>
      </ul>
    </div>
    <div>
      <div class="footer-heading">Empresa</div>
      <ul class="footer-links">
        <li><button data-scroll-to="nosotros">Nosotros</button></li>
        <li><button data-scroll-to="mercado">Mercado</button></li>
        <li><a href="#">Blog</a></li>
        <li><a href="#">Prensa</a></li>
      </ul>
    </div>
    <div>
      <div class="footer-heading">Contacto</div>
      <ul class="footer-links">
        <li><button data-scroll-to="preregistro">Lista de espera</button></li>
        <li><a href="#">hola@somniatech.mx</a></li>
        <li><a href="#">Cancún, México</a></li>
        <li><a href="#">Política de privacidad</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="footer-copy">© 2025 Somnia Neuro-Tech S.A. Todos los derechos reservados.</div>
    <div class="footer-copy" style="color:#444;">Hecho en México 🇲🇽 · Cancún, Quintana Roo</div>
  </div>
</footer>
""", unsafe_allow_html=True)
