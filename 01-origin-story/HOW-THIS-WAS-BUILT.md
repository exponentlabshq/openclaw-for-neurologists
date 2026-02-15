# The Origin Story: From VisionClaw to 255 Lines

## How we studied a complex platform, understood how it worked under the hood, and then built our own from scratch — without the platform.

---

## Chapter 1: We Started With VisionClaw

VisionClaw is a real-time AI assistant for Meta Ray-Ban smart glasses. It's a full iOS application — thousands of lines of Swift, Xcode projects, WebRTC video streaming, TURN relay servers, Google Gemini integration, and a gateway server with 56+ tool-calling capabilities. You put on the glasses, tap the AI button, and an AI that can see what you see responds in real time via voice.

It's impressive. It's also complex. The codebase includes:

- **GeminiLiveService.swift** — WebSocket client for Google's Gemini Live API
- **AudioManager.swift** — PCM audio capture and playback pipelines
- **GeminiSessionViewModel.swift** — Session orchestration and state management
- **VisionClawBridge.swift** — HTTP client to a local gateway with 56+ tools
- **ToolCallRouter.swift** — Routes Gemini tool calls to the gateway
- **WebRTCClient.swift** — Peer-to-peer video streaming between devices
- **SignalingClient.swift** — WebSocket-based signaling for WebRTC negotiation
- **IPhoneCameraManager.swift** — iPhone camera capture as a fallback mode

For a software engineer, this is a well-architected system. For a neurologist who heard about it and wanted to understand what AI can do — it's impenetrable. The barrier to entry is an Xcode installation, a Meta developer account, and several hundred hours of iOS development experience.

**We didn't need any of that.**

---

## Chapter 2: Understanding the Paradigm, Not the Platform

The insight was this: VisionClaw's *paradigm* is simple even though its *platform* is complex.

The paradigm is:

```
Sensor input (vision + audio) → AI model → Spoken response
```

That's it. Camera frames and microphone audio go in. The AI processes both. Spoken words come out. Everything else — the Swift code, the Xcode project, the glasses SDK, the WebRTC streaming, the 56-tool gateway — is infrastructure that serves this core loop.

We asked: **what is the minimum viable implementation of this paradigm on a Mac, using Python, with no iOS toolchain, no glasses, and no gateway?**

---

## Chapter 3: The Baseline — vision.py (58 Lines)

We started with the simplest possible version: a script that takes screenshots and asks GPT-4o about them.

```
Every 5 seconds:
  1. screencapture → JPEG file
  2. base64-encode the JPEG
  3. Send to GPT-4o REST API with a text prompt
  4. Print the text response
```

58 lines. Zero external dependencies (uses only Python standard library). No voice. No real-time interaction. Just a loop that asks "what's on my screen?" and prints the answer.

This was the baseline. In IONM terms: the pre-operative recording. Simple, clean, known-good.

**File:** `02-the-code/baseline/vision.py`

---

## Chapter 4: The PRD — Claude Evaluates Three Architectures

We then asked Claude (Anthropic's AI coding assistant) to evaluate how to add voice. Claude produced a formal Product Requirements Document comparing three approaches:

| Approach | Description | Added Lines | Latency | Cost |
|---|---|---|---|---|
| **OpenAI Realtime API** | Single WebSocket, native voice | +121 | ~300ms | $0.06/min |
| **Whisper + GPT-4o + TTS** | Three serial API calls | +161 | ~2s | $0.04/min |
| **Local-First (all offline)** | On-device models, no network | +241 + 8GB | ~3-6s | $0.00 |

The PRD analyzed each approach using formal logic, Kolmogorov complexity, and a weighted decision matrix. The conclusion: **Approach 1 dominates.** Fewest lines of code, lowest latency, highest voice quality, single dependency.

**File:** `03-architecture-docs/vision-voice-prd-coa.md`

---

## Chapter 5: The Implementation — vision_voice.py (255 Lines)

Claude then wrote the complete implementation. The key design decisions:

1. **Single WebSocket** — One persistent connection carries all traffic (audio in, audio out, screenshots, transcripts, control signals). This is VisionClaw's paradigm distilled to its minimum: one wire, all modalities.

2. **Three async loops** — Microphone capture, screenshot capture, and response handling run concurrently. This mirrors VisionClaw's architecture (audio pipeline + video pipeline + session management) but in 255 lines instead of 5,000+.

3. **Feedback suppression** — When the AI speaks, the microphone sends silence. VisionClaw solves this in AudioManager.swift with audio session management. We solved it with a boolean flag.

4. **Server-side VAD** — Voice Activity Detection runs on OpenAI's servers, not locally. VisionClaw delegates this to Gemini's server-side VAD. Same pattern, different vendor.

5. **Interrupt support** — If you speak while the AI is talking, it stops. VisionClaw handles this through Gemini's interrupt_response protocol. We handle it by clearing the audio buffer and unmuting the mic.

**The paradigm is identical. The implementation is 20x smaller.**

**File:** `02-the-code/realtime/vision_voice.py`

---

## Chapter 6: What We Learned

### What VisionClaw taught us:
- The paradigm: sensor → model → voice response
- That server-side VAD is better than local VAD
- That feedback suppression is essential (the AI hearing itself creates loops)
- That prebuffering audio prevents choppy playback
- That interrupts must clear the playback buffer, not just stop generation

### What we didn't need from VisionClaw:
- iOS/Swift/Xcode (Python works fine)
- Meta Ray-Ban SDK (a screenshot command works fine)
- Google Gemini (OpenAI Realtime API works fine)
- WebRTC/TURN servers (everything runs locally)
- A 56-tool gateway (we just needed seeing and speaking)

### What Claude provided:
- Architecture evaluation (the PRD with three COAs)
- Complete implementation in a single conversation
- Knowledge of the OpenAI Realtime API protocol
- Awareness of pitfalls (feedback loops, audio buffering, interrupt handling)

---

## Chapter 7: Why This Matters for Neurologists

You are not a software engineer. You don't need to be.

What you need to understand is that the distance between "a complex platform that seems unapproachable" and "a simple script you can run and modify" is often shorter than it appears. The paradigm — the core pattern of how the system works — is usually simple. The platform — the infrastructure built around it — is what creates the complexity.

VisionClaw's paradigm: **see + hear → think → speak.**
Your IONM paradigm: **acquire signals → compare to baseline → report changes.**

Both are simple. Both are implemented in complex systems. Both can be understood by studying the paradigm first and the platform second.

This folder contains the paradigm. The platform is in the parent repository if you ever want to go deeper. But you don't need to.

---

## The Build Timeline

```
Day 0:  Read VisionClaw source code
        Understand the paradigm: vision + audio → model → voice
        Note key patterns: server-side VAD, feedback suppression, prebuffering

Day 0:  Write vision.py (58 lines)
        Baseline: screenshot → GPT-4o → text response
        Prove the vision channel works

Day 0:  Claude produces PRD with three architectures
        Evaluate complexity, latency, cost, trade-offs
        Select COA 1: OpenAI Realtime API

Day 0:  Claude writes vision_voice.py (255 lines)
        Full real-time voice + vision + interrupt support
        Demo running on a Mac, shown to Brian on a video call

Day 0:  Brian says "Oh, it's... shit. They're recording us."
        Maximum KL divergence event.
```

It was all one day. One human. One AI coding assistant. One paradigm borrowed from VisionClaw, implemented from scratch without VisionClaw's platform.
