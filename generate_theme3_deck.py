from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Palette: Indian Civic-FinTech
NAVY = RGBColor(15, 41, 74)
SAFFRON = RGBColor(242, 140, 40)
GREEN = RGBColor(19, 136, 8)
CRIMSON = RGBColor(192, 57, 43)
AMBER = RGBColor(211, 84, 0)
IVORY = RGBColor(248, 249, 250)
WHITE = RGBColor(255, 255, 255)
SLATE = RGBColor(55, 65, 81)
MUTED = RGBColor(107, 114, 128)
LIGHT_BLUE = RGBColor(235, 242, 250)
LIGHT_RED = RGBColor(253, 237, 236)
LIGHT_GREEN = RGBColor(234, 248, 234)
LIGHT_AMBER = RGBColor(254, 245, 231)
BORDER_GRAY = RGBColor(209, 213, 219)
FONT = "Calibri"


def set_bg(slide, color=IVORY):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header_footer(slide, tag, title, num):
    set_bg(slide, IVORY)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.08), Inches(13.333), Inches(0.06))
    strip.fill.solid()
    strip.fill.fore_color.rgb = SAFFRON
    strip.line.fill.background()

    tb1 = slide.shapes.add_textbox(Inches(0.55), Inches(0.11), Inches(11.5), Inches(0.28))
    p1 = tb1.text_frame.paragraphs[0]
    p1.text = tag.upper()
    p1.font.name, p1.font.size, p1.font.bold, p1.font.color.rgb = FONT, Pt(10), True, SAFFRON

    tb2 = slide.shapes.add_textbox(Inches(0.55), Inches(0.35), Inches(12.2), Inches(0.65))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = title
    p2.font.name, p2.font.size, p2.font.bold, p2.font.color.rgb = FONT, Pt(21), True, WHITE

    tb_f = slide.shapes.add_textbox(Inches(0.55), Inches(7.12), Inches(11.0), Inches(0.28))
    pf = tb_f.text_frame.paragraphs[0]
    pf.text = "NiveshPrahari | NISM Ideathon 2026 — Theme 3: Digital Safety and Responsible AI"
    pf.font.name, pf.font.size, pf.font.color.rgb = FONT, Pt(9.5), MUTED

    tb_n = slide.shapes.add_textbox(Inches(12.0), Inches(7.12), Inches(0.8), Inches(0.28))
    pn = tb_n.text_frame.paragraphs[0]
    pn.alignment = PP_ALIGN.RIGHT
    pn.text = f"{num} / 10"
    pn.font.name, pn.font.size, pn.font.bold, pn.font.color.rgb = FONT, Pt(9.5), True, NAVY


def add_card(slide, x, y, w, h, title, lines, bg=WHITE, accent=NAVY, tsize=13.5, bsize=11):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    card.adjustments[0] = 0.04
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = BORDER_GRAY
    card.line.width = Pt(1)

    top = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(0.08))
    top.fill.solid()
    top.fill.fore_color.rgb = accent
    top.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(x + 0.16), Inches(y + 0.14), Inches(w - 0.32), Inches(h - 0.22))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name, p0.font.size, p0.font.bold, p0.font.color.rgb = FONT, Pt(tsize), True, accent
    p0.space_after = Pt(4)

    for ln in lines:
        p = tf.add_paragraph()
        p.text = ln
        p.font.name, p.font.size, p.font.color.rgb = FONT, Pt(bsize), SLATE
        p.space_after = Pt(3)


def add_notes(slide, txt):
    slide.notes_slide.notes_text_frame.text = txt


# --- SLIDE 0: TITLE ---
s0 = prs.slides.add_slide(blank_layout)
set_bg(s0, NAVY)
for i, col in enumerate([SAFFRON, WHITE, GREEN]):
    st = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45 + i * 0.12), Inches(0.75), Inches(0.09), Inches(6.0))
    st.fill.solid()
    st.fill.fore_color.rgb = col
    st.line.fill.background()

tb = s0.shapes.add_textbox(Inches(1.1), Inches(1.0), Inches(11.4), Inches(3.5))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "NISM IDEATHON 2026  |  THEME 3: DIGITAL SAFETY AND RESPONSIBLE AI"
p.font.name, p.font.size, p.font.bold, p.font.color.rgb = FONT, Pt(13), True, SAFFRON
p.space_after = Pt(16)

