from openai import OpenAI
import os
import sys

# ========== 强制UTF-8编码，解决Windows下ASCII报错 ==========
sys.stdout.reconfigure(encoding='utf-8')
sys.stdin.reconfigure(encoding='utf-8')
os.environ["PYTHONUTF8"] = "1"

# ========== 通义千问免费配置 ==========
API_KEY = "sk-ee2ce119060f48dd8f2abdbab35148b6"  # 替换为你复制的sk-xxx密钥
BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
MODEL_NAME = "qwen-turbo"  # 免费可用的对话模型，足够翻译课程文本
INPUT_TXT = r"C:\Users\Administrator\Desktop\xiangmu\课程文稿\斯坦福LLM01_原始英文.txt"
OUTPUT_FOLDER = "课程文稿"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# 加载原始英文文本
with open(INPUT_TXT, "r", encoding="utf-8") as f:
    en_text = f.read()

# 初始化客户端
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

# 翻译+优化prompt（适配课程配音场景）
prompt = f"""
你是专业的课程翻译优化师，请完成以下任务：
1. 将下面的斯坦福LLM课程英文文本，翻译成准确、流畅的中文
2. 专业术语保留通用译法（如LLM=大语言模型、Transformer=Transformer模型、token=词元）
3. 修正口语化表达，按课程逻辑分段，添加合适标点，让文本适合配音朗读
4. 保持原意不变，语气保持专业、易懂

以下是原文：
{en_text}
"""

print("正在调用通义千问进行翻译与优化...")
response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[{"role": "user", "content": prompt}],
    temperature=0.3,
    stream=False
)

cn_text = response.choices[0].message.content

# 保存优化后的中文文本
cn_text_path = os.path.join(OUTPUT_FOLDER, "斯坦福LLM01_优化中文.txt")
with open(cn_text_path, "w", encoding="utf-8") as f:
    f.write(cn_text)
print(f"✅ 优化中文文本已保存: {cn_text_path}")

# 生成中文配音专用MD脚本
md_cn_path = os.path.join(OUTPUT_FOLDER, "斯坦福LLM01_中文配音脚本.md")
with open(md_cn_path, "w", encoding="utf-8") as f:
    f.write("# 斯坦福LLM课程 中文配音脚本\n\n")
    f.write("## 配音说明\n")
    f.write("- 语速：适中，重点内容放缓\n")
    f.write("- 语调：专业、清晰，讲解语气\n")
    f.write("- 停顿：句间停顿0.3s，段落停顿1s\n\n")
    f.write("---\n\n")
    f.write(cn_text)
    f.write("\n\n---\n\n配音结束")

print(f"✅ 中文配音MD已生成: {md_cn_path}")
print("所有任务完成！")