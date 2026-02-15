# Vision-Voice PRD: Three Divergent Courses of Action

## Status Quo

`vision.py` captures screenshots at interval `t`, encodes to base64, sends to GPT-4o, prints text response. The pipeline is:

```
screencapture -> base64 -> GPT-4o -> stdout
```

Kolmogorov complexity of current system: **K(vision.py) ~ 59 lines**. Minimal description length. No audio I/O, no bidirectional state, no session persistence.

The goal: add interactive voice so you can **talk to the AI** while it **sees your screen** and **speaks back**.

---

## Formal Framework

We define the system as a tuple `S = (V, A_in, A_out, M, C)` where:
- `V` = vision channel (screen capture)
- `A_in` = audio input (microphone)
- `A_out` = audio output (speaker)
- `M` = model inference
- `C` = conversational context

**Propositional atoms:**
- `p`: system captures vision
- `q`: system accepts voice input
- `r`: system produces voice output
- `s`: system maintains conversational state
- `t`: system operates in real-time (latency < 500ms)

**Current state:** `p ^ ~q ^ ~r ^ ~s ^ ~t`
**Target state:** `p ^ q ^ r ^ s ^ t`

**Modal necessity:** `Box(p ^ q -> Diamond(r))` -- if the system sees and hears, it must possibly speak.

**Second-order constraint:** `ForAll P: Property(P) -> (P(latency) < P(accuracy) in priority ordering)` -- for interactive voice, latency dominance over accuracy is a universal property across all viable architectures.

**Third-order selection criterion:** `ForAll F: Framework(F) -> (ForAll P: Property(P) -> K(F|P) <= K(G|P))` implies `F` is preferred over `G` -- choose the course of action whose Kolmogorov complexity, conditioned on every required property, is minimized.

---

## COA 1: OpenAI Realtime API (Minimal Delta)

### Logic

**Predicate:** `Realtime(x) := NativeWebSocket(x) ^ FullDuplex(x) ^ VisionCapable(x)`

`Realtime(OpenAI_Realtime_API)` is **true** as of `gpt-4o-realtime-preview`.

**Modal:** `Box(Realtime(x) -> Diamond(t ^ q ^ r ^ s))` -- a realtime API necessarily enables the possibility of all target atoms.

**Boolean minimization:** We need to add `{q, r, s, t}` to the current `{p}`. This COA adds all four atoms with a **single new dependency** (OpenAI Realtime API). By Quine-McCluskey, this is the minimal cover.

### Architecture

```
                    +------ WebSocket (persistent) ------+
                    |                                     |
screencapture ------+---> OpenAI Realtime API             |
mic (pyaudio) ------+     gpt-4o-realtime-preview         |
                          |                               |
                          +---> audio delta chunks -----> speaker (pyaudio)
                          +---> text transcript --------> stdout
```

### Implementation

```
vision.py (59 LOC) -> vision_voice.py (~180 LOC)
```

**New dependencies:** `pyaudio`, `websockets`

**Delta from status quo:**
1. Open persistent WebSocket to `wss://api.openai.com/v1/realtime`
2. Configure session: `input_audio_transcription`, `modalities: ["text", "audio"]`
3. Stream mic PCM16 at 24kHz via `input_audio_buffer.append`
4. Send screen captures as `input_image` on conversation items at ~1fps
5. Receive `response.audio.delta` chunks, play through speaker
6. Handle `conversation.item.created` for turn management

**K-complexity estimate:** ~180 LOC. **Delta K = +121 LOC.**

### Tradeoffs

| Dimension | Value |
|-----------|-------|
| Latency | ~300ms (native streaming, no TTS hop) |
| Complexity | Lowest (single API, single socket) |
| Cost | ~$0.06/min audio + vision tokens |
| Vendor lock | OpenAI only |
| Voice quality | High (native GPT-4o voice) |

### Verdict

**K-optimal.** Minimum description length to reach target state. Preferred by third-order selection criterion.

---

## COA 2: Whisper + GPT-4o + TTS Pipeline (Modular Composition)

### Logic

**Predicate:** `Modular(x) := Decomposable(x) ^ IndependentlyReplaceable(x)`

**Higher-order:** `ForAll f: Component(f) -> Exists g: (g != f ^ Substitutable(g, f))` -- every component has at least one substitute. This is the **open-world** property that COA 1 lacks.

**Modal:** `Diamond(ForAll c: Component(c) -> ~OpenAI(c))` -- it is possible that no component is OpenAI. The system is **contingently** OpenAI, not **necessarily** so.

**Predicate (second-order):** `ForAll R: Relation(R) -> (R(STT, LLM) = text ^ R(LLM, TTS) = text)` -- all inter-component relations are mediated by text. This is the **lingua franca** property that enables substitutability.

### Architecture

```
mic -----> Whisper API -----> text -----> GPT-4o (+ screenshot) -----> text -----> TTS API -----> speaker
           (STT)                         (reasoning)                              (speech)
```

Three serial API calls per turn. Each independently swappable.

### Implementation

```
vision.py (59 LOC) -> vision_voice.py (~220 LOC)
```