p = tf.add_paragraph()
p.text = "NiveshPrahari"
p.font.name, p.font.size, p.font.bold, p.font.color.rgb = FONT, Pt(52), True, WHITE
p.space_after = Pt(8)

p = tf.add_paragraph()
p.text = "Intercepting Deepfake & AI-Enabled Investment Frauds—and Enforcing Safe,\nResponsible AI for India’s Retail Investors Inside WhatsApp, Telegram & Share-Sheet"
p.font.name, p.font.size, p.font.color.rgb = FONT, Pt(19.5), RGBColor(219, 234, 254)

meta = s0.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.1), Inches(4.7), Inches(11.3), Inches(1.85))
meta.adjustments[0] = 0.05
meta.fill.solid()
meta.fill.fore_color.rgb = RGBColor(24, 58, 102)
meta.line.color.rgb = SAFFRON
meta.line.width = Pt(1.2)

tb_m = s0.shapes.add_textbox(Inches(1.35), Inches(4.88), Inches(10.8), Inches(1.5))
tf_m = tb_m.text_frame
tf_m.word_wrap = True
for idx, line in enumerate([
    "Team Name: [Enter Team Name]    |    Institution: [Enter College / University Name]",
    "Student Members (Full-Time UG/PG): [Member 1], [Member 2], [Member 3], [Member 4]",
    "Faculty Mentor (Full-Time Faculty): [Prof. Name, Department]    |    December 2026"
]):
    pm = tf_m.paragraphs[0] if idx == 0 else tf_m.add_paragraph()
    pm.text = line
    pm.font.name, pm.font.size, pm.font.color.rgb = FONT, Pt(13), WHITE
    pm.space_after = Pt(6)

add_notes(s0, "Good afternoon, jury. India has crossed 24.65 crore demat accounts, yet AI-cloned videos and rogue tip bots are siphoning thousands of crores. NiveshPrahari is built strictly for Theme 3 to intercept deepfakes, block AI fraud funnels, and enforce responsible AI inside the apps Indians already use.")


# --- SLIDE 1: CASE STUDY OVERVIEW ---
s1 = prs.slides.add_slide(blank_layout)
add_header_footer(s1, "Slide 1 • Case Study Overview", "How an AI-Deepfake & Mule-UPI Funnel Drains ₹1.50 Lakh in 72 Hours (Illustrative Composite)", 1)

steps = [
    ("1. AI Deepfake Lure", CRIMSON, LIGHT_RED, [
        "• Instagram/YouTube Reel uses synthetic video & voice clone of a prominent fund manager.",
        "• Promises '18% monthly guaranteed IPO block returns.'",
        "• Exploits 62% finfluencer reliance & 21% SEBI recognition."
    ]),
    ("2. Bot Group Grooming", AMBER, LIGHT_AMBER, [
        "• Victim enters 'Nifty Institutional Desk' on WhatsApp.",
        "• Automated bot accounts post fabricated daily P&L screenshots.",
        "• Zero in-chat verification or synthetic-media alert."
    ]),
    ("3. Forged ID & Fake APK", AMBER, LIGHT_AMBER, [
        "• Admin flashes a forged SEBI RA ID (violating May 2026 disclosure rules).",
        "• Victim sideloads a cloned '.apk' trading dashboard.",
        "• Unregulated AI tips trigger false confidence."
    ]),
    ("4. Mule UPI Extraction", CRIMSON, LIGHT_RED, [
        "• Instructed to pay ₹1.50L to 'arjun.enterprises99@okaxis'.",
        "• Bypasses SEBI @valid (.brk) & SEBI Check rails.",
        "• Funds layered across mules before 1930 filing."
    ])
]
for i, (st_t, sc, sb, sl) in enumerate(steps):
    xp = 0.55 + i * 3.1
    add_card(s1, xp, 1.38, 2.92, 3.55, st_t, sl, bg=sb, accent=sc, tsize=13.5, bsize=11)
    if i < 3:
        arr = s1.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(xp + 2.94), Inches(2.95), Inches(0.14), Inches(0.32))
        arr.fill.solid()
        arr.fill.fore_color.rgb = NAVY
        arr.line.fill.background()

