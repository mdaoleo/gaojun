import os
# 全局强制镜像
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
import wave
import numpy as np
from f5_tts.api import F5TTS

# ============ 你的文件路径，无需修改 ============
REF_AUDIO = r"C:\Users\Administrator\Desktop\xiangmu\voice_ref3.mp3"
TEXT_FILE = r"C:\Users\Administrator\Desktop\xiangmu\课程文稿\斯坦福LLM01_优化中文.txt"
OUTPUT_WAV = r"C:\Users\Administrator\Desktop\xiangmu\克隆配音成品.wav"
WORD_COUNT = 1000
# ==============================================

if __name__ == "__main__":
    # 加载F5模型，自动识别cuda显卡
    tts_engine = F5TTS(model_type="F5-TTS", device="cuda")
    print("✅ F5-TTS模型加载完成")

    # 读取1000字中文配音文本
    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        full_content = f.read().strip()
    target_text = full_content[:WORD_COUNT]
    print(f"待配音文本字数：{len(target_text)}")

    # 声音克隆推理生成音频
    print("开始克隆你的人声音色...")
    audio_np, sample_rate, _ = tts_engine.infer(
        ref_file=REF_AUDIO,
        gen_text=target_text,
        speed=1.0
    )

    # 用原生wave安全保存wav音频，无第三方库报错
    audio_int16 = (audio_np * 32767).astype(np.int16)
    with wave.open(OUTPUT_WAV, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(audio_int16.tobytes())

    print(f"🎉 配音结束！克隆音频已输出：{OUTPUT_WAV}")