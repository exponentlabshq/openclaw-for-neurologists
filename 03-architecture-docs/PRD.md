# VisionClaw: iPhone Hello World PRD

## Goal

Get VisionClaw running on a physical iPhone with voice + vision working end-to-end. The user speaks, the AI sees through the iPhone camera and responds via voice. No glasses required.

## Non-Goals

- Meta Ray-Ban glasses pairing
- WebRTC live POV streaming to a viewer
- VisionClaw gateway / agentic tool-calling (can be added later)

## Prerequisites

| Item | How to Get It |
|------|---------------|
| iPhone running iOS 17.0+ | Physical device (simulator won't work -- needs real camera + mic) |
| Xcode 15.0+ | Mac App Store |
| Apple Developer account | https://developer.apple.com (free tier works for personal device) |
| Gemini API key | https://aistudio.google.com/apikey (free) |

## Setup Steps

### 1. Create Secrets.swift

Copy the template and fill in your Gemini key:

```
cp samples/CameraAccess/CameraAccess/Secrets.swift.example \
   samples/CameraAccess/CameraAccess/Secrets.swift
```

Edit `Secrets.swift`:

```swift
enum Secrets {
  static let geminiAPIKey = "YOUR_REAL_GEMINI_KEY_HERE"

  // Leave these as placeholders for now (gateway not needed for hello world)
  static let visionClawHost = "http://YOUR_MAC_HOSTNAME.local"
  static let visionClawPort = 18789
  static let visionClawHookToken = "YOUR_VISIONCLAW_HOOK_TOKEN"
  static let visionClawGatewayToken = "YOUR_VISIONCLAW_GATEWAY_TOKEN"

  static let webrtcSignalingURL = "ws://YOUR_MAC_IP:8080"
}
```

### 2. Open the Xcode project

```
open samples/CameraAccess/CameraAccess.xcodeproj
```

### 3. Configure signing

1. Select the **CameraAccess** target
2. Go to **Signing & Capabilities**
3. Set your **Team** (your Apple Developer account)
4. Xcode will auto-generate a provisioning profile

### 4. Connect iPhone and build

1. Plug in your iPhone via USB (or use wireless debugging)
2. Select your iPhone as the build destination in the Xcode toolbar
3. **Cmd+R** to build and run
4. On first launch, trust the developer certificate on your iPhone: **Settings > General > VPN & Device Management**

### 5. Grant permissions

On first use, the app will request:

| Permission | Required | Why |
|------------|----------|-----|
| Camera | Yes | Video frames sent to Gemini at ~1fps |
| Microphone | Yes | Voice input streamed to Gemini at 16kHz |

Grant both. The app won't function without them.

## Hello World Flow

```
Launch app
    |
    v
Home screen appears
    |
    v
Tap "Start on iPhone"
    |
    v
Camera preview appears (iPhone back camera)
    |
    v
Tap the "AI" button
    |
    v
Status pill turns green: "Gemini"
    |
    v
Speak: "What do you see?"
    |
    v
Gemini responds via voice describing what the camera sees
```

## What Happens Under the Hood

```
iPhone Camera (30fps) --[throttle]--> 1fps JPEG (50% quality) --[WebSocket]--> Gemini Live API
iPhone Mic (16kHz PCM) --[100ms chunks]--> [WebSocket]--> Gemini Live API
                                                              |
Gemini Live API --[24kHz PCM audio]--> iPhone Speaker          |
Gemini Live API --[text transcripts]--> UI overlay             |
```

- Audio session mode: `.voiceChat` (built-in echo cancellation for co-located mic + speaker)
- Model: `gemini-2.5-flash-native-audio-preview`
- Connection: single persistent WebSocket

## Success Criteria

| Criteria | How to Verify |
|----------|---------------|
| App launches without crash | Tap app icon, see home screen |
| Camera preview works | Tap "Start on iPhone", see live camera feed |
| Gemini connects | Tap AI button, status pill turns green "Gemini" |
| Voice input works | Speak, see your transcript appear on screen |
| Voice output works | Hear Gemini respond through iPhone speaker |
| Vision works | Point camera at something, ask "what do you see?", get accurate description |

## Architecture (Hello World Subset)

```
CameraAccessApp.swift          -- App entry, DAT SDK init
    |
MainAppView.swift              -- Routes to HomeScreen or StreamSession
    |
HomeScreenView.swift           -- "Start on iPhone" button
    |
StreamSessionView.swift        -- Manages camera + AI sessions
    |
    +-- IPhoneCameraManager.swift   -- AVCaptureSession (back camera, 30fps)
    +-- GeminiSessionViewModel.swift -- Session lifecycle, wires everything together
         |
         +-- GeminiLiveService.swift -- WebSocket to Gemini Live API
         +-- AudioManager.swift      -- Mic capture (16kHz) + audio playback (24kHz)
         +-- GeminiConfig.swift      -- API key, model, system prompt
```

## Files That Matter

| File | Role |
|------|------|
| `Secrets.swift` | Your API key (gitignored, you create this) |
| `Gemini/GeminiConfig.swift` | Model selection, audio/video params, system prompt |
| `Gemini/GeminiLiveService.swift` | WebSocket protocol implementation |
| `Gemini/AudioManager.swift` | PCM audio capture + playback |
| `Gemini/GeminiSessionViewModel.swift` | Orchestrates the session |
| `iPhone/IPhoneCameraManager.swift` | Camera capture for iPhone mode |
| `Views/StreamView.swift` | UI with AI button and camera preview |
| `Views/Components/GeminiOverlayView.swift` | Status pills, transcripts, tool call status |

## Troubleshooting

| Problem | Fix |
|---------|-----|
| "Gemini API key not configured" | Check `Secrets.swift` has your real key, not the placeholder |
| No camera preview | Grant camera permission in iOS Settings |
| AI doesn't hear you | Grant microphone permission; speak clearly at normal volume |
| Echo/feedback loop | Turn down volume; `.voiceChat` mode should handle this automatically |
| Build fails on signing | Set your Team in Xcode target signing settings |
| App won't install | Trust developer cert: Settings > General > VPN & Device Management |

## What's NOT Wired Up (Yet)

These exist in the codebase but aren't needed for the hello world:

- **VisionClaw Gateway** (`VisionClaw/` directory) -- agentic tool-calling via an external gateway. Requires a separate server running on your Mac. The app gracefully handles this being absent (status pill shows "No VisionClaw").
- **WebRTC streaming** (`WebRTC/` directory) -- live POV streaming to a remote viewer. Requires a signaling server.
- **Meta Ray-Ban glasses** -- requires Meta AI app, Developer Mode enabled, and glasses pairing via DAT SDK.
