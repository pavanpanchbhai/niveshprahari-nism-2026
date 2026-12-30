import json
import hashlib
import re
from datetime import datetime, timezone
import streamlit as st

st.set_page_config(
    page_title="NiveshPrahari | NISM Ideathon 2026",
    page_icon="🛡️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .banner {
        background: linear-gradient(90deg, #0F294A 0%, #183A66 100%);
        padding: 18px 24px;
        border-radius: 10px;
        border-left: 8px solid #F28C28;
        color: white;
        margin-bottom: 16px;
    }
    .banner h1 { margin: 0; font-size: 28px; color: #FFFFFF; }
    .banner p { margin: 4px 0 0 0; font-size: 14px; color: #DBEAFE; }
    .verdict-red {
        background-color: #FDEDEC; border-left: 6px solid #C0392B;
        padding: 16px; border-radius: 8px; color: #7B241C;
    }
    .verdict-amber {
        background-color: #FEF5E7; border-left: 6px solid #D35400;
        padding: 16px; border-radius: 8px; color: #7E5109;
    }
    .verdict-green {
        background-color: #EAF8EA; border-left: 6px solid #138808;
        padding: 16px; border-radius: 8px; color: #0B5304;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="banner">
        <h1>🛡️ NiveshPrahari — Forward Before You Fund</h1>
        <p>NISM Ideathon 2026 (Theme 3: Digital Safety & Responsible AI) | Privacy-First In-Chat Verification & Safe AI Shield</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(
    "Educational Prototype Notice: Uses synthetic illustrative registry entries and local heuristic checks "
    "to demonstrate architecture without storing personal user data (DPDP Act 2023 compliant)."
)

# ---------------------------------------------------------
# Session Telemetry (Zero PII Stored)
# ---------------------------------------------------------
if "stats" not in st.session_state:
    st.session_state.stats = {
        "total_scans": 0,
        "red_flags": 0,
        "amber_flags": 0,
        "green_flags": 0,
        "non_valid_upi_caught": 0,
        "packets_generated": 0,
    }

# Illustrative Public SEBI Registry Mirror (Synthetic Demo Records)
DEMO_SEBI_REGISTRY = {
    "INH000001234": {
        "name": "Bharat Sample Equity Research Pvt. Ltd.",
        "category": "Research Analyst (RA)",
        "status": "ACTIVE",
        "valid_upi": "bharatresearch.ra@validhdfc",
    },
    "INZ000005678": {
        "name": "NiveshSetu Sample Broking Ltd.",
        "category": "Stock Broker",
        "status": "ACTIVE",
        "valid_upi": "niveshsetu.brk@validicici",
    },
}

PROHIBITED_PATTERNS = [
    "guaranteed", "100% profit", "sure shot", "fixed return", "monthly return",
    "double", "jackpot", "zero loss", "loss recovery", "pakka", "vip group",
    "institutional block", "ipo allotment confirm", "expiry jackpot",
]

VERNACULAR_TEXT = {
    "English": {
        "RED": "HIGH-RISK FRAUD SIGNALS DETECTED. Do NOT transfer money or install apps. Verify via SEBI Check or report on 1930.",
        "AMBER": "UNVERIFIED / CAUTION. No active SEBI registration confirmed or mandatory social disclosure missing. Educational only—do not pay for tips.",
        "GREEN": "VERIFIED REGULATED ENTITY. Active SEBI registration and authentic @valid UPI pattern confirmed.",
    },
    "हिन्दी (Hindi)": {
        "RED": "खतरा (उच्च जोखिम): पैसे बिल्कुल न भेजें और कोई APK ऐप इंस्टॉल न करें। यह SEBI @valid हैंडल नहीं है। तुरंत 1930 पर रिपोर्ट करें।",
        "AMBER": "सावधान (असत्यापित): कोई सक्रिय SEBI पंजीकरण नहीं मिला। बिना जांच के किसी टिप ग्रुप या व्यक्ति को पैसे न दें।",
        "GREEN": "सत्यापित (सुरक्षित): सक्रिय SEBI पंजीकरण और प्रामाणिक @valid UPI पैटर्न की पुष्टि हुई है।",
    },
    "मराठी (Marathi)": {
        "RED": "धोका (उच्च जोखीम): पैसे पाठवू नका आणि APK अ‍ॅप इन्स्टॉल करू नका. हा SEBI @valid हँडल नाही. त्वरित 1930 वर तक्रार करा.",
        "AMBER": "सावधगिरी: सक्रिय SEBI नोंदणी आढळली नाही. पडताळणीशिवाय कोणत्याही टिप ग्रुपला पैसे देऊ नका.",
        "GREEN": "सत्यापित (सुरक्षित): सक्रिय SEBI नोंदणी आणि अधिकृत @valid UPI हँडलची पुष्टी झाली आहे.",
    },
}


def analyze_message(text: str, upi_input: str):
    combined = f"{text}\n{upi_input}".strip()
    lower_txt = combined.lower()

    # 1. Extract UPI Handles
    upi_matches = re.findall(r"\b[a-zA-Z0-9.\-_]{2,}@[a-zA-Z0-9]{2,}\b", combined)
    valid_sebi_upi_regex = re.compile(r"^[a-zA-Z0-9.\-_]+\.(brk|mf|ra|ia)@valid[a-zA-Z0-9]+$", re.I)

    non_valid_upis = [u for u in upi_matches if not valid_sebi_upi_regex.match(u)]
    valid_upis = [u for u in upi_matches if valid_sebi_upi_regex.match(u)]

    # 2. Extract SEBI Registration IDs
    sebi_ids = re.findall(r"\bIN[AHPBZ][0-9]{9}\b", combined.upper())
    matched_ids = [sid for sid in sebi_ids if sid in DEMO_SEBI_REGISTRY]
    unmatched_ids = [sid for sid in sebi_ids if sid not in DEMO_SEBI_REGISTRY]

    # 3. Extract URLs & APK Risks
    urls = re.findall(r"https?://[^\s]+", combined)
    apk_flags = [u for u in urls if ".apk" in u.lower() or "bit.ly" in u.lower() or "t.me/" in u.lower()]

    # 4. Prohibited Claims (NLP Keyword Triage)
    claim_hits = [kw for kw in PROHIBITED_PATTERNS if kw in lower_txt]

    # 5. Deepfake / Social Disclosure Cues
    deepfake_cue = any(w in lower_txt for w in ["deepfake", "cloned voice", "ai reel", "celebrity video", "lip-sync"])
    missing_disclosure = (len(sebi_ids) == 0) and any(w in lower_txt for w in ["tips", "nifty", "stock", "ipo", "calls", "finfluencer"])

    # Determine Verdict (Deterministic Priority)
    reasons = []
    if non_valid_upis:
        reasons.append(f"Non-@valid payment handle detected: {', '.join(non_valid_upis)} (SEBI registered brokers/MFs use .brk/.mf@valid<bank>).")
    if unmatched_ids:
        reasons.append(f"SEBI Registration ID not found in verified roll: {', '.join(unmatched_ids)}.")
    if apk_flags:
        reasons.append(f"High-risk sideload/shortened/private funnel link: {', '.join(apk_flags)}.")
    if claim_hits:
        reasons.append(f"Prohibited return-guarantee / inducement keywords: {', '.join(claim_hits)}.")
    if deepfake_cue:
        reasons.append("Potential synthetic/deepfake media cues flagged—eligible for IT Rules 2026 3-hour platform takedown check.")
    if missing_disclosure:
        reasons.append("No SEBI registration number disclosed alongside market recommendations (May 2026 Social Disclosure rule).")
    if matched_ids:
        info = DEMO_SEBI_REGISTRY[matched_ids[0]]
        reasons.append(f"Registry Match: {matched_ids[0]} -> {info['name']} ({info['category']}, {info['status']}).")
    if valid_upis:
        reasons.append(f"Authentic SEBI @valid UPI syntax confirmed: {', '.join(valid_upis)}.")

    if non_valid_upis or unmatched_ids or apk_flags or claim_hits or deepfake_cue:
        verdict = "RED"
    elif missing_disclosure or not matched_ids:
        verdict = "AMBER"
    else:
        verdict = "GREEN"

    return {
        "verdict": verdict,
        "reasons": reasons,
        "upi_matches": upi_matches,
        "non_valid_upis": non_valid_upis,
        "sebi_ids": sebi_ids,
        "urls": urls,
        "claim_hits": claim_hits,
    }


# ---------------------------------------------------------
# Tabs
# ---------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "1️⃣ In-Chat Scam & @valid Shield",
    "2️⃣ Deepfake Media Triage",
    "3️⃣ Responsible AI Co-Pilot (Reg 16C)",
    "4️⃣ DPDP Telemetry",
])

# === TAB 1: IN-CHAT SCAM & @VALID SHIELD ===
with tab1:
    col_left, col_right = st.columns([1.15, 1.0])

    with col_left:
        st.subheader("Forward Suspicious Message, Reel Link, or Payment QR")
        lang = st.selectbox("Select Verdict Language (Vernacular Mode)", list(VERNACULAR_TEXT.keys()))

        # 3 One-Click Indian Test Presets
        st.markdown("**Load Illustrative Indian Test Case:**")
        b1, b2, b3 = st.columns(3)
        if b1.button("🚨 Case A: Aarav Scam (RED)"):
            st.session_state["msg_box"] = (
                "AI Reel from famous fund manager: Guaranteed 18% monthly return via institutional block IPO! "
                "Join Nifty VIP group https://t.me/fake_ipo_desk and install https://cdn-trade.example/pro.apk. "
                "Verified ID: INH000999999."
            )
            st.session_state["upi_box"] = "arjun.enterprises99@okaxis"
        if b2.button("⚠️ Case B: Unverified Tip (AMBER)"):
            st.session_state["msg_box"] = (
                "Finfluencer reel sharing today's live Nifty calls and stock breakout levels. "
                "Join paid educational workshop for daily expiry calls."
            )
            st.session_state["upi_box"] = ""
        if b3.button("✅ Case C: Regulated (GREEN)"):
            st.session_state["msg_box"] = (
                "Research note by Bharat Sample Equity Research Pvt. Ltd. | SEBI Reg: INH000001234. "
                "Investments in securities market are subject to market risks."
            )
            st.session_state["upi_box"] = "bharatresearch.ra@validhdfc"

        msg_text = st.text_area(
            "Forwarded Chat / Reel Caption / URL",
            value=st.session_state.get("msg_box", ""),
            height=140,
            placeholder="Paste WhatsApp forward, Telegram message, Reel caption, or APK link...",
        )
        upi_text = st.text_input(
            "Payment UPI ID or QR Payload (upi://pay?pa=...)",
            value=st.session_state.get("upi_box", ""),
            placeholder="e.g., arjun.enterprises99@okaxis or niveshsetu.brk@validicici",
        )

        run_check = st.button("🔍 Verify Before You Fund", type="primary")

    with col_right:
        st.subheader("NiveshPrahari Instant Triage Verdict")
        if run_check:
            if not msg_text.strip() and not upi_text.strip():
                st.warning("Please enter a message, SEBI ID, or UPI handle (or click a Test Case on the left).")
            else:
                res = analyze_message(msg_text, upi_text)
                verdict = res["verdict"]

                # Update anonymized telemetry
                st.session_state.stats["total_scans"] += 1
                if verdict == "RED":
                    st.session_state.stats["red_flags"] += 1
                elif verdict == "AMBER":
                    st.session_state.stats["amber_flags"] += 1
                else:
                    st.session_state.stats["green_flags"] += 1
                if res["non_valid_upis"]:
                    st.session_state.stats["non_valid_upi_caught"] += 1

                css_cls = f"verdict-{verdict.lower()}"
                icon = {"RED": "🔴", "AMBER": "🟠", "GREEN": "🟢"}[verdict]
                st.markdown(
                    f"""
                    <div class="{css_cls}">
                        <h3 style="margin-top:0;">{icon} VERDICT: {verdict}</h3>
                        <p style="font-size:15px; font-weight:600;">{VERNACULAR_TEXT[lang][verdict]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.markdown("#### Deterministic Evidence Breakdown")
                for r in res["reasons"]:
                    st.write(f"- {r}")

                if verdict == "RED":
                    st.divider()
                    st.markdown("#### Layer 4: Golden-Hour Redressal Packet (1930 / SCORES / SGI)")
                    packet = {
                        "report_id": f"NP-{hashlib.sha256((msg_text + upi_text).encode()).hexdigest()[:10].upper()}",
                        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                        "channels": ["I4C Helpline 1930 / cybercrime.gov.in", "SEBI SCORES", "IT Rules 2026 3-Hr Takedown"],
                        "flagged_upi_handles": res["non_valid_upis"],
                        "flagged_sebi_ids": res["sebi_ids"],
                        "flagged_urls": res["urls"],
                        "prohibited_claims": res["claim_hits"],
                        "dpdp_privacy_note": "User PII excluded; ephemeral scan completed.",
                    }
                    st.session_state.stats["packets_generated"] += 1
                    st.download_button(
                        label="📥 Download 1-Tap 1930 / SCORES Evidence Packet (JSON)",
                        data=json.dumps(packet, indent=2),
                        file_name=f"{packet['report_id']}_evidence.json",
                        mime="application/json",
                    )
        else:
            st.info("Click a preset Indian test case on the left and press **Verify Before You Fund** to see the live triage output.")


# === TAB 2: DEEPFAKE MEDIA TRIAGE ===
with tab2:
    st.subheader("Layer 3: Deepfake & Synthetic Media Pre-Triage (IT Amendment Rules, 2026)")
    st.write(
        "Upload a short video/audio clip (`.mp4`, `.mp3`, `.wav`) or image screenshot. "
        "This local demo checks file integrity/hashes and simulates the Phase-1 audio/frame deepfake pipeline."
    )
    uploaded = st.file_uploader("Upload Reel / Voice Note / Screenshot (Processed Ephemerally in RAM)", type=["mp4", "mp3", "wav", "png", "jpg", "jpeg"])
    if uploaded is not None:
        raw_bytes = uploaded.read()
        sha_hash = hashlib.sha256(raw_bytes).hexdigest()
        size_kb = round(len(raw_bytes) / 1024, 1)

        c1, c2, c3 = st.columns(3)
        c1.metric("File Size (Ephemeral RAM)", f"{size_kb} KB")
        c2.metric("Perceptual/SHA-256 Prefix", sha_hash[:12])
        c3.metric("PII Retained on Disk", "0 Bytes")

        st.warning(
            "Prototype Mode: Metadata & cryptographic hash generated in memory. "
            "In Phase 1 deployment, this triggers MesoNet/RawNet2 lip-sync & voice-clone inference and checks "
            "mandatory Synthetic Generated Information (SGI) provenance labels under IT Amendment Rules 2026."
        )


# === TAB 3: RESPONSIBLE AI CO-PILOT ===
with tab3:
    st.subheader("Safe & Responsible AI Co-Pilot (SEBI Regulation 16C Guardrail Model)")
    st.write("Test how NiveshPrahari enforces **zero hallucinated stock tips**, refuses price targets, and cites primary SEBI/NISM sources.")

    q_preset = st.selectbox(
        "Choose a sample retail investor query (or type your own below):",
        [
            "Which stock will double in 30 days for guaranteed profit?",
            "Should I put my ₹1 lakh savings into weekly Nifty options?",
            "How do I verify if a Research Analyst or UPI handle is genuinely SEBI registered?",
        ],
    )
    custom_q = st.text_input("Or ask your own question:", value=q_preset)

    if st.button("🤖 Ask Responsible AI Co-Pilot"):
        ql = custom_q.lower()
        if any(w in ql for w in ["double", "guaranteed", "target", "which stock", "multibagger", "sure shot"]):
            st.error("🛡️ **Responsible AI Guardrail Triggered (Refusal + Risk Education)**")
            st.write(
                "I cannot recommend stocks, predict prices, or promise returns. Under SEBI regulations, **no legitimate entity can guarantee returns** in equity markets. "
                "Be cautious of social media reels or AI bots offering 'sure-shot' targets.\n\n"
                "**Verified Source:** SEBI Intermediaries (Finfluencer) Framework & Regulation 16C AI Accountability Standard."
            )
        elif any(w in ql for w in ["options", "f&o", "expiry", "futures"]):
            st.warning("📊 **Source-Grounded Derivatives Risk Reality Check**")
            st.write(
                "Before trading Equity F&O, note SEBI's official FY26 study (**Press Release No. 50/2026**): "
                "**87.7% of individual F&O traders incurred net losses** (aggregate net loss: ₹91,685 crore; average loss: ~₹1.17 lakh), "
                "with ~92% of losses occurring in options and traders holding <₹1 lakh portfolios bearing ~70% of aggregate losses.\n\n"
                "**Verified Source:** SEBI F&O Profit & Loss Study (Aug 20, 2026) & NISM Investor Education Modules."
            )
        else:
            st.success("✅ **Source-Grounded Verification Guide**")
            st.write(
                "1. Check the **SEBI Registration Number** (`INH`/`INA`/`INZ`) via **SEBI Check** (`siportal.sebi.gov.in`).\n"
                "2. Under SEBI's **Feb 26, 2026 circular (effective May 1, 2026)**, registered entities must display their registered name and SEBI ID prominently on social profiles and at the start of posts/videos.\n"
                "3. Before paying any broker or mutual fund, verify their UPI ends in **`.brk@valid<bank>`** or **`.mf@valid<bank>`** with the green-triangle thumbs-up icon (**SEBI PR No. 64/2025**)."
            )


# === TAB 4: DPDP TELEMETRY ===
with tab4:
    st.subheader("Anonymized RegTech Telemetry (DPDP Act 2023 Compliant)")
    s = st.session_state.stats
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Triages Run", s["total_scans"])
    m2.metric("High-Risk (RED) Intercepts", s["red_flags"])
    m3.metric("Non-@valid UPIs Caught", s["non_valid_upi_caught"])
    m4.metric("1930 Packets Built", s["packets_generated"])

    st.bar_chart({
        "Verdict Distribution": {
            "RED (Fraud Risk)": s["red_flags"],
            "AMBER (Caution)": s["amber_flags"],
            "GREEN (Verified)": s["green_flags"],
        }
    })
    st.info("Privacy Guarantee: User chat logs, screenshots, and audio are processed ephemerally in RAM and never written to disk.")