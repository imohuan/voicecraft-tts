---
name: voicecraft-tts
description: Use when you need free text-to-speech or speech-to-text without an API key, or when someone mentions VoiceCraft, tts.wangwangit.com, Edge TTS 在线接口, 免费 TTS 接口, 文字转语音, 语音转文字, 生成配音 mp3. Wraps the public VoiceCraft endpoints /v1/audio/speech and /v1/audio/transcriptions with ready-to-run scripts.
license: MIT
metadata:
  author: imohuan
  version: "1.0.0"
---

# VoiceCraft TTS

Free TTS and transcription through `tts.wangwangit.com`. It is a Cloudflare Worker
built on Microsoft Edge TTS. No key, no login. Two endpoints exist and nothing else
(`/v1/models`, `/health` return 404).

Prefer the bundled scripts over hand-written curl. PowerShell mangles JSON quotes and
you get a confusing `403` or `500` that looks like an API problem. The scripts send
UTF-8 safely.

## Generate speech

```bash
python scripts/tts.py "你好，世界" -o out.mp3
python scripts/tts.py --file long.txt --voice zh-CN-YunxiNeural --speed 1.2 --style cheerful -o long.mp3
python scripts/tts.py --ssml "<speak version='1.0' xml:lang='zh-CN'><voice name='zh-CN-YunxiNeural'>你好</voice></speak>" -o ssml.mp3
```

Endpoint and body, when you call it yourself:

```
POST https://tts.wangwangit.com/v1/audio/speech
Content-Type: application/json

{"input":"文字","voice":"zh-CN-XiaoxiaoNeural","speed":1.0,"pitch":0,"style":"general"}
```

Only `input` is required. The response body is the mp3 itself (24 kHz, 48 kbps,
mono). Errors come back as JSON with an `error.code`.

| Field | Meaning |
| --- | --- |
| speed | multiplier, 1.0 is normal, roughly 0.25-3.0 |
| pitch | Hz offset, about -50 to 50 |
| volume | multiplier offset, default 0 |
| style | `general`, `cheerful`, `newscast`, `calm`, `serious`, ... |

Text over about 1500 characters is split by sentence and stitched back together, so
long input works in one call. SSML mode replaces the rest: send
`{"format":"ssml","ssml":"<speak ...>"}` and the voice and style fields are ignored.

## Transcribe audio

```bash
python scripts/transcribe.py recording.mp3
python scripts/transcribe.py speech.wav --token sk-your-siliconflow-key
```

```
POST https://tts.wangwangit.com/v1/audio/transcriptions
Content-Type: multipart/form-data

file=<audio, <=10MB>  token=<optional>
```

Returns `{"text":"..."}`. Without `token` the worker falls back to a hardcoded
SiliconFlow key that can expire or hit limits at any time. Pass your own
siliconflow.cn key when it matters.

As of late 2026 the shared default key is dead: requests without `token` come back
`500` with `{"error":{"code":"transcription_processing_error"}}` and the message
`语音转录服务暂时不可用`. That is the upstream provider rejecting the shared key, not
your file. Do not retry in a loop. Ask the user for their own SiliconFlow key, or use
a local model such as faster-whisper instead.

## Picking a voice

Use a full Edge voice id: `zh-CN-XiaoxiaoNeural`, `zh-CN-YunxiNeural`,
`en-US-JennyNeural`, `ja-JP-NanamiNeural`, `ko-KR-SunHiNeural`,
`fr-FR-DeniseNeural`, `de-DE-KatjaNeural`, `es-ES-ElviraNeural`,
`ru-RU-SvetlanaNeural`.

The 21 Chinese voices and the 11 style values are listed in `references/voices.md`.
Read it before answering which voice to use.

## Gotchas

- A made-up voice id returns `500` with a message containing `Edge TTS API错误: 400`.
  It never silently falls back to a default voice.
- Style support depends on the voice. An unsupported style still returns 200 but
  sounds like `general`, so judge by the audio, not the status code.
- Output is always mp3. Any `format` other than `ssml` is ignored, so asking for
  `wav` still gives `audio/mpeg`.
- The service is free and shared. Bursts get `429`; pause and retry instead of
  looping. Add a short delay between clips when batching.
- CORS is open (`Access-Control-Allow-Origin: *`), so a browser page can call it
  directly with `fetch`.
- Plain `curl` from PowerShell often fails with `403` because the quotes are eaten
  before the request is sent. `403 Forbidden` with a 9 byte body is the shell, not the
  service; use the Python scripts.
- For production or offline use, install `edge-tts` (Python) to reach Microsoft
  directly, or self-host github.com/wangwangit/tts.
