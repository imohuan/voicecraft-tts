#!/usr/bin/env python3
"""Generate speech with the free VoiceCraft (tts.wangwangit.com) endpoint.

    python tts.py "你好，世界" -o out.mp3
    python tts.py --file book.txt --voice zh-CN-YunxiNeural --speed 1.2 -o book.mp3
    python tts.py --ssml "<speak ...>...</speak>" -o out.mp3
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.request

API = "https://tts.wangwangit.com/v1/audio/speech"
DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"


def request(payload, timeout=180, retries=2):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            API,
            data=body,
            headers={
                "Content-Type": "application/json",
                "Accept": "audio/mpeg",
                "Referer": "https://tts.wangwangit.com/",
                "User-Agent": "voicecraft-tts-skill/1.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read(), resp.headers.get("Content-Type", "")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "ignore")
            if exc.code == 429 and attempt < retries:
                time.sleep(5 * (attempt + 1))
                continue
            raise SystemExit(f"HTTP {exc.code}: {detail}") from None
        except urllib.error.URLError as exc:
            if attempt < retries:
                time.sleep(2)
                continue
            raise SystemExit(f"Network error: {exc.reason}") from None


def speak(text=None, ssml=None, voice=DEFAULT_VOICE, speed=1.0, pitch=0,
          volume=0, style="general"):
    if ssml:
        payload = {"format": "ssml", "ssml": ssml}
    else:
        if not text or not text.strip():
            raise SystemExit("Empty text; pass a string, --file, or --ssml")
        payload = {
            "input": text,
            "voice": voice,
            "speed": float(speed),
            "pitch": str(pitch),
            "volume": float(volume),
            "style": style,
        }
    audio, content_type = request(payload)
    if "json" in content_type:
        raise SystemExit(f"API error: {audio.decode('utf-8', 'ignore')}")
    return audio


def main(argv=None):
    parser = argparse.ArgumentParser(description="VoiceCraft text-to-speech")
    parser.add_argument("text", nargs="?", help="text to read")
    parser.add_argument("--file", help="read the text from a UTF-8 file")
    parser.add_argument("--ssml", help="raw SSML document (overrides other text)")
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--speed", type=float, default=1.0)
    parser.add_argument("--pitch", type=int, default=0)
    parser.add_argument("--volume", type=float, default=0)
    parser.add_argument("--style", default="general")
    parser.add_argument("-o", "--output", default="output.mp3")
    args = parser.parse_args(argv)

    text = args.text
    if args.file:
        with open(args.file, "r", encoding="utf-8") as handle:
            text = handle.read()

    audio = speak(text=text, ssml=args.ssml, voice=args.voice, speed=args.speed,
                  pitch=args.pitch, volume=args.volume, style=args.style)
    with open(args.output, "wb") as handle:
        handle.write(audio)
    print(f"saved {args.output} ({len(audio)} bytes)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
