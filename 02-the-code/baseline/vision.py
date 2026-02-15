import subprocess, base64, time, os, sys
from pathlib import Path

def screenshot() -> str:
    path = "/tmp/visionclaw.jpg"
    subprocess.run(["screencapture", "-x", "-t", "jpg", path], check=True)
    return base64.b64encode(Path(path).read_bytes()).decode()

def ask(image_b64: str, prompt: str) -> str:
    import urllib.request, json
    body = json.dumps({
        "model": "gpt-4o",
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}}
            ]
        }],
        "max_tokens": 300
    }).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=body,
        headers={
            "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
            "Content-Type": "application/json"
        }
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["choices"][0]["message"]["content"]

def main():
    # Load .env
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        for line in env_path.read_text().splitlines():
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                os.environ[k.strip()] = v.strip()

    prompt = sys.argv[1] if len(sys.argv) > 1 else "What do you see? Be concise."
    interval = int(sys.argv[2]) if len(sys.argv) > 2 else 5

    print(f"Capturing every {interval}s. Prompt: {prompt}")
    print("Ctrl+C to stop.\n")

    while True:
        img = screenshot()
        print(f"[{time.strftime('%H:%M:%S')}] ", end="", flush=True)
        try:
            print(ask(img, prompt))
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(interval)

if __name__ == "__main__":
    main()
