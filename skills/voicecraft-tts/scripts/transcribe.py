#!/usr/bin/env python3
"""Transcribe audio with the VoiceCraft (tts.wangwangit.com) endpoint.

    python transcribe.py recording.mp3
    python transcribe.py speech.wav --token sk-your-siliconflow-key
"""

import argparse
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
import uuid

API = "https://tts.wangwangit.com/v1/audio/transcriptions"
MAX_BYTES = 10 * 1024 * 1024


def build_multipart(fields, file_field, file_path):
    boundary = "----voicecraft" + uuid.uuid4().hex
    parts = []
    for key, value in fields.items():
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n'
            f"{value}\r\n".encode("utf-8")
        )
    name = os.path.basename(file_path)
    mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
    with open(file_path, "rb") as handle:
        data = handle.read()
    parts.append(
        (
            f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; '
            f'filename="{name}"\r\nContent-Type: {mime}\r\n\r\n'
        ).encode("utf-8")
        + data
        + b"\r\n"
    )
    parts.append(f"--{boundary}--\r\n".encode("utf-8"))
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def transcribe(path, token=None, timeout=180, retries=2):
    if not os.path.isfile(path):
        raise SystemExit(f"No such file: {path}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"{path} is {size} bytes; the limit is {MAX_BYTES}")

    fields = {"token": token} if token else {}
    body, content_type = build_multipart(fields, "file", path)
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            API,
            data=body,
            headers={
                "Content-Type": content_type,
                "Referer": "https://tts.wangwangit.com/",
                "User-Agent": "voicecraft-tts-skill/1.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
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


def main(argv=None):
    parser = argparse.ArgumentParser(description="VoiceCraft speech-to-text")
    parser.add_argument("audio", help="mp3, wav, m4a, flac, aac, ogg, webm, amr or 3gp")
    parser.add_argument("--token", help="SiliconFlow API key; omit to use the shared default")
    parser.add_argument("-o", "--output", help="also write the text to this file")
    args = parser.parse_args(argv)

    result = transcribe(args.audio, token=args.token)
    text = result.get("text", "")
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(text)
        print(f"saved {args.output}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
