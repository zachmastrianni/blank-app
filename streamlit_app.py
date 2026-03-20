import streamlit as st

st.set_page_config(
    page_title="Ascendant Hospitality | Luxury Hotel & Resort Marketing",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Custom CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
<style>
/* ---------- global resets ---------- */
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&family=Inter:wght@300;400;500;600&display=swap');

:root {
    --gold: #C9A84C;
    --gold-light: #E0C97F;
    --dark: #0A0A0A;
    --dark-card: #141414;
    --dark-border: #2A2A2A;
    --cream: #F5F0E8;
    --text-light: #B0ACA4;
}

[data-testid="stAppViewContainer"] {
    background-color: var(--dark);
}
[data-testid="stHeader"] {
    background-color: transparent;
}
[data-testid="stSidebar"] {
    display: none;
}
section[data-testid="stMainBlockContainer"] {
    padding-top: 0 !important;
    max-width: 1200px;
}
h1, h2, h3, h4, h5, h6 {
    font-family: 'Cormorant Garamond', serif !important;
    color: var(--cream) !important;
}
p, li, span, div, a, label {
    font-family: 'Inter', sans-serif !important;
}
hr {
    border-color: var(--dark-border) !important;
}
[data-testid="stMarkdownContainer"] p {
    color: var(--text-light);
}

/* ---------- hero ---------- */
.hero-wrapper {
    text-align: center;
    padding: 80px 20px 60px;
}
.hero-tagline {
    font-family: 'Inter', sans-serif;
    font-weight: 500;
    font-size: 0.85rem;
    letter-spacing: 5px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 20px;
}
.hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-weight: 300;
    font-size: 3.8rem;
    line-height: 1.15;
    color: var(--cream);
    margin-bottom: 24px;
}
.hero-title em {
    font-style: italic;
    color: var(--gold);
}
.hero-subtitle {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    font-size: 1.1rem;
    color: var(--text-light);
    max-width: 640px;
    margin: 0 auto 40px;
    line-height: 1.7;
}
.hero-btn {
    display: inline-block;
    padding: 16px 48px;
    font-family: 'Inter', sans-serif;
    font-weight: 500;
    font-size: 0.85rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: var(--dark);
    background: linear-gradient(135deg, var(--gold), var(--gold-light));
    text-decoration: none;
    transition: all 0.3s ease;
    border: none;
}
.hero-btn:hover {
    filter: brightness(1.1);
    transform: translateY(-2px);
    color: var(--dark);
}

/* ---------- section ---------- */
.section-label {
    font-family: 'Inter', sans-serif;
    font-weight: 500;
    font-size: 0.75rem;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 12px;
}
.section-heading {
    font-family: 'Cormorant Garamond', serif;
    font-weight: 400;
    font-size: 2.6rem;
    color: var(--cream);
    line-height: 1.2;
    margin-bottom: 18px;
}
.section-body {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    font-size: 1rem;
    line-height: 1.75;
    color: var(--text-light);
    max-width: 580px;
}

/* ---------- cards ---------- */
.service-card {
    background: var(--dark-card);
    border: 1px solid var(--dark-border);
    padding: 40px 30px;
    height: 100%;
    transition: all 0.3s ease;
}
.service-card:hover {
    border-color: var(--gold);
    transform: translateY(-4px);
}
.card-icon {
    font-size: 2rem;
    margin-bottom: 18px;
    display: block;
    color: var(--gold);
}
.card-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.5rem;
    font-weight: 600;
    color: var(--cream);
    margin-bottom: 12px;
}
.card-text {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    font-size: 0.92rem;
    line-height: 1.7;
    color: var(--text-light);
}

/* ---------- stat counter ---------- */
.stat-block {
    text-align: center;
    padding: 30px 10px;
}
.stat-number {
    font-family: 'Cormorant Garamond', serif;
    font-size: 3.2rem;
    font-weight: 600;
    color: var(--gold);
    line-height: 1;
    margin-bottom: 8px;
}
.stat-label {
    font-family: 'Inter', sans-serif;
    font-weight: 400;
    font-size: 0.8rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--text-light);
}

