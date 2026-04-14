import streamlit as st
import streamlit.components.v1 as components
import joblib
from phishing_detector import PhishingDetector

st.set_page_config(
    page_title="Hybrid AI Phishing Detector",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Invisible Iframe to inject JS to the parent window for the interactive background
cursor_tracking_bg = """
<script>
    const parentDoc = window.parent.document;
    
    if (!parentDoc.getElementById("interactive-bg")) {
        const canvas = parentDoc.createElement("canvas");
        canvas.id = "interactive-bg";
        canvas.style.position = "fixed";
        canvas.style.top = "0";
        canvas.style.left = "0";
        canvas.style.width = "100vw";
        canvas.style.height = "100vh";
        canvas.style.zIndex = "-1"; 
        canvas.style.pointerEvents = "none";
        parentDoc.body.prepend(canvas);
        
        const ctx = canvas.getContext('2d');
        let width, height;
        let particles = [];
        let mouse = { x: null, y: null, radius: 150 };
        
        parentDoc.addEventListener('mousemove', function(e) {
            mouse.x = e.clientX;
            mouse.y = e.clientY;
        });

        function resize() {
            width = canvas.width = parentDoc.body.clientWidth;
            height = canvas.height = parentDoc.body.clientHeight || window.parent.innerHeight;
        }
        
        parentDoc.defaultView.addEventListener('resize', resize);
        resize();

        class Particle {
            constructor() {
                this.x = Math.random() * width;
                this.y = Math.random() * height;
                this.size = Math.random() * 2 + 1;
                this.baseX = this.x;
                this.baseY = this.y;
                this.density = (Math.random() * 10) + 0.5;
                this.color = Math.random() > 0.5 ? 'rgba(139, 92, 246, 0.8)' : 'rgba(56, 187, 248, 0.8)';
            }
            draw() {
                ctx.fillStyle = this.color; 
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                ctx.closePath();
                ctx.fill();
            }
            update() {
                let dx = mouse.x - this.x;
                let dy = mouse.y - this.y;
                let distance = Math.sqrt(dx * dx + dy * dy);
                let forceDirectionX = dx / distance;
                let forceDirectionY = dy / distance;
                let maxDistance = mouse.radius;
                let force = (maxDistance - distance) / maxDistance;
                let directionX = forceDirectionX * force * this.density;
                let directionY = forceDirectionY * force * this.density;

                if (distance < mouse.radius) {
                    this.x += directionX;  this.y += directionY;
                } else {
                    if (this.x !== this.baseX) { this.x -= (this.x - this.baseX) / 50; }
                    if (this.y !== this.baseY) { this.y -= (this.y - this.baseY) / 50; }
                }
            }
        }

        function init() {
            particles = [];
            for (let i = 0; i < 200; i++) { particles.push(new Particle()); }
        }

        function animate() {
            ctx.clearRect(0, 0, width, height);
            let gradient = ctx.createLinearGradient(0, 0, width, height);
            gradient.addColorStop(0, '#020617'); // very dark slate/black
            gradient.addColorStop(0.5, '#0f172a'); // dark slate blue
            gradient.addColorStop(1, '#1e1b4b'); // deep violet/indigo
            ctx.fillStyle = gradient;
            ctx.fillRect(0, 0, width, height);
            
            for (let i = 0; i < particles.length; i++) {
                particles[i].draw();
                particles[i].update();
            }
            connect();
            requestAnimationFrame(animate);
        }

        function connect() {
            let opacityValue = 1;
            for (let a = 0; a < particles.length; a++) {
                for (let b = a; b < particles.length; b++) {
                    let distance = ((particles[a].x - particles[b].x) * (particles[a].x - particles[b].x)) + 
                                   ((particles[a].y - particles[b].y) * (particles[a].y - particles[b].y));
                    if (distance < (width/7) * (height/7)) {
                        opacityValue = 0.8 - (distance / 12000);
                        ctx.strokeStyle = 'rgba(129, 140, 248, ' + opacityValue + ')';
                        ctx.lineWidth = 1.5;
                        ctx.beginPath();
                        ctx.moveTo(particles[a].x, particles[a].y);
                        ctx.lineTo(particles[b].x, particles[b].y);
                        ctx.stroke();
                    }
                }
            }
        }
        init(); animate();
    }
</script>
"""
components.html(cursor_tracking_bg, height=0, width=0)

# Load Models
@st.cache_resource
def load_models():
    try:
        email_model = joblib.load('models/email_model.pkl')
        url_model = joblib.load('models/url_model.pkl')
        return PhishingDetector(email_model=email_model, url_model=url_model)
    except Exception as e:
        return None

detector = load_models()

# SVGs (Lucide Style Minimalist SVG Icons)
shield_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#60a5fa" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>'
mail_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#a78bfa" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path></svg>'
link_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#a78bfa" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg>'
book_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#c4b5fd" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"></path></svg>'
layers_svg = '<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#60a5fa" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle; margin-right: 8px;"><polygon points="12 2 2 7 12 12 22 7 12 2"></polygon><polyline points="2 17 12 22 22 17"></polyline><polyline points="2 12 12 17 22 12"></polyline></svg>'

# Global CSS for formatting, centering, and carousels
st.markdown("""
<style>
    /* TYPOGRAPHY HIERARCHY */
    .stApp { background: transparent !important; color: #f8fafc; font-family: 'Inter', sans-serif !important; }
    
    h1, h2, h3, h4, h5, h6 { font-family: 'Inter', sans-serif !important; margin-top: 0; line-height: 1.3; }
    
    .premium-title {
        font-size: 2.8rem !important; 
        font-weight: 800;
        background: linear-gradient(90deg, #c4b5fd, #60a5fa);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        margin-top: 10px; margin-bottom: 5px;
        letter-spacing: -0.02em;
    }
    
    .subtitle { font-size: 1.15rem !important; color: #cbd5e1; font-weight: 400; margin-bottom: 0; }
    
    /* Section Headers (H2 equivalent) */
    .glass-container h2 { font-size: 1.8rem !important; font-weight: 700; color: #e0e7ff !important; margin-bottom: 1.2rem; display: flex; align-items: center; justify-content: center; }
    
    /* Sub-section Headers (H3 equivalent) */
    .glass-container h3 { font-size: 1.35rem !important; font-weight: 600; color: #a78bfa !important; margin-bottom: 0.8rem; display: flex; align-items: center; justify-content: center; }
    
    /* Huge Threat Analyzer Heading */
    .threat-heading {
        font-size: 2.8rem !important; 
        font-weight: 900; 
        text-align: center; 
        margin-top: 0;
        margin-bottom: 2rem; 
        display: flex; 
        align-items: center; 
        justify-content: center;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #c4b5fd, #60a5fa);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    
    /* Card Headers (H4/H5 equivalent) */
    .glass-container h4 { font-size: 1.15rem !important; font-weight: 600; color: #e2e8f0 !important; margin-bottom: 0.5rem; display: flex; align-items: center; justify-content: center; }
    
    /* Body Text Paragraphs */
    p, span, li { font-size: 1.05rem !important; line-height: 1.6; color: #e2e8f0; font-family: 'Inter', sans-serif !important; }
    
    /* LAYOUT COMPONENTS */
    .centered-header {
        display: flex; flex-direction: column; align-items: center; justify-content: center;
        text-align: center; margin-bottom: 2.5rem; padding-top: 1.5rem;
    }
    
    .glass-container {
        background: rgba(15, 23, 42, 0.85);
        backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(139, 92, 246, 0.3); border-radius: 16px;
        padding: 2.5rem; text-align: center;
        box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.5); margin-bottom: 2.5rem;
    }
    
    .info-list { text-align: left; max-width: 650px; margin: 0 auto; color: #cbd5e1; }
    
    /* Premium Input Fields */
    div[data-baseweb="input"] > div, div[data-baseweb="textarea"] > div {
        background-color: rgba(2, 6, 23, 0.9) !important;
        border-radius: 16px !important; 
        border: 2px solid rgba(148, 163, 184, 0.3) !important;
        color: #f8fafc !important; 
        box-shadow: inset 0 2px 10px 0 rgba(0, 0, 0, 0.5) !important;
        transition: all 0.3s ease !important;
    }
    input, textarea { 
        color: #f8fafc !important; text-align: left !important; 
        font-size: 1.15rem !important; padding: 16px !important; 
        letter-spacing: 0.3px;
        line-height: 1.6 !important;
    }
    textarea::placeholder, input::placeholder { color: #64748b !important; font-style: italic; }
    div[data-baseweb="input"] > div:focus-within, div[data-baseweb="textarea"] > div:focus-within {
        border-color: #8b5cf6 !important; 
        box-shadow: 0 0 0 4px rgba(139, 92, 246, 0.2), 0 0 20px rgba(139, 92, 246, 0.6) !important;
    }
    
    /* Premium Call To Action Button */
    .stButton>button { 
        margin: 2.5rem auto 1.5rem auto; display: block; border-radius: 50px; 
        font-weight: 900 !important; padding: 1.2rem 4rem; 
        background: linear-gradient(90deg, #6366f1, #a855f7, #3b82f6) !important;
        background-size: 200% auto !important;
        color: #ffffff !important; 
        border: none !important;
        box-shadow: 0 10px 30px -10px rgba(139, 92, 246, 0.8) !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: 0.4s ease-in-out !important;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 15px 40px -10px rgba(139, 92, 246, 1) !important;
        background-position: right center !important;
    }
    .stButton>button p {
        font-family: 'Inter', sans-serif !important;
        font-weight: 900 !important; font-size: 1.4rem !important; color: #ffffff !important;
    }

    /* Results Dashboard */
    .result-box-high { background: linear-gradient(135deg, rgba(127, 29, 29, 0.8), rgba(153, 27, 27, 0.8)); border: 1px solid #f87171; padding: 1.5rem; border-radius: 12px; color: #fecaca; }
    .result-box-low { background: linear-gradient(135deg, rgba(20, 83, 45, 0.8), rgba(22, 101, 52, 0.8)); border: 1px solid #4ade80; padding: 1.5rem; border-radius: 12px; color: #bbf7d0; }
    .result-box-med { background: linear-gradient(135deg, rgba(120, 53, 15, 0.8), rgba(146, 64, 14, 0.8)); border: 1px solid #fbbf24; padding: 1.5rem; border-radius: 12px; color: #fde68a; }
    
    .alert-status { font-size: 1.8rem !important; font-weight: 700; color: inherit; margin-bottom: 0.5rem; }
    .metric-value { font-size: 2.2rem !important; font-weight: 800; color: #ffffff; }

    /* Carousel / Marquee */
    .marquee-container {
        overflow: hidden; white-space: nowrap; width: 100%; display: flex; position: relative;
        margin-top: 1.5rem; padding: 10px 0;
    }
    .marquee-content { display: flex; animation: scrolling 30s linear infinite; }
    .marquee-content:hover { animation-play-state: paused; }
    .marquee-item {
        background: rgba(30, 41, 59, 0.7); padding: 1.5rem; margin: 0 1rem;
        border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2); 
        min-width: 350px; max-width: 350px; white-space: normal; color: #cbd5e1;
        font-family: monospace !important; text-align: left;
    }
    .marquee-item p { font-family: monospace !important; font-size: 0.95rem !important; color: #cbd5e1;}
    .marquee-item h4 { color: #60a5fa !important; font-family: 'Inter', sans-serif !important; display: block; text-align: left;}
    
    @keyframes scrolling { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }

    /* Footer */
    .footer { position: fixed; left: 0; bottom: 0; width: 100%; background-color: rgba(2, 6, 23, 0.9); text-align: center; padding: 12px; font-weight: 500; z-index: 1000; border-top: 1px solid rgba(139, 92, 246, 0.3); }
    footer {visibility: hidden;}
    #stSpacer { padding-bottom: 80px; } 
    
</style>
""", unsafe_allow_html=True)


# ==========================================
# MAIN LAYOUT -> CENTERED WITH COLUMNS
# ==========================================
L, M, R = st.columns([1, 4, 1])

with M:
    st.markdown(f'<div class="centered-header">{shield_svg}<div class="premium-title">Hybrid AI Phishing Detection</div><p class="subtitle">Intelligent Semantic and Domain Threat Analysis.</p></div>', unsafe_allow_html=True)

    # INFO SECTIONS
    st.markdown(f"""
    <div class="glass-container">
        <h2>{book_svg} How It Works</h2>
        <div class="info-list">
            <p><strong>1. Copy Content:</strong> Grab any suspicious email or URL you received.</p>
            <p><strong>2. Paste Context:</strong> Place it into the Threat Analyzer boxes below.</p>
            <p><strong>3. Scan:</strong> The AI evaluates urgency linguistic markers and structural domain anomalies instantly.</p>
            <p><strong>4. Protect:</strong> A definitive Risk Score empowers you to block or safely proceed.</p>
        </div>
        <hr style='border-color: rgba(139, 92, 246, 0.2); margin: 2rem 0;'>
        <h2 style="color: #60a5fa !important;">{layers_svg} Active Subsystems</h2>
        <div class="info-list">
            <p><strong>Natural Language Engine:</strong> NLP analysis silently isolates panic triggers and manipulative text that humans often overlook.</p>
            <p><strong>Domain Diagnostics:</strong> Parallel Random Forest models process URL anomalies like hidden subdomains and secure connection absences.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # THE THREAT ANALYZER
    st.markdown('<div class="threat-heading">⚡ The Threat Analyzer</div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div style="display: flex; justify-content: center; margin-bottom: 1.2rem;">
        <div style="background: rgba(139, 92, 246, 0.15); padding: 0.6rem 2rem; border-radius: 50px; border: 1px solid rgba(139,92,246, 0.4); font-size: 1.25rem; font-weight: 700; color: #e0e7ff; display: inline-flex; align-items: center; box-shadow: 0 4px 15px rgba(139,92,246,0.15);">
            {mail_svg} Target Email Contents
        </div>
    </div>
    """, unsafe_allow_html=True)
    email_text = st.text_area("Email", height=160, placeholder="e.g. URGENT: Your account has been temporarily restricted. Please verify your billing information immediately to prevent permanent suspension...", label_visibility="collapsed")

    st.markdown(f"""
    <div style="display: flex; justify-content: center; margin-top: 2.5rem; margin-bottom: 1.2rem;">
        <div style="background: rgba(139, 92, 246, 0.15); padding: 0.6rem 2rem; border-radius: 50px; border: 1px solid rgba(139,92,246, 0.4); font-size: 1.25rem; font-weight: 700; color: #e0e7ff; display: inline-flex; align-items: center; box-shadow: 0 4px 15px rgba(139,92,246,0.15);">
            {link_svg} Target Destination URL
        </div>
    </div>
    """, unsafe_allow_html=True)
    url_text = st.text_input("URL", placeholder="e.g. https://secure-update.paypal-billing.xyz/auth/login", label_visibility="collapsed")

    st.markdown("<div style='margin-bottom: 1.5rem;'></div>", unsafe_allow_html=True)

    if st.button("INITIATE AI THREAT SCAN", use_container_width=True):
        if not email_text and not url_text:
            st.error("Please provide either an Email body, a URL, or both before scanning.")
        elif detector:
            with st.spinner("AI Models processing context and topology..."):
                email_prob = None
                url_prob = None
                email_status_text = "N/A"
                url_status_text = "N/A"
                
                if email_text:
                    e_pred, e_prob = detector.predict_email(email_text)
                    email_prob = e_prob
                    email_status_text = "Phishing Detected" if e_pred == 1 else "Semantic Profile Clean"
                if url_text:
                    u_pred, u_prob = detector.predict_url(url_text)
                    url_prob = u_prob
                    url_status_text = "Malicious Signature Found" if u_pred == 1 else "Domain Structure Valid"
                    
                risk_score, confidence, final_status = detector.calculate_risk_score(email_prob, url_prob)
                
                st.markdown("<hr style='border-color: rgba(139, 92, 246, 0.4); margin: 2rem 0;'>", unsafe_allow_html=True)
                st.markdown('<h2 style="color: #c4b5fd !important;">Executive Security Report</h2>', unsafe_allow_html=True)
                
                if risk_score > 75: box_class = "result-box-high"
                elif risk_score > 40: box_class = "result-box-med"
                else: box_class = "result-box-low"
                    
                st.markdown(f"""
                <div class="{box_class}">
                    <div class="alert-status">Alert Status: {final_status}</div>
                    <div style="margin-top: 1rem; display: flex; justify-content: space-around; align-items: center;">
                        <div>
                            <span>Overall Risk Indicator</span><br>
                            <span class="metric-value">{risk_score:.1f}%</span>
                        </div>
                        <div>
                            <span>AI Confidence Matrix</span><br>
                            <span class="metric-value" style="font-size: 1.6rem !important;">{confidence}</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                r1, r2 = st.columns(2)
                with r1:
                    st.markdown(f"""
                    <div style="background: rgba(30, 41, 59, 0.6); padding: 1.5rem; border-radius: 12px; margin-top: 1.5rem; text-align: center; border: 1px solid {'#f87171' if email_prob and email_prob>0.5 else '#4ade80' if email_prob else '#475569'};">
                        <h4>{mail_svg} Email Subsystem</h4>
                        <p style="font-weight: 600;">{email_status_text}</p>
                        {'<p>Probability: <strong>' + f'{email_prob*100:.1f}%</strong></p>' if email_prob is not None else '<p>No email provided.</p>'}
                    </div>
                    """, unsafe_allow_html=True)
                with r2:
                    st.markdown(f"""
                    <div style="background: rgba(30, 41, 59, 0.6); padding: 1.5rem; border-radius: 12px; margin-top: 1.5rem; text-align: center; border: 1px solid {'#f87171' if url_prob and url_prob>0.5 else '#4ade80' if url_prob else '#475569'};">
                        <h4>{link_svg} URL Subsystem</h4>
                        <p style="font-weight: 600;">{url_status_text}</p>
                        {'<p>Probability: <strong>' + f'{url_prob*100:.1f}%</strong></p>' if url_prob is not None else '<p>No URL provided.</p>'}
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.error("Model engine failed to load. Please ensure you run `python train_model.py` first.")


# ==========================================
# THREAT CAROUSELS (Full Width Overlay)
# ==========================================
st.markdown("""
<div class="centered-header" style="margin-top: 3.5rem; margin-bottom: 0;">
    <div class="threat-heading">Sample Threat Directory</div>
    <p style="margin-top:-1.5rem; color: #cbd5e1;">Common examples of malicious routing and semantic exploits</p>
</div>

<div class="marquee-container">
    <div class="marquee-content">
        <div class="marquee-item">
            <h4>Email Exploit: Urgency Trigger</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 92%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Uses high-urgency keywords ("urgent", "immediately") to trigger panic.</span>
            </div>
            <p>"Dear customer, your paypal account requires an urgent update. Please verify your information immediately to avoid suspension."</p>
        </div>
        <div class="marquee-item">
            <h4 style="color: #a78bfa !important;">URL Exploit: Deceptive Routing</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #fbbf24;">
                <span style="color: #fbbf24; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 88%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Standard unencrypted HTTP connection combined with an arbitrary numeric ID.</span>
            </div>
            <p>http://verify-account-update100.com/login.php?id=992</p>
        </div>
        <div class="marquee-item">
            <h4>Email Exploit: Prize Masquerade</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 85%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Unsolicited prize claim designed to trick victims under time pressure.</span>
            </div>
            <p>"You have won a free iPhone! Claim your prize now. Click here before it expires on Friday."</p>
        </div>
        <div class="marquee-item">
            <h4 style="color: #a78bfa !important;">URL Exploit: Hidden Subdomain</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 96%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Utilizes the '@' symbol to obfuscate the true destination domain (suspicious.domain).</span>
            </div>
            <p>https://paypal-secure-update.xyz@suspicious.domain.com</p>
        </div>
        <div class="marquee-item">
            <h4>Email Exploit: Security Alert</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 94%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Masquerades as a trusted entity demanding immediate identity verification.</span>
            </div>
            <p>"SECURITY ALERT: Someone tried to login to your bank account. Urgent action required. Verify your identity now."</p>
        </div>
        <!-- Duplicates for seamless looping -->
        <div class="marquee-item">
            <h4>Email Exploit: Urgency Trigger</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 92%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Uses high-urgency keywords ("urgent", "immediately") to trigger panic.</span>
            </div>
            <p>"Dear customer, your paypal account requires an urgent update. Please verify your information immediately to avoid suspension."</p>
        </div>
        <div class="marquee-item">
            <h4 style="color: #a78bfa !important;">URL Exploit: Deceptive Routing</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #fbbf24;">
                <span style="color: #fbbf24; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 88%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Standard unencrypted HTTP connection combined with an arbitrary numeric ID.</span>
            </div>
            <p>http://verify-account-update100.com/login.php?id=992</p>
        </div>
        <div class="marquee-item">
            <h4>Email Exploit: Prize Masquerade</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 85%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Unsolicited prize claim designed to trick victims under time pressure.</span>
            </div>
            <p>"You have won a free iPhone! Claim your prize now. Click here before it expires on Friday."</p>
        </div>
        <div class="marquee-item">
            <h4 style="color: #a78bfa !important;">URL Exploit: Hidden Subdomain</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 96%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Utilizes the '@' symbol to obfuscate the true destination domain (suspicious.domain).</span>
            </div>
            <p>https://paypal-secure-update.xyz@suspicious.domain.com</p>
        </div>
        <div class="marquee-item">
            <h4>Email Exploit: Security Alert</h4>
            <div style="background: rgba(0,0,0,0.25); border-radius: 8px; padding: 10px; margin-bottom: 15px; border-left: 3px solid #f87171;">
                <span style="color: #f87171; font-weight: 800; font-family: 'Inter', sans-serif !important;">Risk Score: 94%</span><br>
                <span style="color: #cbd5e1; font-size: 0.95rem;">Reason: Masquerades as a trusted entity demanding immediate identity verification.</span>
            </div>
            <p>"SECURITY ALERT: Someone tried to login to your bank account. Urgent action required. Verify your identity now."</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div id='stSpacer'></div>", unsafe_allow_html=True)


# ==========================================
# CUSTOM FOOTER
# ==========================================
footer_html = """
<div class="footer">
  <p style="margin: 0; font-size: 0.95rem; color: #64748b;">© 2024 Hybrid AI-Based Phishing Detection • Created by <span style="color: #a78bfa; font-weight: 600;">Rishikesh Gaddinti</span></p>
</div>
"""
st.markdown(footer_html, unsafe_allow_html=True)