add_card(s1, 0.55, 5.12, 12.23, 1.82,
         "Verified Macro Evidence (India, 2026): Why Prevention Must Happen Pre-Transfer",
         [
             "• 12.71+ Lakh cyber-fraud complaints & >₹10,178.97 Crore reported losses in H1 2026 alone (Jan–Jun 2026; MHA / I4C data).",
             "• Only ₹2,968.85 Crore (~29% lien rate) frozen in bank holds—meaning ~71% is unrecovered once transferred.",
             "• 24.65 Crore total demat accounts (~12.2 Cr unique investors by FY26; CDSL/NSDL Nov 2026)—massive onboarding outpaces digital safety."
         ], bg=LIGHT_BLUE, accent=NAVY, tsize=13.5, bsize=11.5)
add_notes(s1, "This illustrative composite mirrors India's #1 H1 2026 fraud pattern. Because bank liens freeze under 30% of stolen money, interception must happen before UPI PIN entry.")


# --- SLIDE 2: LACUNAE IDENTIFIED (WITH NATIVE BAR CHART) ---
s2 = prs.slides.add_slide(blank_layout)
add_header_footer(s2, "Slide 2 • Lacunae Identified", "Three Critical Gaps Across AI Fraud, Deepfakes & Unregulated Investor AI", 2)

cd2 = CategoryChartData()
cd2.categories = [
    "Self-Rated Confidence (WEF 2026)",
    "Household Awareness (SEBI 2025)",
    "Finfluencer/Peer Reliance (SEBI 2025)",
    "Mod/High Knowledge (SEBI 2025)",
    "Literacy Pass Rate (WEF 2026)",
    "SEBI Recognition (SEBI 2025)",
    "Active Participation (SEBI 2025)"
]
cd2.add_series("Percentage (%)", (83, 63, 62, 36, 35, 21, 9.5))
cf2 = s2.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.55), Inches(1.38), Inches(6.0), Inches(5.55), cd2)
ch2 = cf2.chart
ch2.has_legend = False
ch2.has_title = True
ch2.chart_title.text_frame.text = "India Investor Risk & Literacy Indicators (%)"
ch2.chart_title.text_frame.paragraphs[0].font.size = Pt(13)
ch2.chart_title.text_frame.paragraphs[0].font.bold = True
ch2.plots[0].series[0].format.fill.solid()
ch2.plots[0].series[0].format.fill.fore_color.rgb = NAVY

gaps = [
    ("1. Pull Verification Fails Push AI Scams", CRIMSON, [
        "• @valid UPI handled ₹2.95+ lakh Cr in broker funds (Oct 2025–Mar 2026), yet victims inside WhatsApp/Reels rarely exit chats to open SEBI Check manually."
    ]),
    ("2. Deepfake Speed Beats Manual Takedowns", AMBER, [
        "• IT Amendment Rules 2026 mandate 3-hour platform takedowns—still wide enough for paid scam Reels to harvest instant UPI payouts."
    ]),
    ("3. Ungrounded AI in Investment Decisions", NAVY, [
        "• Investors use unverified AI bots for stock picks, risking hallucinations—contrary to SEBI Reg. 16C AI accountability & FY26's 87.7% F&O loss rate (₹91,685 Cr)."
    ])
]
for i, (gt, gc, gl) in enumerate(gaps):
    add_card(s2, 6.75, 1.38 + i * 1.48, 6.03, 1.36, gt, gl, bg=WHITE, accent=gc, tsize=13, bsize=11)

add_card(s2, 6.75, 5.82, 6.03, 1.11,
         "Why Not Just Another Q&A Chatbot (like NISMitra)?",
         ["Scammed investors don't know what to ask a portal bot—safety must travel IN-SITU into WhatsApp, Telegram & Share-Sheet."],
         bg=LIGHT_BLUE, accent=NAVY, tsize=12.5, bsize=10.5)
add_notes(s2, "We face three gaps: verification sits outside WhatsApp, 3-hour takedowns lag instant UPI payouts, and investors blindly trust ungrounded AI stock tips.")


# --- SLIDE 3: IDEA STATEMENT ---
s3 = prs.slides.add_slide(blank_layout)
add_header_footer(s3, "Slide 3 • Idea Statement", "NiveshPrahari: A 3-Pillar Digital Safety & Responsible AI Shield", 3)

