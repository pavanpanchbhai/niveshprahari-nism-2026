# 🛡️ NiveshPrahari — Forward Before You Fund

**NISM Ideathon 2026 Submission | Theme 3: Digital Safety and Responsible AI**

> _A vernacular, privacy-first in-chat AI & `@valid` RegTech shield that intercepts deepfake and AI-enabled investment frauds, enforces source-grounded Responsible AI guardrails, and streamlines golden-hour reporting before money leaves a retail investor’s account._

---

## 📌 Problem Context (India, 2026)

India’s retail securities ecosystem has grown to **24.65 crore total demat accounts** (~12.2 crore unique investors by FY26), while AI-amplified cyber fraud has surged:

- **Cyber-Financial Losses:** **12.71+ lakh complaints** and **>₹10,178.97 crore** in reported losses in **H1 2026 (Jan–Jun 2026)**, with only **~29% (₹2,968.85 crore)** frozen under bank liens (MHA / I4C).
- **Finfluencer & Knowledge Gap:** **62%** of Indian investors rely on finfluencers and digital peers, **21%** recognize SEBI as regulator (vs. 73% RBI), and only **36%** of active investors hold moderate-to-high market knowledge (SEBI Investor Survey, 2025).
- **Pull vs. Push Friction:** SEBI’s **Validated UPI (`@valid`)** and **`SEBI Check`** (Oct 2025) handled ₹2.95+ lakh crore in broker receipts, yet victims groomed inside WhatsApp/Telegram/Reels rarely exit their chats to verify IDs manually before entering a UPI PIN.
- **Ungrounded Retail AI Risk:** Investors increasingly trust unverified AI chatbots for stock tips—contradicting SEBI’s **Regulation 16C** AI accountability standard and driving speculative losses (87.7% of individual F&O traders lost money in FY26; ₹91,685 crore aggregate).

---

## 💡 4-Layer Architecture

1. **Layer 1 — Zero-Friction Ingestion:** Accepts forwarded Reels, WhatsApp screenshots, voice notes, `.apk` links, UPI QRs, and AI queries across **7 Indian languages**.
2. **Layer 2 — Deterministic Regulatory Verification _(Zero AI Hallucination)_:** Parses `upi://pay` strings for SEBI `@valid` taxonomy (`.brk@valid<bank>`, `.mf@valid<bank>`) and matches `INH`/`INA`/`INZ` IDs against public SEBI rolls & **May 2026 social disclosure rules**.
3. **Layer 3 — Responsible AI & Synthetic Media Triage:** Evaluates deepfake cues, `.apk`/domain risks, prohibited return guarantees, and powers a **Reg. 16C Safe AI Co-Pilot** (strictly RAG-grounded in SEBI/NISM filings; refuses price targets).
4. **Layer 4 — Golden-Hour Redressal & DPDP Telemetry:** Builds a **1-tap `1930` / SCORES / IT Rules 2026 (3-hr takedown) JSON Evidence Packet** with zero PII stored on disk (DPDP Act, 2023 compliant).

---

## 📁 Repository Structure

```text
niveshprahari-nism-2026/
├── app.py                        # Live Streamlit prototype (4 tabs + 3 Indian test cases)
├── generate_theme3_deck.py       # Python script to generate editable 12-slide .pptx deck
├── NiveshPrahari_Slides.html     # Self-contained 12-slide browser presentation (Print-to-PDF)
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation & run guide
```

---

## ▶️ How to Run This Project (Step-by-Step Guide)

### Prerequisites

