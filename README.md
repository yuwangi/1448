# AI Chatbot - 智能问答系统

这是一个基于大语言模型（LLM）的现代化智能问答系统，支持多轮对话、上下文记忆和实时交互。

## 🛠 技术栈
- **Frontend**: HTML5 + WindiCSS + JavaScript (Markdown 渲染采用 Marked.js)
- **Backend**: Python 3.11 + Flask
- **LLM API**: OpenAI (由 ywzxkj.com 提供中转支持)
- **Deployment**: Docker & Docker Compose

## 🚀 启动指南 (How to Run)
1. 确保 Docker Desktop 已启动。
2. 在根目录执行：`docker compose up --build`
3. 等待容器启动完成。

## 🔗 服务地址 (Services)
- **Frontend**: [http://localhost:31448](http://localhost:31448) (主聊天页面)
- **Backend API**: [http://localhost:51448](http://localhost:51448) (由前端自动调用)

## 🧪 功能亮点
- **多轮对话**: 机器人能够理解上下文，完成复杂的问答流程。
- **极致 UI**: 采用 WindiCSS 打造，具备毛玻璃效果、渐变背景和精致动画。
- **自定义交互**: 删除对话时使用精美的 UI 弹窗，而非系统原生 Alert。
- **Markdown 支持**: AI 的回复支持复杂的格式化显示。

---

## 🐳 Docker 配置说明
本项目遵循完全容器化标准，前端容器 `ai_chatbot_frontend` 和后端容器 `ai_chatbot_backend` 通过 Docker 内部网络安全通信。
