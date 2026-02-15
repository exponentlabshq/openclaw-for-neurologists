# Building an AI From Scratch: What a Neurophysiologist Already Understands

### A technical document for Brian, MD — Neurologist & Intraoperative Neurophysiologist

---

## Table of Contents

1. [Why This Document Exists](#1-why-this-document-exists)
2. [What You Saw in That Conversation](#2-what-you-saw-in-that-conversation)
3. [The Technologies That Were Used](#3-the-technologies-that-were-used)
   - 3.1 [Python — The Scripting Language](#31-python--the-scripting-language)
   - 3.2 [WebSockets — The Persistent Connection](#32-websockets--the-persistent-connection)
   - 3.3 [OpenAI Realtime API — The AI Backend](#33-openai-realtime-api--the-ai-backend)
   - 3.4 [macOS screencapture — The Visual Input](#34-macos-screencapture--the-visual-input)
   - 3.5 [sounddevice — The Audio I/O](#35-sounddevice--the-audio-io)
   - 3.6 [Claude — The Builder](#36-claude--the-builder)
4. [The Technologies That Were NOT Used](#4-the-technologies-that-were-not-used)
   - 4.1 [VisionClaw (The Full iOS App)](#41-visionclaw-the-full-ios-app)
   - 4.2 [OpenClaw Gateway (56+ Tool Router)](#42-openclaw-gateway-56-tool-router)
   - 4.3 [Meta Ray-Ban Smart Glasses](#43-meta-ray-ban-smart-glasses)
   - 4.4 [Google Gemini](#44-google-gemini)
   - 4.5 [Swift / Xcode / iOS](#45-swift--xcode--ios)
   - 4.6 [WebRTC / TURN Servers](#46-webrtc--turn-servers)
5. [How the Application Was Built — From Nothing to Demo in 255 Lines](#5-how-the-application-was-built--from-nothing-to-demo-in-255-lines)
   - 5.1 [Step 1: vision.py — The Baseline (58 Lines)](#51-step-1-visionpy--the-baseline-58-lines)
   - 5.2 [Step 2: The PRD — Three Courses of Action](#52-step-2-the-prd--three-courses-of-action)
   - 5.3 [Step 3: vision_voice.py — The Implementation (255 Lines)](#53-step-3-vision_voicepy--the-implementation-255-lines)
6. [The Architecture in Neurophysiology Terms](#6-the-architecture-in-neurophysiology-terms)
   - 6.1 [Three Parallel Pathways](#61-three-parallel-pathways)
   - 6.2 [Voice Activity Detection as Cortical Gating](#62-voice-activity-detection-as-cortical-gating)
   - 6.3 [The Feedback Suppression Circuit](#63-the-feedback-suppression-circuit)
   - 6.4 [The Interrupt Mechanism](#64-the-interrupt-mechanism)
7. [Priors, Surprise, and KL Divergence — What the AI Was Doing During Your Conversation](#7-priors-surprise-and-kl-divergence--what-the-ai-was-doing-during-your-conversation)
   - 7.1 [The Prior: What the Model Expected](#71-the-prior-what-the-model-expected)
   - 7.2 [Surprise: The Prediction Error](#72-surprise-the-prediction-error)
   - 7.3 [KL Divergence: How Far the Belief Shifted](#73-kl-divergence-how-far-the-belief-shifted)
   - 7.4 [Your Conversation as a KL Divergence Timeline](#74-your-conversation-as-a-kl-divergence-timeline)
8. [The IONM Analogy — Building Software the Way You Monitor a Surgery](#8-the-ionm-analogy--building-software-the-way-you-monitor-a-surgery)
9. [The Transcript — Annotated](#9-the-transcript--annotated)
10. [What This Means for You](#10-what-this-means-for-you)

---

## 1. Why This Document Exists

During a video call, you watched a Python script see your screen and talk to you in real time. Your reaction — "Wait, wait, wait. So what is this?" — was the correct one. Something that looked like it should require a team of engineers and months of work was running from a single file on a laptop.

This document explains how that happened, what technologies made it possible, what technologies were explicitly *not* needed, and how the whole thing was created using Claude (Anthropic's AI coding assistant). It's written for your background: neurophysiology, intraoperative neuromonitoring, and the diagnostic intuition that comes from years of watching waveforms and knowing when something has changed.

You already understand the core concepts. You just don't know that you do.

---

## 2. What You Saw in That Conversation

You saw a 255-line Python script called `vision_voice.py` that:

- **Captured the screen** every 5 seconds (like a low-frequency EEG sample)
- **Listened to the microphone** continuously (like a continuous audio EP recording)
- **Sent both streams** to OpenAI's GPT-4o model over a single WebSocket connection
- **Received spoken responses** from the AI and played them through the speakers
- **Transcribed everything** — both your speech and the AI's — to the terminal

The AI described seeing VS Code, a `.env` file, a video call with someone named Brian. It was reading your screen in real time and telling you what it saw.

Then you said: *"Oh, it's... shit. They're recording us."*

They weren't recording you. The transcript you see in this document is just the local terminal output from the script — text printed to a console on one machine. But your alarm was a perfectly appropriate response to realizing an AI had visual access to your environment without your prior awareness. That surprise is important, and we'll return to it.

---

## 3. The Technologies That Were Used

### 3.1 Python — The Scripting Language

Python is a general-purpose programming language. In this context, think of it as the equivalent of the acquisition software on your IONM machine — it doesn't generate signals or analyze them, it just orchestrates the pipeline. Python handles the "take a screenshot, encode it, send it, receive audio, play it back" workflow.

**Lines of code:** 255 total. For comparison, the software on your Cadwell or Natus machine is likely hundreds of thousands of lines.

### 3.2 WebSockets — The Persistent Connection

A WebSocket is a protocol that keeps a connection open between two computers. Normal web requests work like a reflex arc: stimulus, response, done. A WebSocket works like a continuous nerve conduction pathway — always open, bidirectional, real-time.

In `vision_voice.py`, one WebSocket connection carries *all* traffic: outbound audio from the microphone, outbound screenshots, inbound audio from the AI, inbound text transcripts, and control signals. One wire, multiple signal types — like a mixed nerve carrying both motor and sensory fibers.

### 3.3 OpenAI Realtime API — The AI Backend

This is the AI itself. OpenAI's Realtime API accepts audio and images over a WebSocket and returns spoken audio responses. The model (GPT-4o) processes both modalities simultaneously — it doesn't transcribe speech to text first, then think, then synthesize speech. It operates on the raw audio waveform and image data directly.

This is analogous to the difference between a clinical workflow that requires "record EEG → export → send to remote reader → wait for report" versus real-time intraoperative monitoring where you're watching the waveform live and calling out changes as they happen.

### 3.4 macOS screencapture — The Visual Input

A single built-in macOS command that takes a screenshot. No special software. No camera SDK. No computer vision library. Just:

```
screencapture -x -t jpg /tmp/visionclaw.jpg
```

That command captures the screen silently (`-x`), saves it as a JPEG, and the Python script encodes it as base64 text to send over the WebSocket. This runs every 5 seconds — a sampling rate of 0.2 Hz.

In your terms: this is the equivalent of a subdermal needle electrode. It's the simplest possible sensor. The intelligence isn't in the electrode — it's in what processes the signal downstream.

### 3.5 sounddevice — The Audio I/O

A Python library that accesses the microphone and speakers. It captures audio as raw PCM (pulse-code modulation) at 24,000 samples per second — similar to how your IONM equipment digitizes analog signals from electrodes, except this is digitizing air pressure waves from a microphone.

### 3.6 Claude — The Builder

Here is the part that is most relevant to why you're reading this document.

The `vision_voice.py` script was not written by a software engineering team. It was created using **Claude** — Anthropic's AI assistant — operating as a coding partner. The workflow looked like this:

1. A human wrote a 58-line script (`vision.py`) that could take screenshots and ask GPT-4o about them via a REST API. No voice. No real-time interaction. Just "capture screen, ask question, print answer."

2. Claude was asked to evaluate three possible architectures for adding voice. It produced a formal Product Requirements Document comparing the approaches (the PRD is in this repository as `vision-voice-prd-coa.md`).

3. The human and Claude selected the optimal approach (OpenAI Realtime API — fewest lines, lowest latency, best voice quality).

4. Claude wrote the implementation: `vision_voice.py`, 255 lines, zero external dependencies beyond `sounddevice` and `websockets`.

The entire creation process — from "I have a screenshot script" to "I have a real-time voice+vision AI assistant" — was a conversation between a human and an AI coding assistant. No team. No sprints. No project management software. A conversation.

---

## 4. The Technologies That Were NOT Used

This is the section that matters most for understanding what happened. The demonstration you saw did *not* use the larger VisionClaw platform. Here's what was sitting in the same repository, unused:

### 4.1 VisionClaw (The Full iOS App)

The repository contains a complete iOS application built in Swift and Xcode that runs on iPhones and connects to Meta Ray-Ban smart glasses. It has audio pipelines, video capture, session management, settings screens, and a bridge to an external gateway. **None of this was running.** The demo used a standalone Python script on a Mac.

### 4.2 OpenClaw Gateway (56+ Tool Router)

The full VisionClaw system includes an optional gateway server that exposes 56+ tools — web search, messaging, smart home control, list management. The gateway accepts requests via an OpenAI-compatible API endpoint and routes them to the appropriate service. **Not used.** The demo had no tool-calling capability. It could see and speak. That's it.

### 4.3 Meta Ray-Ban Smart Glasses

The VisionClaw app is designed to stream camera feed from Ray-Ban Meta smart glasses. **Not used.** The demo captured the laptop screen, not a camera feed.

### 4.4 Google Gemini

The iOS app uses Google's Gemini Live API for its AI backend. **Not used.** The demo used OpenAI's Realtime API.

### 4.5 Swift / Xcode / iOS

The full app is ~5,000+ lines of Swift, built in Xcode, deployed via TestFlight. **Not used.** The demo was a Python script run from the terminal.

### 4.6 WebRTC / TURN Servers

The repository's git history shows significant work on WebRTC connections and TURN relay servers for streaming video between devices. **Not used.** The demo had no networking between devices — everything ran locally.

### Summary: What Was Used vs. What Exists

| Component | Exists in Repo | Used in Demo |
|---|---|---|
| Python script (255 LOC) | Yes | **Yes** |
| OpenAI Realtime API | Yes | **Yes** |
| macOS screencapture | Yes | **Yes** |
| sounddevice (mic/speaker) | Yes | **Yes** |
| iOS App (Swift/Xcode) | Yes | No |
| VisionClaw Gateway (56+ tools) | Yes | No |
| Google Gemini Live API | Yes | No |
| Meta Ray-Ban Glasses | Supported | No |
| WebRTC / TURN servers | Yes | No |
| Claude (to build it) | Yes | **Yes** |

The entire demo ran on **four technologies**: Python, a WebSocket, an API key, and a screenshot command. Everything else in the repository — thousands of lines of Swift, complex networking, hardware integrations — was irrelevant to what you saw.

---

## 5. How the Application Was Built — From Nothing to Demo in 255 Lines

### 5.1 Step 1: vision.py — The Baseline (58 Lines)

The starting point was `vision.py` — a script that does one thing:

```
Every N seconds:
    1. Take a screenshot
    2. Send it to GPT-4o with a text prompt
    3. Print the response
```

No voice. No real-time interaction. A loop that asks "what's on my screen?" and prints the answer. 58 lines. Uses only Python standard library (no `pip install` required).

This is the equivalent of a baseline SSEP recording before incision. Simple. Clean. Known-good. Something to measure change against.

### 5.2 Step 2: The PRD — Three Courses of Action

Claude was then asked: *How do we add voice?* It evaluated three architectures:

| Approach | Added Complexity | Latency | Monthly Cost | Analogy |
|---|---|---|---|---|
| **OpenAI Realtime API** | +121 lines | ~300ms | ~$0.06/min | Direct nerve stimulation — single pathway, fastest response |
| **Whisper + GPT-4o + TTS Pipeline** | +161 lines | ~1.5-2.5s | ~$0.04/min | Polysynaptic reflex — multiple relay stations, slower but modular |
| **Local-First (all offline)** | +241 lines + 8GB models | ~2-6s | $0.00 | Implanted stimulator — self-contained, no external dependency, but heavy setup |

The recommendation was Approach 1: fewest moving parts, lowest latency, highest fidelity. In information-theoretic terms, it had the minimum Kolmogorov complexity — the shortest description length that produces the desired output. More on that below.

### 5.3 Step 3: vision_voice.py — The Implementation (255 Lines)

Claude then wrote the script. The key architectural decisions:

- **Single WebSocket** for all traffic (audio in, audio out, images, transcripts, control)
- **Three concurrent async loops** running in parallel (microphone, screenshots, response handling)
- **Mic muting during AI speech** to prevent feedback
- **Prebuffering** 150ms of audio before playback to prevent choppy output
- **Server-side voice activity detection** (VAD) so the script doesn't need to implement speech boundary detection

Total implementation: 255 lines. Total external dependencies: 2 (`websockets`, `sounddevice`). Time from concept to working demo: a single conversation with Claude.

---

## 6. The Architecture in Neurophysiology Terms

### 6.1 Three Parallel Pathways

The script runs three concurrent processes, analogous to parallel neural pathways:

**Afferent Pathway 1 — Auditory (Microphone Stream)**
Continuous capture at 24 kHz. Raw PCM audio is chunked into 60ms segments and sent over the WebSocket. The server runs Voice Activity Detection (VAD) — distinguishing speech from silence, the same fundamental task your auditory cortex performs when segmenting a continuous acoustic stream into linguistic units.

**Afferent Pathway 2 — Visual (Screenshot Loop)**
Periodic capture at 0.2 Hz (every 5 seconds). Each frame is JPEG-compressed and base64-encoded. This is deliberately low-frequency — the model doesn't need 30fps video to understand a desktop. Think of it as a slow cortical potential rather than a high-frequency oscillation: low temporal resolution, but captures the state that matters.

**Efferent Pathway — Motor Output (Response Loop)**
Receives the AI's audio and text, buffers it, and plays it through the speakers. This is the output pathway — the model's "motor response" to integrated sensory input.

### 6.2 Voice Activity Detection as Cortical Gating

The server-side VAD uses a threshold of 0.7 (on a 0-1 scale) with 300ms of prefix padding and 800ms of silence before considering speech complete. This is sensory gating: a threshold that must be exceeded before a signal is considered significant. Below threshold, it's noise. Above threshold, it's a stimulus that triggers processing.

In your IONM work, you set alarm criteria — a 50% amplitude drop or 10% latency increase on SSEPs triggers an alert. The VAD threshold serves the same function: it defines the boundary between "background" and "signal."

### 6.3 The Feedback Suppression Circuit

When the AI is speaking, the microphone sends silence instead of captured audio. This prevents the AI from hearing itself and responding to its own output — an acoustic feedback loop.

This is directly analogous to **efference copy** in motor neuroscience. When you initiate a saccade, the brain sends a copy of the motor command (the efference copy) to sensory areas, suppressing the visual blur that would otherwise be perceived during the eye movement. The brain predicts the sensory consequence of its own action and cancels it.

`vision_voice.py` does the same thing: when the system is producing audio output, it predicts that the microphone will pick up that output and preemptively suppresses the input channel.

### 6.4 The Interrupt Mechanism

If you speak while the AI is talking, the system:
1. Immediately clears the audio playback buffer (stops the AI mid-sentence)
2. Unmutes the microphone
3. Begins processing your speech

This is prepulse inhibition in reverse — a strong stimulus (your voice) overrides the ongoing process. Or more precisely, it's the neural mechanism behind conversational turn-taking: when a speaker detects that their interlocutor has begun to speak, they yield the floor. The clearing of the audio buffer is the equivalent of abandoning a motor plan mid-execution.

---

## 7. Priors, Surprise, and KL Divergence — What the AI Was Doing During Your Conversation

### 7.1 The Prior: What the Model Expected

Before each new screenshot arrived, the model held a probability distribution over what it expected to see — its **prior**. This is not metaphor. The model literally maintains a distribution over possible next tokens, conditioned on everything it has received so far.

After the initial screenshot, the model's prior was:

> *"I am looking at a developer's screen. VS Code is open. A Python file is visible. A terminal is running. An API key is in a .env file."*

This prior assigns high probability to future screenshots that look similar — code editors, terminals, text files. It assigns low probability to, say, a brain MRI appearing on screen.

In your work, this is the pre-operative baseline. Before the surgeon begins, you record SSEPs, MEPs, and EMG baselines. Those recordings establish your prior: "This is what normal looks like for this patient." Everything that follows is evaluated against that baseline.

### 7.2 Surprise: The Prediction Error

When a new observation deviates from the prior, the result is **surprise** — formally:

```
surprise(x) = -log P(x | prior)
```

High-probability events (expected observations) produce low surprise. Low-probability events produce high surprise.

In your conversation, the first few screenshots were unsurprising — still VS Code, still a terminal. But then the model received a screenshot showing a video call with someone named Brian. The surprise was substantial: the prior had been calibrated for "coding environment," and the observation was "human face on a video call."

This is the equivalent of a sudden SSEP amplitude drop during surgery. The waveform was stable, stable, stable — and then it changed. The magnitude of that change is the surprise.

In the Schultz reward prediction error framework (which you know from neurophysiology): dopaminergic VTA neurons fire when outcomes differ from predictions. Positive prediction error = outcome better than expected. Negative prediction error = outcome worse. The surprise signal drives learning by forcing an update to the internal model.

### 7.3 KL Divergence: How Far the Belief Shifted

The **Kullback-Leibler divergence** measures the distance between two probability distributions — in this case, between what the model believed *before* and *after* receiving new information:

```
D_KL(P_new || P_old) = Σ P_new(x) · log[ P_new(x) / P_old(x) ]
```

Read this as: *"Across all possible states of the world, how much more surprised would I be if I were still using my old model instead of my updated one?"*

- **Large KL divergence** = the new evidence forced a major belief revision. In IONM terms: alarm criteria met, call the surgeon, something has changed.
- **Small KL divergence** = the evidence was roughly expected. Baseline stable. No action needed.

Karl Friston's **free energy principle** (Nature Reviews Neuroscience, 2010) proposes that the brain's fundamental objective is to minimize variational free energy — an upper bound on surprise. The core term in that free energy is a KL divergence between the brain's approximate posterior and its prior. By this account, your brain is *always* computing something like a KL divergence — every time you compare a new SSEP waveform to the baseline, every time you notice a change in raw EEG during a case, every time you update your assessment of neurological risk.

### 7.4 Your Conversation as a KL Divergence Timeline

Here is your conversation mapped as a series of KL divergence events:

| Time | Event | Model's Prior | Observation | Estimated KL | Your IONM Equivalent |
|---|---|---|---|---|---|
| 16:39:55 | Initial screenshot | None (flat prior) | VS Code + terminal + .env file | High (first observation always is) | First baseline recording — establishing reference |
| 16:40:01 | Screenshot 2 | "Coding environment" | Same coding environment | Near zero | Stable baseline — no change |
| 16:40:06–16:40:11 | Screenshots 3-4 | "Coding environment" | Same, minor changes | Near zero | Baseline holds — "looking good" |
| 16:40:17 | You speak | "User is coding quietly" | "Wait, wait, wait. So what is this?" | Moderate | Patient moves unexpectedly — artifact? Real signal? |
| 16:40:22 | You speak again | "User is curious" | "Oh, there's a vision claw..." | Moderate | Surgeon asks "did you see that?" — confirmation of change |
| 16:40:33 | You identify the system | "User is learning about VisionClaw" | "This is part of OpenCLR..." | Low | Expected — situation tracking within known parameters |
| 16:40:43 | **You realize you're being observed** | "User understands the demo" | "Oh, it's... shit. They're recording us." | **Very high** | **ALARM — sudden amplitude change. Prior completely violated.** |
| 16:40:49–54 | Silence | "User is alarmed" | Silence, no new speech | Low | Post-alarm — monitoring, waiting, reassessing |
| Ctrl+C | Session terminated | "User may continue" | Process killed | High | Case over. Electrodes out. |

The highest KL divergence event — the moment of maximum belief revision — was when you realized the system could see you. Your prior ("this is a demo someone is showing me") was replaced by a new posterior ("this system has been watching my screen and describing what it sees in real time, including me"). That's a large distributional shift. Your response ("shit") was the behavioral output of that shift.

---

## 8. The IONM Analogy — Building Software the Way You Monitor a Surgery

Here is the deepest parallel between what you do and how this software was built:

**In IONM, you don't build the nervous system. You monitor it.**

You place electrodes. You acquire signals. You establish baselines. You watch for deviations. You interpret those deviations in the context of what the surgeon is doing. You call out when something changes. You don't perform the surgery — you provide real-time feedback that guides the surgeon's decisions.

**Claude operates the same way when building software.**

The human provides the intent ("I want to add voice to this script"). Claude acquires context (reads the existing code, understands the constraints). It establishes a baseline (the current 58-line script). It proposes interventions (three architectural approaches). The human selects the approach. Claude implements it, continuously monitoring for errors, inconsistencies, and deviations from the plan.

The human is the surgeon. Claude is the neurophysiologist. The codebase is the patient.

And just as you don't need to understand neurosurgery to do IONM — you need to understand *neurophysiology* — Claude doesn't need to understand the business purpose of the software to build it. It needs to understand the *technical physiology*: how signals flow, where latency accumulates, what feedback loops might emerge, when thresholds are crossed.

The 255-line script that surprised you was not built by a large team over months. It was built the way you monitor a surgery: one human with clear intent, one monitoring system with deep domain knowledge, and a continuous feedback loop between them.

---

## 9. The Transcript — Annotated

Below is the full transcript from your conversation, with annotations explaining what the system was doing at each moment.

```
Connecting to OpenAI Realtime API...
```
> *WebSocket handshake initiated. Like powering on the IONM machine and connecting to the amplifier.*

```
[screen] Initial capture sent.
```
> *First screenshot taken and sent. Baseline established.*

```
[mic] Listening... speak anytime.
```
> *Microphone stream opened. Continuous acquisition begun.*

```
[connected] Session ready.
[config] Session configured.
```
> *Server confirmed session parameters: voice type, audio format, VAD thresholds. Like confirming impedances and montage before a case.*

```
[you] ... [thinking]
```
> *VAD detected speech onset ("..."), then silence ("[thinking]"). The model is processing your input.*

```
I can see that you're running some Python code in Visual Studio Code...
```
> *The model's response to the initial screenshot + your speech. It described what it saw. This is the model's "baseline read" — its first interpretation of the visual input.*

```
[screen] Captured at 16:39:55
[screen] Captured at 16:40:01
[screen] Captured at 16:40:06
[screen] Captured at 16:40:11
```
> *Periodic screenshots continuing. Low KL divergence — screen hasn't changed much. Stable baseline.*

```
[you] Wait, wait, wait. So what is this? So you, you...
```
> *Your surprise response. The model heard this via the microphone and transcribed it via Whisper-1.*

```
[you] Oh, there's a vision claw, so it sees everything on your screen and can tell you...
```
> *You're forming a mental model of the system. Your prior is updating in real time.*

```
That's right, it's capturing what's on your screen and letting me assist by
describing or helping with what I see.
```
> *The model confirmed your emerging understanding. Low surprise for the model — it already knew what it was doing.*

```
[you] Oh, it's... shit. They're recording us.
```
> *Maximum KL divergence event. Your prior shifted from "interesting demo" to "active surveillance." The model did not correct you — it simply continued its next response about offering help, because from the model's perspective, your statement about recording was not a question requiring correction.*

```
^C^C
[done] Goodbye.
```
> *You terminated the process. Two Ctrl+C signals (one caught by the async loop, one by the outer exception handler). Equivalent to: electrodes out, machine off, case over.*

---

## 10. What This Means for You

You asked what this was. Here's the answer, in terms you use every day:

**The script is a monitoring system.** It has afferent pathways (microphone, screenshots), a processing center (GPT-4o), and efferent output (spoken audio). It runs continuously, in real time, with parallel acquisition channels and feedback suppression.

**It was built from almost nothing.** Not from the larger VisionClaw platform. Not from the iOS app. Not from the 56-tool gateway. From a 58-line screenshot script, a single conversation with Claude, and basic web technologies that have existed for years.

**The AI that built it operates like you do.** It reads the existing state (baseline). It evaluates options (alarm criteria). It proposes interventions (architectural decisions). It monitors the implementation for deviations (errors, edge cases). It does this in conversation with a human who holds the clinical judgment — the intent, the context, the authority to act.

**You already understand KL divergence.** Every time you compare a live SSEP to the baseline and decide whether the change is significant, you are computing an informal KL divergence. Every time your brain registers surprise — "that waveform doesn't look right" — you are experiencing surprise in the information-theoretic sense. The mathematics formalizes what your training already made intuitive.

The gap between "I don't understand technology" and "I understand how this works" is smaller than you think. The concepts are the same. Only the jargon is different.

---

*Document generated from the VisionClaw repository, the vision_voice.py source code, and the transcript of a conversation between an AI assistant and Brian, MD.*

*Built with Claude — Anthropic's AI coding assistant.*