/* ---------- testimonial ---------- */
.testimonial-card {
    background: var(--dark-card);
    border: 1px solid var(--dark-border);
    padding: 40px 36px;
    position: relative;
}
.testimonial-quote {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.35rem;
    font-style: italic;
    color: var(--cream);
    line-height: 1.6;
    margin-bottom: 24px;
}
.testimonial-author {
    font-family: 'Inter', sans-serif;
    font-weight: 500;
    font-size: 0.9rem;
    color: var(--cream);
}
.testimonial-role {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    font-size: 0.8rem;
    color: var(--text-light);
}

/* ---------- brand strip ---------- */
.brand-strip {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 60px;
    flex-wrap: wrap;
    padding: 20px 0;
}
.brand-name {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.4rem;
    font-weight: 600;
    color: var(--dark-border);
    letter-spacing: 3px;
    text-transform: uppercase;
    transition: color 0.3s ease;
}
.brand-name:hover {
    color: var(--gold);
}

/* ---------- process ---------- */
.process-step {
    padding: 28px 24px;
    border-left: 2px solid var(--dark-border);
    transition: border-color 0.3s ease;
}
.process-step:hover {
    border-left-color: var(--gold);
}
.process-number {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.6rem;
    font-weight: 600;
    color: var(--gold);
    margin-bottom: 8px;
}
.process-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.3rem;
    font-weight: 600;
    color: var(--cream);
    margin-bottom: 8px;
}
.process-text {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    font-size: 0.88rem;
    line-height: 1.7;
    color: var(--text-light);
}

/* ---------- CTA ---------- */
.cta-section {
    text-align: center;
    padding: 80px 20px;
    background: linear-gradient(180deg, transparent, rgba(201,168,76,0.04), transparent);
}
.cta-heading {
    font-family: 'Cormorant Garamond', serif;
    font-weight: 300;
    font-size: 2.8rem;
    color: var(--cream);
    margin-bottom: 16px;
}
.cta-sub {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    font-size: 1rem;
    color: var(--text-light);
    margin-bottom: 36px;
    max-width: 500px;
    margin-left: auto;
    margin-right: auto;
    line-height: 1.7;
}

/* ---------- footer ---------- */
.footer {
    text-align: center;
    padding: 40px 20px;
    border-top: 1px solid var(--dark-border);
    margin-top: 40px;
}
.footer p {
    font-family: 'Inter', sans-serif;
    font-weight: 300;
    font-size: 0.8rem;
    color: var(--text-light);
    letter-spacing: 1px;
}

/* ---------- divider ---------- */
.gold-divider {
    width: 60px;
    height: 1px;
    background: var(--gold);
    margin: 0 auto 30px;
}

