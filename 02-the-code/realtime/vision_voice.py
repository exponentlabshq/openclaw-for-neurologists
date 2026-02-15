#!/usr/bin/env python3
"""VisionClaw Vision+Voice: Talk to GPT-4o while it sees your screen."""

import asyncio, base64, json, os, subprocess, sys, time
from pathlib import Path
import sounddevice as sd
import websockets

WS_URL = "wss://api.openai.com/v1/realtime?model=gpt-realtime"
SAMPLE_RATE = 24000
CHANNELS = 1
CHUNK_MS = 60
SCREENSHOT_INTERVAL = 5


def load_env():
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                os.environ[k.strip()] = v.strip()


def screenshot_b64() -> str:
    path = "/tmp/visionclaw.jpg"
    subprocess.run(["screencapture", "-x", "-t", "jpg", path], check=True)
    return base64.b64encode(Path(path).read_bytes()).decode()


async def send(ws, obj):
    await ws.send(json.dumps(obj))


async def mic_stream(ws, stop_event, mic_muted):
    """Capture mic audio and stream to the Realtime API."""
    loop = asyncio.get_event_loop()
    chunk_size = int(SAMPLE_RATE * CHUNK_MS / 1000)
    silence = base64.b64encode(b"\x00" * (chunk_size * 2)).decode()

    def callback(indata, frames, time_info, status):
        if status:
            print(f"[mic] {status}", flush=True)
        if mic_muted.is_set():
            # Send silence while AI is speaking to prevent feedback loop
            audio_b64 = silence
        else:
            audio_b64 = base64.b64encode(bytes(indata)).decode()
        asyncio.run_coroutine_threadsafe(
            send(ws, {"type": "input_audio_buffer.append", "audio": audio_b64}),
            loop,
        )

    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=chunk_size,
        dtype="int16",
        channels=CHANNELS,
        callback=callback,
    ):
        print("[mic] Listening... speak anytime.", flush=True)
        while not stop_event.is_set():
            await asyncio.sleep(0.1)


async def screenshot_loop(ws, stop_event):
    """Periodically inject screenshots as silent context."""
    while not stop_event.is_set():
        await asyncio.sleep(SCREENSHOT_INTERVAL)
        try:
            img = screenshot_b64()
            await send(ws, {
                "type": "conversation.item.create",
                "item": {
                    "type": "message",
                    "role": "user",
                    "content": [
                        {"type": "input_image", "image_url": f"data:image/jpeg;base64,{img}"}
                    ],
                },
            })
            print(f"[screen] Captured at {time.strftime('%H:%M:%S')}", flush=True)
        except Exception as e:
            print(f"[screen] Error: {e}", flush=True)


