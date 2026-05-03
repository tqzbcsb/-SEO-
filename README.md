# AI-Agent 多智能体协同运营自动化系统

这是一个基于 **CrewAI** 框架构建的自动化内容运营系统。

##  项目核心价值
本项目通过三个专业 Agent 的协同工作，解决了内容运营中市场调研慢、SEO优化难、文案产出效率低的痛点。
- **效率提升**：将原本 2 天的人工调研撰写流程缩短至 5 分钟。
- **深度推理**：Agent 能够自主搜索实时热点并进行逻辑拆解。

##  技术实现
- **多智能体框架**: CrewAI
- **推理引擎**: GPT-4o / GPT-4o-mini
- **搜索增强**: DuckDuckGo Search API
- **逻辑流**: 调研 Agent -> 撰写 Agent -> 审核 Agent (顺序执行链)

##  快速开始
1. `pip install -r requirements.txt`
2. 在 `.env` 中配置你的 `OPENAI_API_KEY`
3. 运行 `python main.py`