- **Python 3.9 or higher** installed ([python.org/downloads](https://www.python.org/downloads/) — _tick **"Add Python to PATH"** during Windows installation_).
- **Google Chrome or Microsoft Edge** (for viewing/exporting the HTML presentation).

---

### Step 1: Open the Project Folder in Terminal

Put all 5 files (`app.py`, `generate_theme3_deck.py`, `NiveshPrahari_Slides.html`, `requirements.txt`, `README.md`) into one folder named `niveshprahari-nism-2026`.

- **Windows (Command Prompt / PowerShell):**
  ```cmd
  cd path\to\niveshprahari-nism-2026
  ```
- **Mac / Linux (Terminal):**
  ```bash
  cd /path/to/niveshprahari-nism-2026
  ```

---

### Step 2: Install Required Packages

_(Recommended: create a virtual environment first, or install directly.)_

- **Option A — Direct Install (Fastest):**
  - **Windows:**
    ```cmd
    pip install -r requirements.txt
    ```
  - **Mac / Linux:**
    ```bash
    pip3 install -r requirements.txt
    ```

- **Option B — Using a Virtual Environment (Cleanest):**
  - **Windows:**
    ```cmd
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    ```
  - **Mac / Linux:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

---

### Step 3: Run the Live Prototype (`app.py`)

Start the Streamlit web application:

```bash
streamlit run app.py
```

_(If `streamlit` is not recognized, run `python -m streamlit run app.py` on Windows or `python3 -m streamlit run app.py` on Mac/Linux.)_

Your browser will automatically open **`http://localhost:8501`**.

#### How to Demo the Prototype in 60 Seconds:

1. **Tab 1 (`In-Chat Scam & @valid Shield`):**
   - Select a verdict language (**English**, **हिन्दी**, or **मराठी**).
   - Click **🚨 Case A: Aarav Scam (RED)** → click **🔍 Verify Before You Fund** → inspect the RED alert, non-`@valid` UPI flag, and download the **1-Tap `1930` / SCORES Evidence Packet (`.json`)**.
   - Test **⚠️ Case B (AMBER)** and **✅ Case C (GREEN)** to show all three regulatory states.
2. **Tab 2 (`Deepfake Media Triage`):** Upload any `.mp4`, `.mp3`, `.wav`, `.png`, or `.jpg` file to show ephemeral RAM hashing (0 bytes stored on disk).
3. **Tab 3 (`Responsible AI Co-Pilot`):** Ask _"Which stock will double in 30 days?"_ to trigger the **Reg. 16C Safe Refusal**, or test the F&O / SEBI verification queries.
4. **Tab 4 (`DPDP Telemetry`):** View live anonymized session metrics and verdict breakdown chart.

---

### Step 4: Generate the Editable PowerPoint Deck (`.pptx`)

Run the slide generator script:

```bash
python generate_theme3_deck.py
```

_(Use `python3 generate_theme3_deck.py` on Mac/Linux.)_

- **Output:** Creates **`NiveshPrahari_Theme3_NISM_Ideathon_2026.pptx`** (12 slides, 16:9 widescreen, native bar/column charts, and speaker notes).
- **Before Submitting:** Open the `.pptx` in PowerPoint or Google Slides and replace all `[Bracketed]` placeholders on **Slide 1 (Title)** and **Slide 12 (Thank You)** with your team, college, and full-time faculty mentor details.

> **No Python Installed? (Browser Alternative via Google Colab):**
> Open [colab.research.google.com](https://colab.research.google.com) → **New Notebook** → run `!pip install python-pptx` in Cell 1 → paste `generate_theme3_deck.py` in Cell 2 and run → download `NiveshPrahari_Theme3_NISM_Ideathon_2026.pptx` from the left Files panel.

---

### Step 5: Export Instant 12-Slide PDF (`NiveshPrahari_Slides.html`)

If you want a crisp 12-page PDF deck without opening PowerPoint:

1. Edit the `[Bracketed]` team/mentor details inside `NiveshPrahari_Slides.html` using any text editor and save.
2. **Double-click `NiveshPrahari_Slides.html`** to open it in Chrome or Edge.
3. Click the orange **`🖨️ Save All 12 Slides as PDF`** button at the top.
4. In the Print window, set:
   - **Destination:** `Save as PDF`
   - **Margins:** `None`
   - **Options:** Tick **`Background graphics`** (ON)
5. Click **Save**.

---

## 🛠️ Troubleshooting Common Errors

| Issue                                 | Fix                                                                                                              |
| :------------------------------------ | :--------------------------------------------------------------------------------------------------------------- |
| `'pip' is not recognized`             | Run `python -m pip install -r requirements.txt` instead.                                                         |
| `'streamlit' is not recognized`       | Run `python -m streamlit run app.py` (or `python3 -m streamlit run app.py`).                                     |
| `PermissionError` when saving `.pptx` | Close `NiveshPrahari_Theme3_NISM_Ideathon_2026.pptx` in PowerPoint first, then re-run `generate_theme3_deck.py`. |
| Colors missing in PDF from HTML       | In Chrome/Edge Print dialog, expand **More settings** and turn **Background graphics = ON**.                     |

---

## 🧪 Built-In Illustrative Demo Cases (in `app.py`)

_(All sample entity names, registration IDs, and UPI handles below are synthetic/illustrative for safe demonstration.)_

| Test Case  | Scenario Tested                                                        |   Verdict    | Signals Caught                                                                                   |
| :--------- | :--------------------------------------------------------------------- | :----------: | :----------------------------------------------------------------------------------------------- |
| **Case A** | Deepfake Reel + Telegram VIP + `.apk` + `arjun.enterprises99@okaxis`   |  🔴 **RED**  | Non-`@valid` UPI, unmatched ID `INH000999999`, `.apk` link, guarantee claim + `1930` JSON packet |
| **Case B** | Unregistered finfluencer workshop offering live Nifty expiry calls     | 🟠 **AMBER** | Missing May 2026 SEBI registration disclosure; educational caution                               |
| **Case C** | Mock registered analyst `INH000001234` + `bharatresearch.ra@validhdfc` | 🟢 **GREEN** | Active synthetic registry match + authentic `@valid` syntax                                      |

---

## ⚖️ Regulatory & Privacy Alignment

- **SEBI Validated UPI (`@valid`) & `SEBI Check`** — _Press Release No. 64/2025 (Oct 1, 2025)_
- **SEBI Social Media Registration Disclosure** — _Circular `HO/(79)2026-MIRSD-PODMMC` (Feb 26, 2026; eff. May 1, 2026)_
- **SEBI (Intermediaries) Regulation 16C** — _AI/ML Output Accountability (2025–2026)_
- **SEBI AI Cyber Security Advisory** — _Circular `HO/13/19/12(1)2026-ITD-1_CIMGI/10873/2026` (May 5, 2026)_
- **IT (Intermediary Guidelines) Amendment Rules, 2026** — _Synthetic Content Labeling & 3-Hour Takedowns (Feb 10, 2026)_
- **Digital Personal Data Protection (DPDP) Act, 2023** — _Ephemeral RAM processing & zero PII persistence_

---

## 👥 Team & Institution Details

- **Team Name:** `[Enter Team Name]`
- **Institution:** `[Enter College / University Name]`
- **Student Members (Full-Time UG/PG):**
  - `[Member 1]` — `[Role, e.g., AI & Deepfake Triage]`
  - `[Member 2]` — `[Role, e.g., Backend & @valid Parser]`
  - `[Member 3]` — `[Role, e.g., Regulatory & Policy Design]`
  - `[Member 4]` — `[Role, e.g., Indic UX & Pilot Operations]`
- **Faculty Mentor (Full-Time Faculty):** `[Prof. Name, Department]`

---

## 📜 Competition & Intellectual Property Notice

This project is an original submission created exclusively for **NISM Ideathon 2026**. In accordance with the official competition terms and conditions, this work has not been submitted to any other competition or platform, contains no third-party copyrighted materials, and adheres strictly to ethical, non-defamatory, and verifiable standards.