**New dependencies:** `pyaudio`, `openai` SDK

**Delta from status quo:**
1. Continuous mic capture with voice activity detection (VAD) via energy threshold
2. On speech end: send PCM to `whisper-1` -> get transcript
3. Append transcript + latest screenshot to GPT-4o chat completions (existing `ask()` extended)
4. Send response text to `tts-1` with `nova` voice -> receive PCM stream
5. Play audio chunks as they arrive
6. Maintain `messages[]` array for conversational context

**K-complexity estimate:** ~220 LOC. **Delta K = +161 LOC.**

### Tradeoffs

| Dimension | Value |
|-----------|-------|
| Latency | ~1.5-2.5s (3 serial API hops) |
| Complexity | Medium (3 APIs, but simple REST calls) |
| Cost | ~$0.04/min (Whisper cheap, TTS cheap) |
| Vendor lock | Low (swap any component) |
| Voice quality | Good (TTS-1 voices are solid) |

### Verdict

**Substitutability-optimal.** Higher K than COA 1, but satisfies the open-world second-order property. Choose this if vendor independence is a hard constraint: `Box(~VendorLock) -> COA2`.

---

## COA 3: Local-First with Whisper.cpp + Llava + Piper TTS (Sovereign)

### Logic

**Predicate:** `Sovereign(x) := Local(x) ^ NoNetwork(x) ^ NoAPIKey(x)`

**Modal (deontic):** `Ought(Sovereign(x)) if Obligated(Privacy(user))` -- if the user is under privacy obligations, sovereignty is a normative requirement.

**Boolean:** `Sovereign(x) -> (~CloudSTT(x) ^ ~CloudLLM(x) ^ ~CloudTTS(x))` = `~p1 ^ ~p2 ^ ~p3`. Complete negation of all cloud atoms.

**Third-order:** `ForAll F: Framework(F) -> ForAll P: Property(P) -> ForAll Q: Quality(Q) -> (Sovereign(F) -> Q(latency|F) is bounded by hardware, not network)` -- sovereignty transforms latency from a network-bound quality to a compute-bound quality. This changes the optimization surface entirely.

### Architecture

```
mic -----> whisper.cpp -----> text -----> llava/llama.cpp -----> text -----> piper-tts -----> speaker
           (local STT)                   (local VLM,                        (local TTS)
                                          sees screenshot)
```

Zero network calls. Runs on Mac with Apple Silicon.

### Implementation

```
vision.py (59 LOC) -> vision_voice.py (~300 LOC) + model downloads (~8GB)
```

**New dependencies:** `pyaudio`, `whisper-cpp-python`, `llama-cpp-python`, `piper-tts`

**Delta from status quo:**
1. Load whisper.cpp `base.en` model (~150MB) for STT
2. Load LLaVA 1.6 7B Q4 via llama.cpp (~4GB) for vision+language
3. Load Piper TTS `en_US-amy-medium` (~100MB) for speech synthesis
4. VAD via `webrtcvad` or energy gating
5. On speech end: whisper.cpp transcribe -> LLaVA inference with screenshot -> Piper synthesis -> play
6. All inference on-device via Metal/CoreML acceleration

**K-complexity estimate:** ~300 LOC + 8GB models. **Delta K = +241 LOC + model complexity.**

### Tradeoffs

| Dimension | Value |
|-----------|-------|
| Latency | ~2-6s (hardware dependent; M1 Pro ~3s) |
| Complexity | Highest (model management, VRAM budgets) |
| Cost | $0.00/min (after model download) |
| Vendor lock | None |
| Voice quality | Moderate (Piper is decent, not GPT-4o-level) |
| Privacy | Total (nothing leaves the machine) |

### Verdict

**Sovereignty-optimal.** Highest K, but uniquely satisfies `Box(Local(x))`. The only COA where `~Exists n: NetworkCall(n)`. Choose this if `Obligated(Privacy)` or if operating in air-gapped / offline environments.

---

## Decision Matrix

| Criterion | Weight | COA 1: Realtime | COA 2: Pipeline | COA 3: Local |
|-----------|--------|-----------------|-----------------|--------------|
| K-complexity (lower=better) | 0.25 | **+121 LOC** | +161 LOC | +241 LOC |
| Latency | 0.25 | **~300ms** | ~2s | ~3-6s |
| Modularity | 0.15 | Low | **High** | Medium |
| Cost/min | 0.10 | $0.06 | **$0.04** | **$0.00** |
| Privacy | 0.10 | Low | Low | **Total** |
| Voice quality | 0.15 | **Native** | Good | Moderate |
| **Weighted score** | | **0.87** | **0.68** | **0.58** |

## Recommendation

**COA 1** (OpenAI Realtime API) dominates under Kolmogorov-optimal selection. It achieves the target state `p ^ q ^ r ^ s ^ t` with minimum description length and minimum latency. It is the unique COA satisfying `t` (real-time) without qualification.

If the constraint set changes -- `Box(~VendorLock)` forces COA 2, `Box(Local)` forces COA 3 -- the recommendation inverts accordingly. The three COAs span the Pareto frontier; no fourth option dominates any of them on all dimensions.
