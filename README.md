# OpenClaw 龙虾 🦞

> 你的私有版 Jarvis — 会记忆、会规划、完全私有

运行在腾讯云服务器上的私有 AI 助理，通过飞书对话，具备个人知识库（手写 RAG）、对话记忆和目标规划（LangGraph）能力。

## 快速启动

```bash
cp .env.example .env   # 填写 DeepSeek & 飞书密钥
docker compose up -d
```

## 开发文档

- [计划文档](docs/计划.md)
- [开发文档](docs/开发文档.md)

## 技术栈

FastAPI · DeepSeek · ChromaDB · BGE Embedding · LangGraph · SQLite · React · Docker
tongai-jarvis-claw
