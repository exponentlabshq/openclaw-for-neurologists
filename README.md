# OpenClaw for Neurologists

### A 255-line AI that sees your screen and talks to you — built from scratch, explained in neuroscience.

![Building an AI From Scratch: A Visual Bridge (Neurology ↔ AI) — Understanding AI through the lens of intraoperative neuromonitoring. The infographic shows 12 panels: a hero header with the key stats (255 lines, 1 conversation, 4 technologies), the demo capabilities mapped to IONM equivalents, the nervous system architecture with afferent/efferent pathways, three critical neural circuits (sensory gating, efference copy, prepulse inhibition), used vs. not-used technology comparison, the build process roadmap from baseline to implementation, KL divergence visualized as bell curve shifts, Brian's conversation mapped as a timeline with maximum KL divergence at the alarm moment, IONM-to-AI comparison tables, the Rosetta Stone translation table, clinical scenarios as icons, and the closing visual: a bridge with the text "The gap is a translation."](openclaw-for-neurologists-infographic-readme.jpeg)

*The full interactive version of this infographic (with animations, charts, and scroll effects) is at `04-for-neurologists/infographic/neurology-ai.html` — double-click to open in your browser.*

---

## "I've Heard of OpenClaw. What Is It? And Why Should I Care?"

### A section specifically for neurologists like Brian.

Imagine you're setting up for a complex spine case. The surgeon is planning a multi-level fusion with decompression. There's risk to the cord and nerve roots. You need to monitor SSEPs, MEPs, free-run EMG, and triggered EMG. You'll use your Cadwell or Natus system — a machine with hundreds of thousands of lines of embedded software, a rack of amplifiers, a tangle of electrode cables, proprietary protocols, and a certification process that took you years to complete.

Now imagine a colleague walks in and says: *"I built a thing that does neuromonitoring."*

You'd be skeptical. Rightly so. "What hardware? What stimulation protocols? What alarm criteria? Is it FDA-cleared? Who validated it?"

Then they show you: it's a stethoscope and a reflex hammer. They're checking patellar reflexes and plantar responses every few minutes during the case. No amplifiers. No electrodes. No software. Just a basic neurological exam, performed repeatedly, in real time.

Is it IONM? No. It's not even close to the full capability of your monitoring suite. But does it follow the *same fundamental paradigm*? Absolutely:

```
Acquire a signal → Compare to baseline → Report if something changed
```

The stethoscope and reflex hammer aren't a replacement for your Cadwell. They're the *paradigm* of your Cadwell, stripped down to the point where anyone with a medical degree can understand exactly what's happening, how it works, and what the risks are.

**That is what this repo is.**

---

### So what is OpenClaw, actually?

**OpenClaw** (now called **VisionClaw**) is the Cadwell machine in this analogy. It's a full-featured AI platform:

- A complete **iOS application** written in Swift (Apple's programming language), with ~5,000+ lines of code
- Designed for **Meta Ray-Ban smart glasses** — you put on glasses with a camera, tap a button, and an AI that sees what you see responds in real time via voice
- Powered by **Google Gemini** — Google's AI model that processes vision and audio simultaneously
- Connected to a **gateway server with 56+ tools** — it can search the web, send messages, control smart home devices, manage lists, and more
- Uses **WebRTC and TURN relay servers** — complex networking infrastructure for streaming video between devices
- Deployed via **TestFlight** — Apple's system for distributing apps before they hit the App Store

If you're a software engineer, VisionClaw is impressive. If you're a neurologist, it might as well be written in Sumerian. You can't inspect it. You can't understand what it's doing with your data. You can't verify its security posture. You can't modify it. You have to trust it the way a patient trusts you — based on credentials and reputation, not personal verification.

That trust model works in medicine because of licensing, malpractice law, peer review, and decades of institutional accountability.

It does not yet work in AI.

---

### Why this repo exists for you, specifically

Here's a clinical scenario that will feel familiar:

You're a neurophysiologist. A referring surgeon asks you to monitor a case. The surgeon doesn't need to understand how your IONM machine works internally — the amplifier gain stages, the digital signal processing algorithms, the stimulation artifact rejection techniques. But the surgeon *does* need to understand the paradigm:

- "You're going to stimulate the motor cortex and measure the muscle response."
- "If the amplitude drops more than 50%, I'm going to tell you."
- "If I say stop, you stop."

The surgeon doesn't need the platform. The surgeon needs the paradigm.

**You are the surgeon in this scenario. This repo gives you the paradigm.**

We took VisionClaw's core concept — *an AI that sees and hears in real time and speaks back* — and rebuilt it from scratch using the simplest possible tools. No iOS. No Swift. No glasses. No Gemini. No WebRTC. No gateway. Just:

- A **screenshot** every 5 seconds (the visual signal)
- A **microphone** always listening (the auditory signal)
- An **AI model** processing both and responding with voice (the cortex)
- A **speaker** playing back the response (the motor output)

255 lines of code. Two software dependencies. One network connection. One API key.

You can read every line. You can understand every data flow. You can verify exactly what leaves your computer and where it goes. You can modify it — change the AI's personality, change its voice, change how often it looks at your screen — by editing plain English text inside the file.

---

### The neurology of why this matters

Think about how you learned neuroanatomy.

You didn't start with a 3T MRI of a living brain, trying to parse cortical folding patterns and white matter tracts in real time. You started with a **cadaver dissection**. You held a fixed brain in your hands. You identified the central sulcus with your fingers. You traced the corticospinal tract from motor cortex through the internal capsule, down through the cerebral peduncle, across the pyramidal decussation, and into the lateral corticospinal tract in the spinal cord.

You learned the anatomy by *stripping away everything except the structure that mattered.*

The MRI came later. The functional imaging came later. The clinical correlation came later. But first, you held the thing in your hands and followed the pathway.

This repo is the cadaver dissection.

VisionClaw is the 3T MRI — powerful, high-resolution, clinically useful, but opaque to someone who hasn't done the anatomy first. This repo lets you hold the brain in your hands. You can follow the pathway:

1. **Microphone captures audio** → this is the electrode picking up the signal
2. **Audio streams over a WebSocket to an AI model** → this is the signal traveling along the nerve
3. **The model processes audio + screenshot together** → this is cortical integration
4. **The model generates spoken audio** → this is the motor command
5. **The speaker plays the response** → this is the muscle contraction

You can trace this pathway the way you'd trace a corticospinal tract. Input to output. Sensor to effector. And because it's 255 lines, you can see *every synapse*.

---

### The fear you have — and why it's the right fear, handled the right way

You've heard about AI tools. You've heard colleagues mention Cursor, Claude, Copilot. Maybe someone showed you a demo and you thought: *that's impressive, but what is it actually doing with my data? What can it see? Who has access? What's the attack surface?*

That fear is clinically appropriate. It's the same instinct that makes you check electrode impedances before a case, verify stimulation parameters before delivering current, and confirm laterality before the surgeon makes an incision. **Verify before you trust.**

The problem with VisionClaw — and with most AI platforms — is that verification requires expertise you don't have. You can't audit 5,000 lines of Swift. You can't evaluate WebRTC security. You can't assess whether a TURN relay server is logging your video stream.

This repo solves that problem by **being small enough to audit.** The entire program is 255 lines. The security document (`05-security-and-trust/SECURITY-FOR-CLINICIANS.md`) explains every data flow in plain language. There is one network connection to one vendor (OpenAI). The attack surface is: your API key and whatever is on your screen.

You can verify this yourself. It would take you about 10 minutes. That's the point.

---

### What this repo is — and is not

**This repo IS:**
- A working AI assistant you can run on your Mac right now
- A learning tool that explains AI concepts in neurophysiology terms
- A demonstration of how AI coding assistants (Claude) build software
- An auditable, transparent system you can verify and modify
- A bridge from "I've heard of OpenClaw" to "I understand the paradigm"

**This repo is NOT:**
- A medical device
- A clinical tool
- A replacement for VisionClaw or any other platform
- HIPAA-compliant (do not use with patient data on screen)
- A production system — it's a learning tool and a proof of concept

It is the reflex hammer. Not the Cadwell. But once you understand what the reflex hammer does, the Cadwell makes sense.

---

## What This Contains

1. **A working AI assistant** (255 lines of Python) that sees your screen and speaks to you in real time
2. **The origin story** of how it was built by studying VisionClaw's paradigm and reimplementing it from scratch
3. **Documentation written in neurophysiology** — priors, surprise, KL divergence, efference copy, sensory gating — because those are the same concepts
4. **An interactive infographic** that bridges neurology and AI visually
5. **A security guide for clinicians** who are cautious about attack surfaces (as they should be)

---

## Who This Is For

- **Brian** — and neurologists like him who are curious but cautious
- Clinicians who have heard about AI coding tools (Cursor, Claude, Copilot) and want to see what they produce
- Anyone with a neuroscience background who wants to understand AI through their existing mental models
- IONM professionals who will recognize the paradigm immediately

---

## Quick Start (For Brian)

### What you need before starting

- **A Mac** (macOS only — uses the built-in `screencapture` command)
- **Python 3.9 or later** — Your Mac probably already has this. To check, open the **Terminal** app (search "Terminal" in Spotlight, or find it in Applications > Utilities) and type `python3 --version`. If you see a number like `3.11.5`, you're good.
- **An OpenAI API key** — This is like a hospital badge for OpenAI's servers. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys), create a free account, and generate a key. It starts with `sk-`. **Before you do anything else**, go to [platform.openai.com/account/limits](https://platform.openai.com/account/limits) and set a monthly spending limit of $10. This is your safety net.

### Step-by-step setup

Open the **Terminal** app. You'll type commands into it. Each line below that starts with `$` is a command — type everything *after* the `$` and press Enter.

**Step 1: Navigate to this folder.**
If you downloaded this to your Downloads folder:
```
$ cd ~/Downloads/openclaw-for-neurologists
```

**Step 2: Create your secret configuration file.**
This copies the example template so you can add your own key:
```
$ cp .env.example .env
```

**Step 3: Add your API key.**
Open the `.env` file in a text editor:
```
$ open -e .env
```
This opens TextEdit. Find the line that says `sk-your-key-here` and replace it with the API key you got from OpenAI. Save the file (Cmd+S) and close TextEdit.

**Step 4: Install the two required libraries.**
These are small add-ons for Python — one for the microphone/speakers, one for the network connection:
```
$ pip3 install websockets sounddevice
```
You'll see some download progress. When it says "Successfully installed," you're done.

**Step 5 (optional): Test the baseline — vision only, no voice.**
This runs the simple version that takes a screenshot and describes it as text:
```
$ python3 02-the-code/baseline/vision.py "What do you see?" 5
```
It will print a text description of your screen every 5 seconds. Press Ctrl+C to stop.

**Step 6: Run the full voice + vision system.**
```
$ python3 02-the-code/realtime/vision_voice.py
```

**Step 7: Talk to it.**
You'll see:
```
Connecting to OpenAI Realtime API...
[screen] Initial capture sent.
[mic] Listening... speak anytime.
[connected] Session ready.
[config] Session configured.
```
Speak naturally. Ask "What's on my screen?" or "What do you see?" The AI will respond with its voice through your speakers. Every 5 seconds, it captures a new screenshot.

**To stop:** Press **Ctrl+C** (hold the Control key and press C). The program stops immediately. No audio or screenshots are sent after that.

---

## A Guide to the File Types in This Folder

You're going to see files with different extensions. Here's what they are, in clinical terms:

| Extension | What It Is | How to Open It | Analogy |
|---|---|---|---|
| `.md` | **Markdown** — a text document with simple formatting (bold, headers, lists). This file is a `.md` file. | Any text editor, or GitHub renders it automatically. On your Mac: right-click > Open With > TextEdit. **Or just read it on GitHub** — it will look nicely formatted. | The clinical note. Plain text with structure. You're reading one right now. |
| `.py` | **Python** — a program written in the Python language. These are the files that actually *do* something when you run them. | You don't open these to read like a document. You *run* them from the Terminal app (see Quick Start below). To read the code, open in any text editor. | The protocol. It's a set of instructions the computer follows step by step, the way you follow a monitoring protocol during a case. |
| `.html` | **HTML** — a web page. This is the interactive infographic. | **Double-click it.** It will open in Safari, Chrome, or whatever browser you use. No internet required — it runs locally. | The finished radiology report with images. It's the polished, visual output you actually look at. |
| `.json` | **JSON** — structured data. Think of it as a spreadsheet-like format that computers read. Humans *can* read it, but it's not meant for you. | You don't need to open this. The `.html` file reads it automatically. If you're curious, open it in any text editor — it's just organized text. | The raw data file behind the report. The numbers before someone makes the graph. |
| `.css` | **CSS** — styling rules for web pages (colors, fonts, spacing). There's no separate CSS file here — it's embedded inside the `.html` file. | You won't encounter a standalone one. If you hear the term, it just means "the visual design instructions." | The formatting template. Like how your EMR has a template that makes all notes look the same. |
| `.js` | **JavaScript** — code that makes web pages interactive (animations, charts, responses to clicks). Also embedded inside the `.html` file here. | Same as CSS — you won't see a standalone one. It's inside the HTML. | The automation. Like macros in Excel, but for web pages. |
| `.env` | **Environment file** — stores your secret API key. **Never share this file.** | Open with any text editor. You'll create this by copying `.env.example`. | Your login credentials. Hospital badge number. Don't post it on the bulletin board. |
| `.gitignore` | **Git ignore list** — tells version control which files to skip (like your `.env` with secrets). | You never need to open this. It's housekeeping. | The "do not photocopy" stamp on a document. |

### The only files you need to interact with:

1. **This README** — you're reading it. It's your map.
2. **`.env.example`** — copy it, add your API key, rename to `.env`.
3. **`vision_voice.py`** — the program you run in Terminal.
4. **`neurology-ai.html`** — the infographic you open in a browser.

Everything else is documentation you can read at your own pace.

---

### What it costs

About $0.06 per minute of active use. A 10-minute session costs roughly $0.60. The spending limit you set in Step 1 ensures you can't accidentally run up a large bill.

---

## How to Read This Folder: The Guided Tour

Think of this folder like a patient chart. You don't read every page in order — you go to the section you need. Here's the reading order I recommend:

### If you have 5 minutes:
1. **Finish this README** (you're almost through the important parts)
2. **Open the infographic**: double-click `04-for-neurologists/infographic/neurology-ai.html` — it opens in your browser and explains everything visually

### If you have 20 minutes:
3. **Read the origin story**: open `01-origin-story/HOW-THIS-WAS-BUILT.md` in any text editor (or on GitHub). It tells the full narrative of how we went from a complex platform to 255 lines.
4. **Read the security guide**: open `05-security-and-trust/SECURITY-FOR-CLINICIANS.md`. It's honest about what's exposed and what's not.

### If you have an hour:
5. **Read the full neuroscience explainer**: `04-for-neurologists/explainers/neurology-openclaw-noopenclaw.md`. This is the comprehensive document that maps every AI concept to neurophysiology, annotates the transcript of your conversation, and includes the KL divergence timeline.
6. **Read the short explainer**: `04-for-neurologists/explainers/explainer-md-neurology.md`. A condensed version.

### If you want to go deep:
7. **Read the architecture PRD**: `03-architecture-docs/vision-voice-prd-coa.md`. This is how Claude evaluated three possible approaches using formal logic. It's technical, but it shows you how AI makes engineering decisions.
8. **Read the code**: open `02-the-code/realtime/vision_voice.py` in any text editor. It's 255 lines. You won't understand every line, but you'll recognize the structure: setup, three parallel loops, cleanup.

---

## Folder Structure

```
openclaw-for-neurologists/
│
├── README.md                     ← You are here. Start here. Don't leave until
│                                    you've read the Quick Start.
│
├── .env.example                  ← COPY THIS to .env, add your API key.
│                                    Read the comments inside — they answer
│                                    your security questions.
│
├── .gitignore                    ← Housekeeping. Keeps your secrets out of
│                                    version control. You don't need to touch this.
│
├── 01-origin-story/
│   └── HOW-THIS-WAS-BUILT.md    ← READ THIS SECOND. The full narrative:
│                                    how we studied VisionClaw, extracted the
│                                    paradigm, and rebuilt from scratch.
│                                    Open in any text editor or view on GitHub.
│
├── 02-the-code/
│   ├── baseline/
│   │   └── vision.py             ← THE STARTING POINT. 58 lines.
│   │                                Screenshot → GPT-4o → text. No voice.
│   │                                Run it: python3 vision.py "What do you see?" 5
│   │
│   └── realtime/
│       └── vision_voice.py       ← THE MAIN PROGRAM. 255 lines.
│                                    Full voice + vision + real-time interaction.
│                                    Run it: python3 vision_voice.py
│                                    Stop it: Ctrl+C
│
├── 03-architecture-docs/
│   ├── PRD.md                    ← Context document. Describes the larger
│   │                                VisionClaw project this was derived from.
│   │                                Open in text editor or view on GitHub.
│   │
│   └── vision-voice-prd-coa.md   ← HOW DECISIONS WERE MADE. Claude evaluated
│                                    3 architectures for adding voice.
│                                    Technical, but shows how AI engineering works.
│                                    Open in text editor or view on GitHub.
│
├── 04-for-neurologists/
│   ├── explainers/
│   │   ├── explainer-md-neurology.md         ← SHORT VERSION. How the code works,
│   │   │                                        explained in neuroscience terms.
│   │   │                                        ~250 words. Open in text editor.
│   │   │
│   │   └── neurology-openclaw-noopenclaw.md  ← LONG VERSION. The comprehensive
│   │                                            document. KL divergence, annotated
│   │                                            transcript, IONM analogies, Rosetta
│   │                                            Stone table. Open in text editor.
│   │
│   └── infographic/
│       ├── neurology-ai.html     ← THE INFOGRAPHIC. Double-click to open in
│       │                            your browser (Safari, Chrome, etc).
│       │                            No internet needed. Scroll down. It's
│       │                            interactive, animated, and beautiful.
│       │
│       └── neurology-ai.json     ← Raw data behind the infographic.
│                                    You don't need to open this.
│                                    The HTML file reads it automatically.
│
└── 05-security-and-trust/
    └── SECURITY-FOR-CLINICIANS.md ← READ BEFORE RUNNING ANYTHING.
                                     What's exposed, what's not, how to stay safe.
                                     Open in text editor or view on GitHub.
```

---

## The Story in 60 Seconds

We started with **VisionClaw** — a full iOS application for Meta Ray-Ban smart glasses. Thousands of lines of Swift, WebRTC video streaming, Google Gemini integration, a 56-tool gateway. It's a real product. It works. It's also complex enough that a neurologist couldn't meaningfully inspect or understand it.

So we studied VisionClaw not to *use* it, but to **understand its paradigm**:

```
Sensor input (vision + audio) → AI model → Spoken response
```

Then we asked: can we reimplement this paradigm from scratch, using the simplest possible tools, in a single conversation with Claude?

Yes. The answer is `vision_voice.py`. 255 lines. Two dependencies. One WebSocket. One API key. One screenshot command.

**We used VisionClaw's paradigm without using VisionClaw's platform.**

The full story is in `01-origin-story/HOW-THIS-WAS-BUILT.md` — open it in any text editor, or view it on GitHub where the formatting will render nicely.

---

## For Cursor and Claude Users

**What are Cursor and Claude?** Cursor is a code editor with built-in AI — think of it as Microsoft Word but for code, where you can ask an AI assistant to help you write and modify things. Claude is Anthropic's AI, similar to ChatGPT but from a different company. Both can read your code and help you change it.

If you want to modify this code using these tools:

1. **Open this folder** in Cursor (download at [cursor.com](https://cursor.com)) or any code editor
2. **Ask the AI** to explain what `vision_voice.py` does — it will map the code to the architecture docs
3. **Start small** — try changing the `SCREENSHOT_INTERVAL` from 5 to 10 seconds
4. **Then modify** the `instructions` string in `main()` to change the AI's personality
5. **Then experiment** — add a feature, change the voice, adjust the VAD threshold

The PRD in `03-architecture-docs/vision-voice-prd-coa.md` shows how Claude evaluates architectural decisions. If you want to add a feature, ask Claude to produce a similar evaluation. That's the workflow.

### Things to try:

| What you want to do | Where to look | How hard |
|---|---|---|
| Change the AI's personality | The `instructions` text on line 183 of `vision_voice.py` | Easy — just edit the English text |
| Change the AI's voice | `voice` on line 199 (options: alloy, echo, fable, onyx, nova, shimmer) | Easy — swap one word |
| Change how often it screenshots | `SCREENSHOT_INTERVAL` on line 13 (number of seconds) | Easy — change one number |
| Adjust speech detection sensitivity | `threshold` on line 206 (0.0 = everything is speech, 1.0 = only loud speech) | Easy — change one number |
| Make it a neurology tutor | Edit the `instructions` text to say "You are a neurology tutor..." | Easy — just edit English text |
| Save screenshots to a folder | Add a file-save line inside `screenshot_b64()` | Medium — ask Claude to help |
| Add a keyboard shortcut to mute | Needs a new library and async task | Medium — ask Claude to help |

---

## The Bridge: Neurology ↔ AI

Every concept in this codebase has a direct equivalent in neurophysiology:

| You Already Know | It's Called This in AI |
|---|---|
| SSEP Baseline | Prior Distribution |
| Amplitude Drop | Surprise (Surprisal) |
| Alarm Criteria (>50% drop) | KL Divergence Threshold |
| Efference Copy | Mic Muting During AI Speech |
| Sensory Gating | Voice Activity Detection |
| Mixed Nerve | WebSocket |
| Real-time IONM | OpenAI Realtime API |
| Subdermal Needle Electrode | `screencapture` command |
| Your Cadwell Machine | Python (255 lines) |
| The Surgeon | The Human Developer |
| You (the Neurophysiologist) | Claude |

**For the full interactive visual version:** double-click `04-for-neurologists/infographic/neurology-ai.html` — it opens in your browser with animations, charts, and the complete Rosetta Stone.

---

## Security

**Read `05-security-and-trust/SECURITY-FOR-CLINICIANS.md` before running anything.** Open it in any text editor, or view it on GitHub.

The short version:

- This is a 255-line script with **1 network connection** to **1 vendor** (OpenAI)
- You can read every line of code in 10 minutes
- Your exposure is: your API key + whatever is on your screen when you run it
- Control those two things and your risk is minimal
- **Never run with patient data visible on screen**
- Set a spending limit on your OpenAI account

---

## Why We Built This From Scratch Instead of Using VisionClaw

| Reason | Detail |
|---|---|
| **Auditability** | 255 lines vs. 5,000+. You can read and understand every line. |
| **Attack surface** | 1 network connection vs. multiple (Gemini, WebRTC, TURN, gateway) |
| **Dependencies** | 2 Python packages vs. Xcode + Meta SDK + Google APIs + WebRTC |
| **Barrier to entry** | `pip install websockets sounddevice` vs. iOS development toolchain |
| **Transparency** | Every data flow is visible and explicit |
| **Learning** | You can modify 255 lines. You can't meaningfully modify 5,000 without training. |

VisionClaw is a good product. But a reflex hammer is sometimes the right tool. This is a reflex hammer.

---

## References

- Friston, K. (2010). *The free-energy principle: a unified brain theory?* Nature Reviews Neuroscience, 11(2), 127-138.
- Schultz, W., Dayan, P., & Montague, P.R. (1997). *A neural substrate of prediction and reward.* Science, 275(5306), 1593-1599.
- Rao, R.P. & Ballard, D.H. (1999). *Predictive coding in the visual cortex.* Nature Neuroscience, 2(1), 79-87.
- Clark, A. (2013). *Whatever next? Predictive brains, situated agents, and the future of cognitive science.* Behavioral and Brain Sciences, 36(3), 181-204.

---

*Built with Claude — Anthropic's AI coding assistant.*
*The human was the surgeon. Claude was the neurophysiologist. The codebase was the patient.*
