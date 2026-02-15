# VisionClaw Vision+Voice: How It Works

## For the Clinician

VisionClaw is a real-time AI assistant that **sees your screen and talks with you** using natural speech. Think of it as a second pair of eyes with a voice — analogous to how a clinical scribe observes and responds, but operating on your computer display.

## The Three Parallel Processes

The system runs three concurrent loops, much like parallel neural pathways:

1. **Microphone Stream** — Continuously captures speech from your microphone and sends raw audio to OpenAI's Realtime API. Voice Activity Detection (VAD) on the server determines when you start and stop speaking, similar to how auditory cortex segments speech from silence.

2. **Screen Capture Loop** — Every 5 seconds, the system takes a screenshot, encodes it, and sends it to the AI as visual context. This periodic sampling gives the model an updating "visual field" of your workspace.

3. **Response Loop** — Receives the AI's spoken audio and text transcripts, playing speech back through your speakers. When the AI speaks, the microphone is muted to prevent feedback — a simple inhibition mechanism.

## Key Behaviors

- **Interruption support**: Speaking mid-response stops the AI immediately, clearing its audio buffer.
- **Prebuffering**: 150ms of audio is buffered before playback begins, reducing choppy output.
- **Transcription**: Both your speech and the AI's responses are transcribed and printed to the console.

## In Short

User speech and screen images flow in; AI voice and text flow out — continuously, in real time.

---

# The Mathematics Behind the Learning: A Neurologist's Guide

## Priors — The Brain's Expectations

Before a single photon hits the retina, your visual cortex already has a prediction about what it will see. These predictions are **priors**: probability distributions encoding what the brain expects given everything it has learned so far.

This is not metaphor. Predictive coding theory — now well-supported by EEG mismatch negativity studies and work on the N400 ERP component — holds that cortical hierarchies are constantly generating top-down predictions. Each layer tells the layer below it what signal to expect. The prior is that prediction, expressed as a probability distribution.

In a language model like the one powering VisionClaw, priors take a similar form. Before generating each word, the model holds a probability distribution over all possible next tokens, shaped by every preceding token and image it has received. The 5-second screenshots VisionClaw sends are continuously updating the model's priors — the same way saccades update the brain's internal scene representation.

## Surprise — The Teaching Signal

When prediction and reality diverge, the brain generates a **prediction error**. Neurologically, this is literal: dopaminergic neurons in the VTA fire when an outcome is *better* than expected (positive prediction error) and suppress firing when it is *worse* (negative prediction error). This is the Schultz reward prediction error, and it is the mechanism by which the basal ganglia learn.

In information theory, the equivalent quantity is called **surprise** (or surprisal): the negative log-probability of an observation under the current model.

```
surprise = -log P(observation | current model)
```

An expected event (high prior probability) produces low surprise. A rare event produces high surprise. When VisionClaw's underlying model encounters a screenshot that contradicts its running context — say, you suddenly switch from a code editor to a brain MRI viewer — the surprise is high, and the model's next response will reflect that large update.

This is precisely what happens in the conversation transcript: the model's initial prior was "user is coding in VS Code." When the screen changed to show a video call, the model produced a noticeably different response — it had been surprised.

## Kullback-Leibler Divergence — Measuring How Much the Brain Must Update

Now the central question: **how far apart are the old belief and the new belief?** This distance is the Kullback-Leibler (KL) divergence.

```
D_KL(P_new || P_old) = Σ P_new(x) * log[ P_new(x) / P_old(x) ]
```

Read this as: "Summing over all possible states of the world, how much more surprised would I be if I were still using my old beliefs instead of my new ones?"

For a neurologist, the most intuitive frame is **the free energy principle** (Friston, 2010). Karl Friston's formulation proposes that the brain minimizes *variational free energy*, which is an upper bound on surprise. The core term in that free energy is a KL divergence — between the brain's approximate posterior (what it now believes after seeing data) and its prior (what it believed before).

- **KL divergence is large**: the new evidence has forced a big belief revision. Clinically, think of the orienting response — pupil dilation, galvanic skin response, N200 ERP deflection — all markers of a large KL update.
- **KL divergence is small**: the new evidence was roughly expected. The prior was already good. No orienting response. No learning needed.

### A Clinical Analogy

Consider a neurologist reviewing serial MRIs of an MS patient:

| Scenario | Prior | Observation | KL Divergence | Clinical Feeling |
|---|---|---|---|---|
| Stable disease | "No new lesions" | No new lesions | Near zero | Unsurprised, no plan change |
| New lesion | "No new lesions" | New T2 lesion | Moderate | Pause, reconsider treatment |
| Unexpected resolution | "Lesion stable" | Lesion shrinking | High | Genuine surprise, update model of disease course |

Each row is a KL divergence event. The "clinical feeling" column is your subjective experience of the mathematical update.

## Why This Matters for VisionClaw

VisionClaw's model is doing something structurally identical to what your cortex does during a patient encounter:

1. It holds a **prior** over what it expects to see and hear (shaped by the conversation so far and the most recent screenshot).
2. Each new screenshot and audio segment generates **surprise** proportional to how much the observation diverges from that prior.
3. The model updates its internal state, and the **KL divergence** between the old and new state determines how dramatically its next response shifts.

The `temperature` parameter in VisionClaw's configuration (set to 0.8) controls the entropy of the output distribution — loosely analogous to cortical excitability or the gain on prediction errors. Higher temperature: more exploratory, noisier responses. Lower temperature: more conservative, higher-confidence outputs. A clinician adjusting diagnostic confidence based on context is performing a similar gain modulation.

## Recommended Reading

- Friston, K. (2010). *The free-energy principle: a unified brain theory?* Nature Reviews Neuroscience, 11(2), 127-138.
- Schultz, W., Dayan, P., & Montague, P.R. (1997). *A neural substrate of prediction and reward.* Science, 275(5306), 1593-1599.
- Rao, R.P. & Ballard, D.H. (1999). *Predictive coding in the visual cortex.* Nature Neuroscience, 2(1), 79-87.
- Clark, A. (2013). *Whatever next? Predictive brains, situated agents, and the future of cognitive science.* Behavioral and Brain Sciences, 36(3), 181-204.
