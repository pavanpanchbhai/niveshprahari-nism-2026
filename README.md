# 🛡️ NiveshPrahari — Forward Before You Fund

**NISM Ideathon 2026 Submission | Theme 3: Digital Safety and Responsible AI**

> _A vernacular, privacy-first in-chat AI & `@valid` RegTech shield that intercepts deepfake and AI-enabled investment frauds, enforces source-grounded Responsible AI guardrails, and streamlines golden-hour reporting before money leaves a retail investor’s account._

---

## 📌 Problem Context (India, 2026)

India’s retail securities ecosystem has scaled rapidly to **24.65 crore total demat accounts** (~12.2 crore unique investors by FY26), yet digital safety and financial literacy lag behind:

- **High Cyber-Financial Losses:** India recorded **12.71+ lakh financial cyber-fraud complaints** and **>₹10,178.97 crore** in reported losses during **H1 2026 (Jan–Jun 2026)**, with only **~29% (₹2,968.85 crore)** frozen under bank liens (MHA / I4C).
- **Finfluencer & Knowledge Gap:** **62%** of Indian investors rely on finfluencers and digital peer groups, **21%** recognize SEBI as a regulator (vs. 73% for RBI), and only **36%** of active investors hold moderate-to-high market knowledge (SEBI Investor Survey, 2025).
- **Pull vs. Push Friction:** SEBI’s **Validated UPI (`@valid`)** and **`SEBI Check`** (Oct 2025) handled ₹2.95+ lakh crore in broker receipts, yet victims groomed inside WhatsApp, Telegram, and Instagram Reels rarely exit their chats to verify credentials manually before entering a UPI PIN.
- **Ungrounded Retail AI Risk:** Retail investors increasingly trust unverified AI chatbots for stock picks—contradicting SEBI’s **Regulation 16C** AI accountability principles and contributing to speculative losses (87.7% of individual F&O traders incurred net losses in FY26; ₹91,685 crore aggregate).

---

## 💡 Solution Overview: 4-Layer Architecture

**NiveshPrahari** brings verification _in-situ_ to WhatsApp, Telegram, and Android Share-Sheet across **7 Indian languages** (text + plain-language audio):

1. **Layer 1 — Zero-Friction Ingestion:** Accepts forwarded Instagram/YouTube Reels, WhatsApp screenshots, voice notes, `.apk` URLs, UPI QRs, and investor AI queries.
2. **Layer 2 — Deterministic Regulatory Verification _(Zero AI Hallucination)_:**
   - **Payment Shield:** Parses `upi://pay` strings and bank/IFSC details to verify SEBI `@valid` taxonomy (`.brk@valid<bank>`, `.mf@valid<bank>`).
   - **Registry Matcher:** Extracts `INH`/`INA`/`INZ` IDs via OCR/regex and verifies against public SEBI intermediary rolls and **May 2026 social-media disclosure rules**.
3. **Layer 3 — Responsible AI & Synthetic Media Triage:**
   - **Deepfake Shield:** Evaluates audio/lip-sync anomalies, scam-reel hashes, domain age, and prohibited return-guarantee phrases (_"fixed monthly returns," "sure-shot IPO block"_).
   - **Safe AI Co-Pilot (Reg. 16C Model):** Retrieval-Augmented Generation (RAG) locked strictly to primary SEBI/NISM/exchange filings—refuses stock price targets, flags FOMO biases, and cites verifiable sources.
4. **Layer 4 — Golden-Hour Redressal & DPDP Telemetry:**
   - Generates a **1-tap JSON/PDF Evidence Packet** formatted for **I4C Helpline `1930` / `cybercrime.gov.in`**, **SEBI SCORES**, and **IT Amendment Rules 2026 (3-hour deepfake takedowns)**.
   - Strips all PII under the **DPDP Act, 2023** (ephemeral RAM processing; zero media stored on disk).

---

## 📁 Repository Structure

```text
niveshprahari-nism-2026/
├── app.py                        # Live Streamlit prototype (4 tabs + 3 Indian test cases)
├── generate_theme3_deck.py       # Python script to generate editable 12-slide .pptx deck
├── NiveshPrahari_Slides.html     # Self-contained 12-slide browser presentation (Print-to-PDF)
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation
# niveshprahari-nism-2026
```
# niveshprahari-nism-2026