async def receive_loop(ws, stop_event, mic_muted):
    """Receive server events: play audio, print transcripts."""
    audio_buf = bytearray()
    buf_lock = __import__("threading").Lock()
    playback_ready = __import__("threading").Event()
    PREBUFFER_BYTES = SAMPLE_RATE * 2 * 150 // 1000  # 150ms of audio before playback starts

    def speaker_callback(outdata, frames, time_info, status):
        bytes_needed = frames * 2  # int16 = 2 bytes per sample
        if not playback_ready.is_set():
            outdata[:] = b"\x00" * bytes_needed
            return
        with buf_lock:
            available = min(len(audio_buf), bytes_needed)
            if available > 0:
                outdata[:available] = bytes(audio_buf[:available])
                del audio_buf[:available]
            if available < bytes_needed:
                outdata[available:] = b"\x00" * (bytes_needed - available)

    with sd.RawOutputStream(
        samplerate=SAMPLE_RATE,
        blocksize=int(SAMPLE_RATE * CHUNK_MS / 1000),
        dtype="int16",
        channels=CHANNELS,
        callback=speaker_callback,
        latency="low",
    ):
        try:
            async for raw in ws:
                if stop_event.is_set():
                    break
                msg = json.loads(raw)
                t = msg.get("type", "")

                if t == "response.audio.delta":
                    mic_muted.set()  # Mute mic while AI is speaking
                    pcm = base64.b64decode(msg["delta"])
                    with buf_lock:
                        audio_buf.extend(pcm)
                        if not playback_ready.is_set() and len(audio_buf) >= PREBUFFER_BYTES:
                            playback_ready.set()

                elif t == "response.audio_transcript.delta":
                    print(msg.get("delta", ""), end="", flush=True)

                elif t == "response.audio_transcript.done":
                    print(flush=True)

                elif t == "response.done":
                    # Wait for buffered audio to drain before unmuting mic
                    while True:
                        with buf_lock:
                            if len(audio_buf) == 0:
                                break
                        await asyncio.sleep(0.05)
                    await asyncio.sleep(0.2)
                    playback_ready.clear()
                    mic_muted.clear()

                elif t == "input_audio_buffer.speech_started":
                    mic_muted.clear()  # Unmute so user can interrupt
                    print("\n[you] ...", end="", flush=True)
                    # Clear buffered audio to allow interruption
                    with buf_lock:
                        audio_buf.clear()
                    playback_ready.clear()

                elif t == "input_audio_buffer.speech_stopped":
                    print(" [thinking]", flush=True)

                elif t == "conversation.item.input_audio_transcription.completed":
                    transcript = msg.get("transcript", "").strip()
                    if transcript:
                        print(f"[you] {transcript}", flush=True)

                elif t == "error":
                    print(f"[error] {msg.get('error', msg)}", flush=True)

                elif t == "session.created":
                    print("[connected] Session ready.", flush=True)

                elif t == "session.updated":
                    print("[config] Session configured.", flush=True)

        except websockets.exceptions.ConnectionClosed as e:
            print(f"[ws] Connection closed: {e}", flush=True)


async def main():
    load_env()

    if "OPENAI_API_KEY" not in os.environ:
        print("Error: Set OPENAI_API_KEY in .env or environment.")
        sys.exit(1)

    instructions = (
        "You are a helpful AI assistant. You can see the user's screen via periodic "
        "screenshots. When the user asks what you see, describe the screen contents. "
        "Be concise and conversational. Respond with voice."
    )

    headers = {
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        "OpenAI-Beta": "realtime=v1",
    }

    print("Connecting to OpenAI Realtime API...")
    async with websockets.connect(WS_URL, additional_headers=headers) as ws:
        await send(ws, {
            "type": "session.update",
            "session": {
                "modalities": ["audio", "text"],
                "instructions": instructions,
                "voice": "alloy",
                "input_audio_format": "pcm16",
                "output_audio_format": "pcm16",
                "input_audio_transcription": {"model": "whisper-1"},
                "turn_detection": {
                    "type": "server_vad",
                    "threshold": 0.7,
                    "prefix_padding_ms": 300,
                    "silence_duration_ms": 800,
                    "create_response": True,
                    "interrupt_response": True,
                },
                "temperature": 0.8,
            },
        })

        # Send initial screenshot so the model has context from the start
        try:
            img = screenshot_b64()
            await send(ws, {
                "type": "conversation.item.create",
                "item": {
                    "type": "message",
                    "role": "user",
                    "content": [
                        {"type": "input_text", "text": "Here is my current screen:"},
                        {"type": "input_image", "image_url": f"data:image/jpeg;base64,{img}"},
                    ],
                },
            })
            print(f"[screen] Initial capture sent.", flush=True)
        except Exception as e:
            print(f"[screen] Initial capture failed: {e}", flush=True)

        stop_event = asyncio.Event()
        mic_muted = asyncio.Event()  # When set, mic sends silence (AI is speaking)

        try:
            await asyncio.gather(
                mic_stream(ws, stop_event, mic_muted),
                screenshot_loop(ws, stop_event),
                receive_loop(ws, stop_event, mic_muted),
            )
        except KeyboardInterrupt:
            pass
        finally:
            stop_event.set()
            print("\n[done] Goodbye.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[done] Goodbye.")