/* hide streamlit branding */
#MainMenu, footer, header[data-testid="stHeader"] {visibility: hidden;}
div[data-testid="stDecoration"] {display: none;}
</style>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Hero
# ---------------------------------------------------------------------------
st.markdown(
    """
<div class="hero-wrapper">
    <div class="hero-tagline">Luxury Hospitality Marketing</div>
    <div class="hero-title">
        Where <em>Extraordinary</em> Brands<br>Meet Extraordinary Guests
    </div>
    <div class="hero-subtitle">
        We are the strategic marketing partner behind the world's most
        prestigious resorts and hotels — crafting narratives that inspire,
        campaigns that convert, and brands that endure.
    </div>
    <a href="#contact" class="hero-btn">Schedule a Consultation</a>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Trusted-by brand strip
# ---------------------------------------------------------------------------
st.markdown(
    """
<div style="padding: 30px 0 50px;">
    <div class="brand-strip">
        <span class="brand-name">The Ritz</span>
        <span class="brand-name">Aman</span>
        <span class="brand-name">Four Seasons</span>
        <span class="brand-name">Belmond</span>
        <span class="brand-name">Rosewood</span>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown("---")

# ---------------------------------------------------------------------------
# Stats
# ---------------------------------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
cols = st.columns(4)
stats = [
    ("$2.4B+", "Revenue Generated"),
    ("140+", "Luxury Properties"),
    ("38", "Countries"),
    ("12", "Years of Excellence"),
]
for col, (number, label) in zip(cols, stats):
    with col:
        st.markdown(
            f"""
        <div class="stat-block">
            <div class="stat-number">{number}</div>
            <div class="stat-label">{label}</div>
        </div>""",
            unsafe_allow_html=True,
        )

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------------------------------------------------------------
# About
# ---------------------------------------------------------------------------
st.markdown("<br><br>", unsafe_allow_html=True)
left, right = st.columns([1, 1], gap="large")
with left:
    st.markdown(
        """
    <div class="section-label">About Ascendant</div>
    <div class="section-heading">The Agency Behind the World's Most Coveted Destinations</div>
    """,
        unsafe_allow_html=True,
    )
with right:
    st.markdown(
        """
    <div class="section-body" style="padding-top:12px;">
        For over a decade, Ascendant Hospitality has partnered with the
        most distinguished hotels, resorts, and private retreats across
        six continents. We understand that luxury is not a price point —
        it is an experience, a feeling, a promise kept.<br><br>
        Our team of strategists, creatives, and data scientists craft
        marketing ecosystems that elevate your brand, fill your suites,
        and build lasting loyalty among the world's most discerning travelers.
    </div>
    """,
        unsafe_allow_html=True,
    )

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------------------------------------------------------------
# Services
# ---------------------------------------------------------------------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    """
<div style="text-align:center; margin-bottom:50px;">
    <div class="section-label">What We Do</div>
    <div class="section-heading">Services Crafted for Luxury</div>
    <div class="gold-divider" style="margin-top:18px;"></div>
</div>
""",
    unsafe_allow_html=True,
)

services = [
    (
        "◆",
        "Brand Strategy",
        "Define your positioning in the luxury landscape with brand architecture, visual identity, and messaging frameworks that resonate with affluent travelers.",
    ),
    (
        "◇",
        "Digital Campaigns",
        "Precision-targeted paid media across search, social, and programmatic channels — optimized for direct bookings and maximum RevPAR.",
    ),
    (
        "✦",
        "Content & Storytelling",
        "Cinematic video, editorial photography, and long-form narratives that transport prospective guests into the world of your property.",
    ),
    (
        "◈",
        "SEO & Web Experience",
        "Bespoke website design and search strategies that ensure your property is discovered by high-intent luxury travelers worldwide.",
    ),
    (
        "▣",
        "Social & Influence",
        "Curated influencer partnerships and social media management that build aspirational brand presence across Instagram, TikTok, and beyond.",
    ),
    (
        "◎",
        "Revenue Intelligence",
        "Advanced analytics, attribution modeling, and market intelligence that turn data into decisive competitive advantages.",
    ),
]

rows = [services[i : i + 3] for i in range(0, len(services), 3)]
for row in rows:
    cols = st.columns(3, gap="medium")
    for col, (icon, title, text) in zip(cols, row):
        with col:
            st.markdown(
                f"""
            <div class="service-card">
                <span class="card-icon">{icon}</span>
                <div class="card-title">{title}</div>
                <div class="card-text">{text}</div>
            </div>""",
                unsafe_allow_html=True,
            )
    st.markdown("<br>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------------------------------------------------------------
# Process
# ---------------------------------------------------------------------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    """
<div style="text-align:center; margin-bottom:50px;">
    <div class="section-label">Our Process</div>
    <div class="section-heading">From Vision to Visibility</div>
    <div class="gold-divider" style="margin-top:18px;"></div>
</div>
""",
    unsafe_allow_html=True,
)

steps = [
    (
        "01",
        "Discovery & Immersion",
        "We visit your property, interview leadership, audit competitors, and study your guest personas to build a strategic foundation.",
    ),
    (
        "02",
        "Strategy & Architecture",
        "A bespoke marketing blueprint covering positioning, channels, creative direction, and KPIs — presented for your alignment.",
    ),
    (
        "03",
        "Creative Execution",
        "Our in-house team produces world-class creative assets — from cinematic brand films to conversion-optimized landing pages.",
    ),
    (
        "04",
        "Launch & Optimize",
        "We deploy campaigns across channels, continuously test, learn, and refine to maximize returns and exceed targets.",
    ),
]

cols = st.columns(4, gap="medium")
for col, (num, title, text) in zip(cols, steps):
    with col:
        st.markdown(
            f"""
        <div class="process-step">
            <div class="process-number">{num}</div>
            <div class="process-title">{title}</div>
            <div class="process-text">{text}</div>
        </div>""",
            unsafe_allow_html=True,
        )

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------------------------------------------------------------
# Testimonials
# ---------------------------------------------------------------------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    """
<div style="text-align:center; margin-bottom:50px;">
    <div class="section-label">Client Voices</div>
    <div class="section-heading">Trusted by Visionary Hoteliers</div>
    <div class="gold-divider" style="margin-top:18px;"></div>
</div>
""",
    unsafe_allow_html=True,
)

testimonials = [
    (
        "Ascendant transformed how the world perceives our brand. Direct bookings rose 64% in the first year — they don't just market, they elevate.",
        "Isabelle Moreau",
        "VP Marketing, Côte d'Azur Grand Resort",
    ),
    (
        "Their understanding of the ultra-luxury traveler is unmatched. Every campaign felt like an extension of our guest experience.",
        "James Whitfield",
        "General Manager, Whitfield & Partners Collection",
    ),
    (
        "From strategy to execution, Ascendant operates with the precision and taste our brand demands. A true partner in every sense.",
        "Ananya Desai",
        "Chief Brand Officer, Satori Retreats",
    ),
]

cols = st.columns(3, gap="medium")
for col, (quote, author, role) in zip(cols, testimonials):
    with col:
        st.markdown(
            f"""
        <div class="testimonial-card">
            <div class="testimonial-quote">"{quote}"</div>
            <div class="testimonial-author">{author}</div>
            <div class="testimonial-role">{role}</div>
        </div>""",
            unsafe_allow_html=True,
        )

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------------------------------------------------------------
# CTA / Contact
# ---------------------------------------------------------------------------
st.markdown(
    """
<div class="cta-section" id="contact">
    <div class="section-label">Begin the Conversation</div>
    <div class="cta-heading">Your Brand Deserves Better</div>
    <div class="cta-sub">
        Let's discuss how Ascendant can craft a marketing strategy
        as exceptional as the experiences you offer.
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# Contact form
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    with st.form("contact_form"):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name")
        with c2:
            email = st.text_input("Email Address")
        c3, c4 = st.columns(2)
        with c3:
            property_name = st.text_input("Property / Brand Name")
        with c4:
            budget = st.selectbox(
                "Monthly Marketing Budget",
                [
                    "Select range",
                    "$25,000 – $50,000",
                    "$50,000 – $100,000",
                    "$100,000 – $250,000",
                    "$250,000+",
                ],
            )
        message = st.text_area("Tell us about your goals", height=120)
        submitted = st.form_submit_button("Request a Proposal")
        if submitted:
            if name and email:
                st.success(
                    "Thank you. Our team will be in touch within 24 hours."
                )
            else:
                st.warning("Please provide your name and email address.")

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown(
    """
<div class="footer">
    <p>ASCENDANT HOSPITALITY &nbsp;·&nbsp; NEW YORK &nbsp;·&nbsp; LONDON &nbsp;·&nbsp; DUBAI &nbsp;·&nbsp; SINGAPORE</p>
    <p style="margin-top:8px; font-size:0.7rem; color:#555;">
        &copy; 2026 Ascendant Hospitality Group. All rights reserved.
    </p>
</div>
""",
    unsafe_allow_html=True,
)
