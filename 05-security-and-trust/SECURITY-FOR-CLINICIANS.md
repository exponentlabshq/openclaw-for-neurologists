# Security Surface for Clinicians

## What neurologists are actually asking when they say "is this safe?"

You heard about OpenClaw or VisionClaw. You saw a demo. You're intrigued but cautious. Good. That caution is the correct clinical response to an unknown intervention. Here is the threat model, explained the way you'd explain a procedure's risk profile to a patient.

---

## The Attack Surface: What's Exposed

### 1. Your OpenAI API Key

**What it is:** A string of characters that authenticates you to OpenAI's servers.

**Analogy:** Your hospital badge. It gets you through the door. If someone copies it, they can walk in as you.

**Risk:** If exposed, someone can make API calls billed to your account.

**Mitigation:**
- Store it in `.env` (never commit this file)
- Set a monthly spending limit at platform.openai.com/account/limits
- Rotate (regenerate) the key periodically
- If compromised: revoke immediately at platform.openai.com/api-keys

**Severity:** Low-moderate. Financial exposure only. No access to your personal data, email, or files.

### 2. Screen Content Sent to OpenAI

**What it is:** Every 5 seconds, `vision_voice.py` takes a screenshot and sends it to OpenAI for processing.

**Analogy:** A colleague looking over your shoulder, except the colleague is a server in a data center.

**Risk:** If you have sensitive information on screen (patient data, personal banking, passwords), it will be captured and sent.

**Mitigation:**
- **Close sensitive windows** before running the script
- **Never run this with patient data visible** unless you have verified HIPAA/BAA compliance with OpenAI
- Know that OpenAI's API data usage policy states that API inputs are **not used for training** by default
- You can verify this at platform.openai.com/policies

**Severity:** HIGH if patient data is on screen. LOW if you control what's visible.

### 3. Microphone Audio Sent to OpenAI

**What it is:** Continuous audio from your microphone is streamed to OpenAI in real time.

**Risk:** Anything said near your computer is transmitted.

**Mitigation:**
- Run in a private space
- The script only streams while running — closing it (Ctrl+C) stops all audio transmission immediately
- No audio is stored permanently by OpenAI under their API policy

**Severity:** Moderate. Same risk profile as any voice assistant (Siri, Alexa).

### 4. The Code Itself

**What it is:** 255 lines of Python that you can read, in full, in under 10 minutes.

**Risk:** Unlike large software platforms with hidden behaviors, this entire system is auditable. There are no hidden network calls, no telemetry, no analytics, no background processes.

**Mitigation:** Read the code. It's in `02-the-code/realtime/vision_voice.py`. Every network call is visible. Every data flow is explicit.

**Severity:** Minimal. The code does exactly what it says.

---

## What This Solution Does NOT Do

| Concern | Status |
|---|---|
| Send data to anyone other than OpenAI | No |
| Store screenshots or audio locally (beyond momentary temp file) | No |
| Run in the background after you close it | No |
| Access your files, email, contacts, or calendar | No |
| Install anything system-wide | No |
| Require admin/root privileges | No |
| Phone home to any analytics service | No |
| Use your data for AI training (under default API policy) | No |

---

## Comparison: This Solution vs. Full VisionClaw

| Dimension | This Solution (vision_voice.py) | Full VisionClaw Platform |
|---|---|---|
| Lines of code | 255 | 5,000+ |
| Dependencies | 2 Python packages | Xcode, Swift, Meta SDK, Gemini API, WebRTC, TURN servers |
| Network connections | 1 WebSocket to OpenAI | Multiple: Gemini, VisionClaw Gateway, WebRTC, TURN relay |
| Attack surface | Small, fully auditable | Large, complex, multiple vendors |
| Data recipients | OpenAI only | Google (Gemini), your own gateway, TURN servers |
| Auditability | Read it in 10 minutes | Requires iOS development expertise |

**This is why we built from scratch.** Not because VisionClaw is insecure, but because a 255-line script you can read is a fundamentally smaller trust surface than a 5,000-line app connecting to multiple cloud services.

---

## For Cursor and Claude Users

If you're using Cursor (AI code editor) or Claude Code (CLI tool) to modify this code:

**What Cursor/Claude can see:**
- The files you open in the editor
- Terminal output from commands you run

**What Cursor/Claude cannot do:**
- Access your file system beyond what you explicitly share
- Make network calls on your behalf
- Persist data between sessions (unless you save it to a file)
- Access your OpenAI key (unless it's in a file you open)

**Best practice:**
- Keep `.env` closed in your editor — don't open it as a tab
- Use `.env.example` as your reference when showing code to others
- When sharing screenshots of your setup, check for visible API keys

---

## The One-Sentence Summary

This is a 255-line script with 1 network connection to 1 vendor, and you can read every line of it. The attack surface is: your API key and whatever is on your screen when you run it. Control those two things and your exposure is minimal.