add_card(s3, 0.55, 1.35, 12.23, 1.08,
         "Core Idea Statement (7 Indian Languages — Text + Vernacular Voice Notes)",
         ["A zero-install WhatsApp/Telegram bot & Android Share-Sheet shield that intercepts deepfake & AI scams, verifies SEBI IDs & @valid UPIs in <10s, and enforces grounded, non-advisory AI safety."],
         bg=LIGHT_BLUE, accent=NAVY, tsize=13.5, bsize=11.5)

pillars = [
    ("Pillar 1: AI Fraud Interception", NAVY, [
        "• Triages WhatsApp screenshots, .apk links & UPI QRs.",
        "• Enforces deterministic @valid (.brk/.mf) & SEBI ID verification."
    ]),
    ("Pillar 2: Deepfake & SGI Triage", CRIMSON, [
        "• Runs lip-sync & voice-clone artifact checks + scam-frame hashing.",
        "• Links straight to IT Rules 2026 3-hour takedown reporting."
    ]),
    ("Pillar 3: Safe & Responsible AI", GREEN, [
        "• Strictly RAG-grounded in SEBI/NISM/Exchange disclosures.",
        "• Refuses price targets, flags cognitive biases & cites sources."
    ])
]
for i, (pt, pc, pl) in enumerate(pillars):
    add_card(s3, 0.55 + i * 4.14, 2.58, 3.95, 1.85, pt, pl, bg=WHITE, accent=pc, tsize=13.5, bsize=11)

verdicts = [
    ("GREEN: Verified Regulated", GREEN, LIGHT_GREEN, ["Active SEBI ID confirmed + authentic .brk/.mf@valid handle."]),
    ("AMBER: Unverified / Caution", AMBER, LIGHT_AMBER, ["Educational only or missing May 2026 social disclosure; no paid tips."]),
    ("RED: High-Risk Fraud Signals", CRIMSON, LIGHT_RED, ["Non-@valid UPI, forged ID, guaranteed return, or deepfake alert + 1930 packet."])
]
for i, (vt, vc, vb, vl) in enumerate(verdicts):
    add_card(s3, 0.55 + i * 4.14, 4.6, 3.95, 1.38, vt, vl, bg=vb, accent=vc, tsize=13, bsize=10.8)

add_card(s3, 0.55, 6.12, 12.23, 0.84,
         "Zero Defamation Guardrail",
         ["Never assigns subjective 'trust scores' to creators—outputs strictly objective regulatory facts (registry match, @valid syntax, synthetic artifacts)."],
         bg=WHITE, accent=SAFFRON, tsize=12.5, bsize=10.8)
add_notes(s3, "NiveshPrahari unites all three pillars of Theme 3 in one habit: forward a reel, screenshot, QR, or AI tip—and get an instant Green, Amber, or Red verdict.")


# --- SLIDE 4: SOLUTION FRAMEWORK ---
s4 = prs.slides.add_slide(blank_layout)
add_header_footer(s4, "Slide 4 • Solution Framework & Architecture", "4-Layer Defense-in-Depth: Deterministic Grounding + Responsible AI Guardrails", 4)

layers = [
    ("Layer 1: Zero-Friction Ingestion (In-Situ Trigger)", NAVY, WHITE, [
        "• WhatsApp Business / Telegram Bot + Android Share-Sheet accepting Reels/URLs, screenshots, voice notes, .apk links, UPI QRs & investor AI queries."
    ]),
    ("Layer 2: Deterministic Regulatory Engine (Zero AI Hallucination)", GREEN, LIGHT_GREEN, [
        "• Parses 'upi://pay' & IFSC/A/C → enforces @valid (.brk/.mf) taxonomy.  |  OCR + regex verifies INH/INA/Broker IDs & May 2026 social rules."
    ]),
    ("Layer 3: Responsible AI, Deepfake Forensics & Safe Advisory Guardrail", SAFFRON, WHITE, [
        "• Deepfake Shield: Spectral voice-clone / lip-sync artifact scoring + scam-reel perceptual hash matching + WHOIS domain-age check.",
        "• Safe Investment AI: RAG locked strictly to SEBI/NISM/Exchange filings—blocks hallucinated stock targets, flags FOMO/bias & cites primary sources."
    ]),
    ("Layer 4: Golden-Hour Redressal & RegTech Telemetry", CRIMSON, LIGHT_RED, [
        "• 1-Tap Evidence Packet for I4C 1930, SEBI SCORES & 3-hr platform takedowns.  |  DPDP-compliant anonymized mule-UPI telemetry to SEBI/MIIs."
    ])
]
for i, (lt, lc, lb, ll) in enumerate(layers):
    h_box = 1.48 if i == 2 else 1.18
    y_pos = 1.35 + (i * 1.32 if i <= 2 else 4.26)
    add_card(s4, 0.55, y_pos, 12.23, h_box, lt, ll, bg=lb, accent=lc, tsize=13.5, bsize=11.2)
