# LLM课程音频语音克隆配音项目
## 项目概述
本项目针对斯坦福大学LLM课程第一讲音频，搭建完整链路：Whisper语音转写提取英文文稿、通义千问API翻译优化中文文本、F5-TTS实现个人音色克隆配音，输出定制人声wav配音文件。

## 目录结构
xiangmu/
├── .idea/ # PyCharm 工程配置
├── 课程文稿 / # 转写、翻译生成的 txt 与 md 配音脚本
├── 1Whisper.py # Whisper 音频转写模块
├── 2API.py # LLM 翻译文本优化模块
├── 3.py # F5-TTS 声音克隆配音模块
├── voice_ref 音频文件 # 个人录制音色参考音频
├── 斯坦福 llm01.m4a # 原始课程音频
└── 克隆配音成品.wav # 最终合成配音音频
## 环境依赖安装
```bash
# 语音识别
pip install openai-whisper torch
# LLM翻译接口
pip install openai
# F5-TTS语音克隆
pip install f5-tts numpy wave
