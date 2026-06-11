import whisper
import os
os.environ["PATH"] += os.pathsep + r"C:\Users\Administrator\Downloads\ffmpeg-8.1.1-essentials_build\bin"
# ========== 配置部分 ==========
AUDIO_PATH = r"C:\Users\Administrator\Desktop\xiangmu\斯坦福llm01.m4a"
MODEL_SIZE = "small"  # 英文讲座推荐small/medium
LANGUAGE = "en"
OUTPUT_FOLDER = "课程文稿"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ========== 1. Whisper转写 ==========
print(f"正在加载Whisper模型: {MODEL_SIZE}...")
model = whisper.load_model(MODEL_SIZE)

print("正在转写音频...")
result = model.transcribe(
    AUDIO_PATH,
    language=LANGUAGE,
    verbose=False,
    word_timestamps=True
)

# 保存原始英文文本
raw_text_path = os.path.join(OUTPUT_FOLDER, "斯坦福LLM01_原始英文.txt")
with open(raw_text_path, "w", encoding="utf-8") as f:
    f.write(result["text"])
print(f"原始英文文本已保存: {raw_text_path}")

# 保存带时间轴的分段文本
segments_path = os.path.join(OUTPUT_FOLDER, "斯坦福LLM01_时间轴分段.txt")
with open(segments_path, "w", encoding="utf-8") as f:
    for seg in result["segments"]:
        start = round(seg["start"], 2)
        end = round(seg["end"], 2)
        f.write(f"[{start}s-{end}s] {seg['text']}\n")
print(f"时间轴分段文本已保存: {segments_path}")

# ========== 2. 生成基础英文配音MD ==========
md_en_path = os.path.join(OUTPUT_FOLDER, "斯坦福LLM01_英文配音脚本.md")
with open(md_en_path, "w", encoding="utf-8") as f:
    f.write("# 斯坦福LLM课程 英文配音脚本\n\n")
    f.write("## 配音说明\n")
    f.write("- 语速：学术适中，偏沉稳\n")
    f.write("- 语调：专业严谨，授课语气\n")
    f.write("- 停顿：句间停顿0.3s，段落停顿0.8s\n\n")
    f.write("---\n\n")

    for seg in result["segments"]:
        start = round(seg["start"], 2)
        end = round(seg["end"], 2)
        text = seg["text"].strip()
        f.write(f"### [{start}s-{end}s]\n")
        f.write(f"> {text}\n\n")
        f.write("配音提示：按授课节奏朗读，重点内容可适当放缓\n\n")

print(f"英文配音MD已生成: {md_en_path}")
print("=" * 50)