add_notes(s4, "Even if compressed WhatsApp video evades Layer 3 visual checks, scammers still must collect money—and Layer 2 deterministically catches the forged SEBI ID and non-@valid UPI endpoint.")


# --- SLIDE 5: RESOURCES REQUIRED ---
s5 = prs.slides.add_slide(blank_layout)
add_header_footer(s5, "Slide 5 • Resources Required", "Lean, Open-Source Stack Built as a Zero-Fee Digital Public Good", 5)

res = [
    ("AI, Forensics & Backend Stack", NAVY, [
        "• Python (FastAPI), WhatsApp Cloud / Telegram API & PWA Share-Sheet.",
        "• PaddleOCR / Tesseract + regex UPI QR parser.",
        "• Indic/Hinglish NLP classifier + open-source deepfake audio/frame scorer.",
        "• Strict RAG vector store grounded solely in SEBI circulars & NISM modules."
    ]),
    ("Compute & Privacy Infrastructure", SAFFRON, [
        "• Auto-scaling CPU container (<2s for QR/text checks) + spot GPU inference.",
        "• Ephemeral RAM buffer (zero persistent storage of user screenshots/audio).",
        "• Read-only sync with public SEBI directories & WHOIS domain feeds.",
        "• Ultra-low cost: <₹1 per 500 text/QR verifications."
    ]),
    ("Team & Sustainability Model", GREEN, [
        "• 4 UG/PG Students: AI/Forensics, Backend/@valid, RegTech Policy, Indic UX.",
        "• Full-Time Faculty Mentor: Legal/finance review & campus pilot ethics.",
        "• Zero Citizen Fee for inclusion.",
        "• Sustainable via SEBI/NISM IPEF grant, MII CSR, or bank/broker API licensing."
    ])
]
for i, (rt, rc, rl) in enumerate(res):
    add_card(s5, 0.55 + i * 4.14, 1.38, 3.95, 4.45, rt, rl, bg=WHITE, accent=rc, tsize=13.5, bsize=11.2)

add_card(s5, 0.55, 5.98, 12.23, 0.94,
         "Student Prototype Readiness",
         ["Core pipeline (Telegram/Streamlit bot, @valid UPI parser, OCR SEBI check, deepfake scorer, and 1930 PDF builder) runs on free/open-source tiers for immediate Finale demo."],
         bg=LIGHT_BLUE, accent=NAVY, tsize=12.5, bsize=11)
add_notes(s5, "Every component uses open-source Python and public regulatory rolls—making it immediately buildable by students and sustainable via IPEF or MII budgets.")


# --- SLIDE 6: STAKEHOLDERS ---
s6 = prs.slides.add_slide(blank_layout)
add_header_footer(s6, "Slide 6 • Stakeholders & Ecosystem Integration", "Connecting Citizens, Market Infrastructure & Cyber Enforcement", 6)

rows = [
    ("Stakeholder", "Role in NiveshPrahari Ecosystem", "Direct Ecosystem Value"),
    ("SEBI & NISM", "Registry stewardship, Innovation Sandbox oversight, & co-deployment with NISMitra/Saarthi.", "Operationalizes Reg. 16C, @valid & May 2026 rules at citizen scale."),
    ("MIIs & Depositories\n(NSE, BSE, CDSL, NSDL)", "Embed QR in demat welcome SMS/emails (25+ lakh new A/Cs/mo) & consume scam alerts.", "Protects newly onboarded cohorts; cuts brand impersonation."),
    ("NPCI & Sponsor Banks", "Enforce @valid (.brk/.mf) suffix governance & act on mule-UPI flags.", "Reduces P2P fraud disputes & slows mule velocity."),
    ("MHA / I4C (1930) &\nSocial Platforms", "Receive standardized evidence packets & 3-hr IT Rules 2026 deepfake takedown flags.", "Accelerates golden-hour liens above ~29% baseline."),
    ("Brokers, DPs & Colleges", "Display verification badges on onboarding & run campus NCFE/NISM pilots.", "Builds investor trust & measurable literacy gains.")
]
t_sh = s6.shapes.add_table(len(rows), 3, Inches(0.55), Inches(1.38), Inches(12.23), Inches(5.48))
tbl = t_sh.table
tbl.columns[0].width, tbl.columns[1].width, tbl.columns[2].width = Inches(2.85), Inches(5.28), Inches(4.1)
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY if r == 0 else (WHITE if r % 2 == 1 else LIGHT_BLUE)
        p = cell.text_frame.paragraphs[0]
        p.text = val
        p.font.name = FONT
        p.font.size = Pt(12.5 if r == 0 else 11.2)
        p.font.bold = (r == 0 or c == 0)
        p.font.color.rgb = WHITE if r == 0 else (NAVY if c == 0 else SLATE)
