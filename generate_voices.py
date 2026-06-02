#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
十六观息 · 语音包一次性生成脚本
================================
用免费的 edge-tts（微软 Edge 神经语音，无需 API 密钥）把十六口气息的
引导词生成自然温柔的中文语音，存成 voices/ 文件夹里的 mp3。

生成完成后，把 voices/ 文件夹放在「十六观息.html」同一目录下，
在应用「设置」里打开「本地语音包」开关即可。全程离线播放。

【使用方法】
  1. 安装 Python 3.8+
  2. 终端执行：  pip install edge-tts
  3. 把本脚本和 html 放同一目录，执行：  python generate_voices.py
  4. 等它跑完（约十几秒，需要联网这一次），会生成 voices/ 文件夹

【换音色】把下面 VOICE 改成任意一个即可（都是中文神经音）：
  zh-CN-XiaoxiaoNeural   晓晓 · 温柔女声（默认，最适合冥想）
  zh-CN-XiaoyiNeural     晓伊 · 轻柔女声
  zh-CN-YunxiNeural      云希 · 平和男声
  zh-CN-YunjianNeural    云健 · 沉稳男声
  zh-CN-liaoning-XiaobeiNeural  晓北 · 亲切女声
【调慢/调柔】改 RATE（负数更慢）、PITCH（负数更低沉）。
"""

import asyncio, os, sys

VOICE = "zh-CN-XiaoxiaoNeural"   # 温柔女声
RATE  = "-18%"                   # 语速：负数更慢更舒缓
PITCH = "-2Hz"                   # 音调：负数更低沉柔和
OUTDIR = "voices"

# —— 与应用完全对应的固定脚本 ——
GUIDES = [
    "第一口气息。吸入长的气息时，知道自己在吸入长的气息；呼出长的气息时，知道自己在呼出长的气息。",
    "第二口气息。吸入短的气息时，知道自己在吸入短的气息；呼出短的气息时，知道自己在呼出短的气息。",
    "第三口气息。吸气时觉观全身，呼气时也觉观全身。",
    "第四口气息。吸气时令身体安静平和，呼气时也令身体安静平和。",
    "第五口气息。吸气时感到喜悦，呼气时也感到喜悦。",
    "第六口气息。吸气时感到快乐，呼气时也感到快乐。",
    "第七口气息。吸气时觉观心内的活动，呼气时也觉观心内的活动。",
    "第八口气息。吸气时把心内的活动平静下来，呼气时也把它平静下来。",
    "第九口气息。吸气时觉观自己的心念，呼气时也觉观自己的心念。",
    "第十口气息。吸气时令心念轻快平和，呼气时也令心念轻快平和。",
    "第十一口气息。吸气时集中自己的心念，呼气时也集中自己的心念。",
    "第十二口气息。吸气时释放自己的心念，呼气时也释放自己的心念。",
    "第十三口气息。吸气时观照万法的无常，呼气时也观照万法的无常。",
    "第十四口气息。吸气时观照万法的坏灭，呼气时也观照万法的坏灭。",
    "第十五口气息。吸气时观想解脱，呼气时也观想解脱。",
    "第十六口气息。吸气时观想舍离放下，呼气时也观想舍离放下。",
]

EXTRA = {
    "in.mp3":   "吸气",
    "out.mp3":  "呼气",
    "done.mp3": "十六观息已圆满。愿你安住于此刻的平和。",
}

async def synth(text, path):
    import edge_tts
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
    await communicate.save(path)
    print("  ✓", os.path.basename(path))

async def main():
    try:
        import edge_tts  # noqa
    except ImportError:
        print("缺少 edge-tts，请先执行：  pip install edge-tts")
        sys.exit(1)

    os.makedirs(OUTDIR, exist_ok=True)
    print(f"音色：{VOICE}  语速：{RATE}  音调：{PITCH}")
    print("开始生成（这一次需要联网）……")

    for i, text in enumerate(GUIDES, start=1):
        await synth(text, os.path.join(OUTDIR, f"breath{i}.mp3"))
    for fname, text in EXTRA.items():
        await synth(text, os.path.join(OUTDIR, fname))

    print(f"\n完成！共 {len(GUIDES)+len(EXTRA)} 个文件，已存入 {OUTDIR}/")
    print("把 voices 文件夹放到 html 旁边，应用设置里打开「本地语音包」即可离线播放。")

if __name__ == "__main__":
    asyncio.run(main())
