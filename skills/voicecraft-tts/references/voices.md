# Voice and style reference

Voice ids follow Edge TTS naming: `<lang>-<region>-<Name>Neural`.
Pass the exact id as `voice`; a wrong id returns 500 with `Edge TTS API错误: 400`.

## Chinese (zh-CN)

| id | voice |
| --- | --- |
| zh-CN-XiaoxiaoNeural | 晓晓，女声，温柔 |
| zh-CN-YunxiNeural | 云希，男声，清朗 |
| zh-CN-YunyangNeural | 云扬，男声，阳光 |
| zh-CN-XiaoyiNeural | 晓伊，女声，甜美 |
| zh-CN-YunjianNeural | 云健，男声，稳重 |
| zh-CN-XiaochenNeural | 晓辰，女声，知性 |
| zh-CN-XiaohanNeural | 晓涵，女声，优雅 |
| zh-CN-XiaomengNeural | 晓梦，女声，梦幻 |
| zh-CN-XiaomoNeural | 晓墨，女声，文艺 |
| zh-CN-XiaoqiuNeural | 晓秋，女声，成熟 |
| zh-CN-XiaoruiNeural | 晓睿，女声，智慧 |
| zh-CN-XiaoshuangNeural | 晓双，女声，活泼 |
| zh-CN-XiaoxuanNeural | 晓萱，女声，清新 |
| zh-CN-XiaoyanNeural | 晓颜，女声，柔美 |
| zh-CN-XiaoyouNeural | 晓悠，女声，悠扬 |
| zh-CN-XiaozhenNeural | 晓甄，女声，端庄 |
| zh-CN-YunfengNeural | 云枫，男声，磁性 |
| zh-CN-YunhaoNeural | 云皓，男声，豪迈 |
| zh-CN-YunxiaNeural | 云夏，男声，热情 |
| zh-CN-YunyeNeural | 云野，男声，野性 |
| zh-CN-YunzeNeural | 云泽，男声，深沉 |

## Other languages

| language | ids |
| --- | --- |
| English (US) | en-US-JennyNeural, en-US-GuyNeural, en-US-AriaNeural, en-US-DavisNeural, en-US-AmberNeural, en-US-AnaNeural (child), en-US-AndrewNeural, en-US-AshleyNeural, en-US-BrandonNeural, en-US-ChristopherNeural, en-US-CoraNeural, en-US-ElizabethNeural, en-US-EricNeural, en-US-JacobNeural, en-US-JaneNeural, en-US-JasonNeural, en-US-MichelleNeural, en-US-MonicaNeural, en-US-NancyNeural, en-US-RogerNeural, en-US-SaraNeural, en-US-SteffanNeural, en-US-TonyNeural |
| English (UK) | en-GB-SoniaNeural, en-GB-RyanNeural, en-GB-LibbyNeural, en-GB-MaisieNeural (child) |
| English (AU) | en-AU-NatashaNeural, en-AU-WilliamNeural |
| 日语 | ja-JP-NanamiNeural, ja-JP-KeitaNeural, ja-JP-AoiNeural, ja-JP-DaichiNeural, ja-JP-MayuNeural, ja-JP-NaokiNeural, ja-JP-ShioriNeural |
| 韩语 | ko-KR-SunHiNeural, ko-KR-InJoonNeural, ko-KR-BongJinNeural, ko-KR-GookMinNeural, ko-KR-JiMinNeural, ko-KR-SeoHyeonNeural, ko-KR-SoonBokNeural, ko-KR-YuJinNeural |
| 法语 | fr-FR-DeniseNeural, fr-FR-HenriNeural, fr-FR-EloiseNeural, fr-FR-AlainNeural, fr-FR-BrigitteNeural, fr-FR-CelesteNeural, fr-FR-ClaudeNeural, fr-FR-CoraliNeural, fr-FR-JacquelineNeural, fr-FR-JeromeNeural, fr-FR-JosephineNeural, fr-FR-MauriceNeural, fr-FR-YvesNeural, fr-FR-YvetteNeural |
| 德语 | de-DE-KatjaNeural, de-DE-ConradNeural, de-DE-AmalaNeural, de-DE-BerndNeural, de-DE-ChristophNeural, de-DE-ElkeNeural, de-DE-GiselaNeural, de-DE-KasperNeural, de-DE-KillianNeural, de-DE-KlarissaNeural, de-DE-KlausNeural, de-DE-LouisaNeural, de-DE-MajaNeural, de-DE-RalfNeural, de-DE-TanjaNeural |
| 西班牙语 | es-ES-ElviraNeural, es-ES-AlvaroNeural, es-ES-AbrilNeural, es-ES-ArnauNeural, es-ES-DarioNeural, es-ES-EliasNeural, es-ES-EstrellaNeural, es-ES-IreneNeural, es-ES-LaiaNeural, es-ES-LiaNeural, es-ES-NilNeural, es-ES-SaulNeural, es-ES-TeoNeural, es-ES-TrianaNeural, es-ES-VeraNeural, es-MX-DaliaNeural, es-MX-JorgeNeural |
| 俄语 | ru-RU-SvetlanaNeural, ru-RU-DmitryNeural, ru-RU-DariyaNeural |

## Styles

| style | meaning |
| --- | --- |
| general | 通用，默认 |
| assistant | 智能助手 |
| chat | 聊天对话 |
| customerservice | 客服专业 |
| newscast | 新闻播报 |
| affectionate | 亲切温暖 |
| calm | 平静舒缓 |
| cheerful | 愉快欢乐 |
| gentle | 温和柔美 |
| lyrical | 抒情诗意 |
| serious | 严肃正式 |

Style support is per voice. Xiaoxiao and Yunxi handle most of them; other voices may
ignore the value and read in `general`.

## SSML template

```xml
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis"
       xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="zh-CN">
  <voice name="zh-CN-XiaoxiaoNeural">
    <mstts:express-as style="cheerful" styledegree="2">
      大家好！<break time="500ms"/>这是一段 <emphasis level="strong">SSML 示例</emphasis>。
    </mstts:express-as>
    <break time="300ms"/>
    <prosody rate="slow" pitch="+10%">现在我用慢速、稍高的音调说话。</prosody>
    电话号码：<say-as interpret-as="telephone">13800138000</say-as>。
  </voice>
</speak>
```

Send it as `{"format":"ssml","ssml":"..."}`. Breaks inside SSML are respected, which is
the reason to prefer SSML over the plain `input` field when you need real pauses.