add_notes(s6, "NiveshPrahari connects CDSL/NSDL onboarding, SEBI registries, NPCI @valid rails, IT Rules 2026 takedowns, and I4C 1930 freeze queues.")


# --- SLIDE 7: REGULATORY PERSPECTIVE ---
s7 = prs.slides.add_slide(blank_layout)
add_header_footer(s7, "Slide 7 • Regulatory Perspective", "Built Inside India’s 2025–2026 AI, Securities & Privacy Mandate", 7)

add_card(s7, 0.55, 1.38, 6.0, 5.5,
         "Existing Regulatory Foundations Leveraged",
         [
             "1. SEBI (Intermediaries) Reg. 16C (2025–2026): Regulated entities bear sole accountability for AI tool outputs & data integrity—driving our grounded-RAG + deterministic rules design.",
             "2. SEBI AI Security Advisory (May 5, 2026): Calls for proactive threat-intelligence sharing against AI-enabled cyber risks.",
             "3. IT Amendment Rules, 2026 (Feb 2026): Mandates synthetic-content labeling & 3-hour deepfake takedown timelines on platforms.",
             "4. @valid UPI (Oct 2025) & Social ID Circular (May 2026): Operationalizes green-triangle .brk/.mf checks & mandatory social bio registration IDs.",
             "5. DPDP Act, 2023: Ephemeral RAM scanning; zero retention of personal portfolios."
         ], bg=WHITE, accent=GREEN, tsize=14, bsize=11)

add_card(s7, 6.78, 1.38, 6.0, 5.5,
         "Operational & Regulatory Gaps Identified",
         [
             "• No Programmatic SEBI Check API: Citizen-protection bots & browsers cannot query intermediary status without manual portal lookups.",
             "• Unchecked P2P UPI Remarks: UPI apps do not warn users when non-@valid P2P transfers reference 'IPO allotment', 'margin', or 'F&O'.",
             "• Disconnected Redressal Channels: Victims re-enter identical proofs across SEBI SCORES, I4C 1930, and social-platform takedown forms.",
             "• Unaudited Consumer Fin-AI Tools: Retail investors freely follow hallucinated stock advice from general-purpose chatbots."
         ], bg=LIGHT_AMBER, accent=AMBER, tsize=14, bsize=11.2)
add_notes(s7, "Our Responsible AI architecture directly operationalizes SEBI Regulation 16C, the May 2026 AI security advisory, IT Amendment Rules 2026, and the DPDP Act 2023.")


# --- SLIDE 8: SUGGESTED POLICY ENHANCEMENTS ---
s8 = prs.slides.add_slide(blank_layout)
add_header_footer(s8, "Slide 8 • Suggested Regulatory & Policy Enhancements", "Three Pragmatic Policy Enablers for NISM, SEBI, NPCI & MeitY", 8)

pols = [
    ("Policy Ask 1: Open Read-Only 'SEBI Check' Verification API", NAVY, [
        "• Proposal: Expose a rate-limited, read-only API for registered RA/IA/Broker IDs and @valid handles.",
        "• Impact: Lets accredited safety bots, banks, and browsers verify identity in <500ms without manual captcha friction."
    ]),
    ("Policy Ask 2: NPCI 'Securities Keyword Friction' on Non-@valid P2P UPI", SAFFRON, [
        "• Proposal: Trigger a 10-second vernacular warning in UPI apps when non-@valid P2P remarks mention 'IPO', 'Margin', 'Block Trade', or 'F&O'.",
        "• Impact: Enforces SEBI's 'Green Triangle @valid' awareness right before UPI PIN entry."
    ]),
    ("Policy Ask 3: Unified 1930–SCORES–Platform SGI Intake Schema", GREEN, [
        "• Proposal: Standardize one JSON/PDF packet linking NISM/SEBI tools simultaneously to I4C CFCFRMS, SCORES, and IT Rules 2026 3-hr takedown queues.",
        "• Impact: Cuts golden-hour reporting lag while preserving human-in-the-loop governance and zero autonomous blacklisting."
    ])
]
for i, (pt, pc, pl) in enumerate(pols):
    add_card(s8, 0.55, 1.38 + i * 1.85, 12.23, 1.68, pt, pl, bg=WHITE, accent=pc, tsize=13.8, bsize=11.5)
