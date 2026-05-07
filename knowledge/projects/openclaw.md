# OpenClaw 项目

## 项目定位

运行在私有服务器上的 AI 助理，通过飞书对话，具备个人知识库（RAG）、对话记忆和目标规划能力。

---

## 技术亮点

- 手写 RAG 管线：Chroma + BGE Embedding，不依赖现成框架
- LangGraph 多智能体：Planner + Executor + Reviewer 三角协作
- SSE 流式输出：实时展示 Agent 思考过程
- 完全私有部署：腾讯云 Docker Compose，数据不出境

---

## 开发进度

- Phase 0：✅ 飞书定时推送、表格记录任务
- Phase 1：🔧 RAG 个人知识库（进行中）
- Phase 2：⏳ LangGraph 规划 Agent
- Phase 3：⏳ 多智能体 + Web UI

---

## 核心设计决策

- 使用 BGE 而非 OpenAI Embedding：免费且中文效果好
- 选择 LangGraph 而非 LangChain：更清晰的状态管理，便于面试时解释
- SQLite 而非 PostgreSQL：轻量，腾讯云轻量服务器资源有限

---
