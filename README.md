# voicecraft-tts

An agent skill for the free [VoiceCraft](https://tts.wangwangit.com/) TTS service:
text to mp3 and audio to text, no API key needed.

[![skills.sh](https://skills.sh/b/imohuan/voicecraft-tts)](https://skills.sh/imohuan/voicecraft-tts)

```bash
npx skills add imohuan/voicecraft-tts -a codex -y
```

Then ask your agent things like "把这段文字读成 mp3，用云希的声音" or
"把这个录音转成文字".

TTS works out of the box. Transcription needs your own SiliconFlow key: the shared
default key in the upstream worker is currently dead, so a request without `token`
returns `500 transcription_processing_error`.

## What is inside

- `skills/voicecraft-tts/SKILL.md` - endpoints, fields, and the traps
- `scripts/tts.py` - text or SSML to mp3
- `scripts/transcribe.py` - audio to text through SiliconFlow
- `references/voices.md` - the full voice and style list

## Direct use without the skill

```bash
curl -X POST https://tts.wangwangit.com/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"input":"你好","voice":"zh-CN-XiaoxiaoNeural"}' \
  --output out.mp3
```

The service is built on Microsoft Edge TTS and hosted on Cloudflare Workers.
It is meant for personal experiments; for production use `edge-tts` or self-host
[wangwangit/tts](https://github.com/wangwangit/tts).

## License

MIT