add_notes(s8, "NiveshPrahari works today on public data, and these three light-touch policy hooks turn reactive enforcement into real-time ecosystem immunity.")


# --- SLIDE 9: RISK MITIGATION & INTERCEPTION MODEL (WITH NATIVE CHART) ---
s9 = prs.slides.add_slide(blank_layout)
add_header_footer(s9, "Slide 9 • Risk Mitigation & Expected Scam Reduction", "Breaking the AI Scam Funnel at Invariant Choke Points (Illustrative Model)", 9)

cd9 = CategoryChartData()
cd9.categories = ["1. Deepfake Ad\nExposed", "2. Bot Group\nGrooming", "3. Non-@valid\nPayment Gate", "4. Post-Loss\nSuccess"]
cd9.add_series("Unprotected Funnel (%)", (100, 72, 48, 45))
cd9.add_series("With NiveshPrahari (%)", (100, 42, 22, 12))
cf9 = s9.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.55), Inches(1.38), Inches(6.6), Inches(4.2), cd9)
ch9 = cf9.chart
ch9.has_title = True
ch9.chart_title.text_frame.text = "Illustrative Funnel Retention (% Remaining At-Risk)"
ch9.chart_title.text_frame.paragraphs[0].font.size = Pt(12.5)
ch9.chart_title.text_frame.paragraphs[0].font.bold = True
ch9.plots[0].series[0].format.fill.solid()
ch9.plots[0].series[0].format.fill.fore_color.rgb = CRIMSON
ch9.plots[0].series[1].format.fill.solid()
ch9.plots[0].series[1].format.fill.fore_color.rgb = GREEN

add_card(s9, 0.55, 5.72, 6.6, 1.22,
         "Modeled Impact: ~65%–75% Conversion Interception (Active Users)",
         ["Assumptions: User forwards link/QR pre-payment; scam requires off-@valid rupee collection; payment gate holds even if compressed video evades visual checks."],
         bg=LIGHT_BLUE, accent=NAVY, tsize=12, bsize=10)

risks = [
    ("Risk 1: False Positives / Defamation", AMBER, LIGHT_AMBER, [
        "• Mitigation: Reports strictly verifiable facts (SEBI ID match & @valid syntax)—never subjective 'scammer' labels."
    ]),
    ("Risk 2: Deepfake Evasion & AI Hallucination", CRIMSON, LIGHT_RED, [
        "• Evasion: Multi-modal checks + invariant payment-rail verification.",
        "• Hallucination: Deterministic refusal + strict filing-grounded RAG."
    ]),
    ("Risk 3: User Privacy (DPDP Act 2023)", GREEN, LIGHT_GREEN, [
        "• Mitigation: Ephemeral in-memory media scans; zero PII storage; opt-in anonymized threat telemetry."
    ])
]
for i, (rt, rc, rb, rl) in enumerate(risks):
    add_card(s9, 7.35, 1.38 + i * 1.88, 5.43, 1.74, rt, rl, bg=rb, accent=rc, tsize=13, bsize=10.8)
add_notes(s9, "We present 65%–75% interception transparently as an illustrative funnel model. Its durability comes from asymmetric engineering: deepfakes change weekly, but @valid payment rails remain strictly binary.")


# --- SLIDE 10: ROADMAP & IMPACT ---
s10 = prs.slides.add_slide(blank_layout)
add_header_footer(s10, "Slide 10 • Impact, Feasibility & Implementation Roadmap", "Phased Rollout from Campus Pilot to National Digital Public Good", 10)

phases = [
    ("Phase 1: Prototype & Campus Pilot\n(Months 1–2 / Pre-Finale)", NAVY, [
        "• Deploy Telegram/WhatsApp bot + 7-language voice verdicts + grounded AI guardrail.",
        "• Controlled campus pilot (n = 200 students, synthetic scams) to benchmark latency & @valid recall."
    ]),
    ("Phase 2: Sandbox & DP Co-Pilot\n(Months 3–9)", SAFFRON, [
        "• Apply to NISM / SEBI Innovation Sandbox.",
        "• Embed QR in 1–2 Depository Participant welcome kits & NCFE IEPs.",
        "• Pilot unified 1930 / 3-hr SGI takedown schema."
    ]),
    ("Phase 3: National Scale\n(Months 9–18)", GREEN, [
        "• Companion safety shield alongside SEBI Saarthi & NISMitra.",
        "• Expand to 15+ Indian languages & Share-Sheet.",
        "• Integrate optional read-only SEBI Check API."
    ])
]
for i, (pt, pc, pl) in enumerate(phases):
    add_card(s10, 0.55 + i * 4.14, 1.38, 3.95, 3.55, pt, pl, bg=WHITE, accent=pc, tsize=13, bsize=11)

add_card(s10, 0.55, 5.1, 12.23, 1.82,
         "Target Pilot KPIs (Measurable Impact Benchmarks)",
         [
             "• Triage Latency: < 8 seconds median per forwarded Reel, screenshot, or QR code.",
             "• Golden-Hour Acceleration: Cut 1930 / SCORES / takedown packet prep from ~45 minutes to < 2 minutes.",
             "• Investor Capability & AI Safety: > 85% pilot user accuracy identifying @valid handles; 0% ungrounded/hallucinated stock targets in Responsible AI Q&A."
         ], bg=LIGHT_BLUE, accent=NAVY, tsize=13.5, bsize=11.5)
add_notes(s10, "By the Finale, we aim to present live telemetry from a 200-user synthetic campus pilot proving sub-8-second latency, zero-hallucination AI compliance, and @valid comprehension gains.")


# --- SLIDE 11: THANK YOU ---
s11 = prs.slides.add_slide(blank_layout)
set_bg(s11, NAVY)
for i, col in enumerate([SAFFRON, WHITE, GREEN]):
    st = s11.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.45 + i * 0.12), Inches(0.75), Inches(0.09), Inches(6.0))
    st.fill.solid()
    st.fill.fore_color.rgb = col
    st.line.fill.background()

tb_ty = s11.shapes.add_textbox(Inches(1.2), Inches(1.55), Inches(11.1), Inches(4.6))
tf_ty = tb_ty.text_frame
tf_ty.word_wrap = True
p = tf_ty.paragraphs[0]
p.text = "Thank You"
p.font.name, p.font.size, p.font.bold, p.font.color.rgb = FONT, Pt(48), True, SAFFRON
p.space_after = Pt(10)

p = tf_ty.add_paragraph()
p.text = "Surakshit Niveshak, Sashakt Bharat"
p.font.name, p.font.size, p.font.bold, p.font.color.rgb = FONT, Pt(26), True, WHITE
p.space_after = Pt(14)

p = tf_ty.add_paragraph()
p.text = "NiveshPrahari — Responsible AI & Real-Time Fraud Protection at the Point of Persuasion"
p.font.name, p.font.size, p.font.color.rgb = FONT, Pt(16), RGBColor(219, 234, 254)
p.space_after = Pt(28)

p = tf_ty.add_paragraph()
p.text = (
    "Contact: [Enter Team Email]   |   Demo: [GitHub / Streamlit Link]   |   Institution: [College Name]\n"
    "Sources: SEBI Investor Survey 2025; SEBI PR 64/2025 & 50/2026; SEBI Circulars Feb 26 & May 5, 2026; "
    "SEBI Reg. 16C; IT Amendment Rules 2026; MHA/I4C H1 2026; CDSL/NSDL Nov 2026; WEF-BCG 2026."
)
p.font.name, p.font.size, p.font.color.rgb = FONT, Pt(10.5), RGBColor(209, 213, 219)
add_notes(s11, "Thank you, jury. Don't ask 12 crore new Indian investors to become deepfake forensics experts—give every Indian investor a NiveshPrahari inside the chat they already use.")

out = "NiveshPrahari_Theme3_NISM_Ideathon_2026.pptx"
prs.save(out)
print(f"Saved: {out}")