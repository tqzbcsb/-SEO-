import os
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv

# 加载本地 .env 文件中的环境变量
load_dotenv()

# ==========================================
# 1. 模型配置
# ==========================================
# 代码会自动从系统环境变量中读取 "OPENAI_API_KEY"
# 这样上传到 GitHub 时，你的 Key 不会泄露
api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")

if not api_key:
    print("❌ 错误: 未找到 API Key。请在本地创建 .env 文件并添加 OPENAI_API_KEY=你的Key")

# 初始化 LLM (推荐使用 gpt-4o 或 mini)
llm = ChatOpenAI(
    model_name="gpt-4o-mini", 
    temperature=0.7,
    openai_api_key=api_key,
    openai_api_base=base_url
)

# 初始化搜索工具
search_tool = DuckDuckGoSearchRun()

# ==========================================
# 2. 定义 Agents (多智能体角色)
# ==========================================

researcher = Agent(
    role='高级市场情报分析师',
    goal='发掘关于【{topic}】的最新行业趋势、长尾关键词和竞争对手策略。',
    backstory='你对数据极其敏感，擅长通过搜索引擎挖掘出别人忽略的商业线索。',
    verbose=True,
    allow_delegation=False,
    tools=[search_tool],
    llm=llm
)

writer = Agent(
    role='资深 SEO 内容专家',
    goal='基于分析师提供的情报，撰写一篇具有极强传播性且符合 SEO 规范的深度长文。',
    backstory='你深谙人性，知道如何用抓人眼球的标题和故事留住读者，同时自然植入关键词。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

editor = Agent(
    role='内容主编',
    goal='审核内容，确保无误并输出最终可发布的 Markdown 格式。',
    backstory='你对文字要求极高，确保内容逻辑严密、排版精美且符合品牌调性。',
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# ==========================================
# 3. 定义 Tasks (任务)
# ==========================================

research_task = Task(
    description='针对【{topic}】进行深度搜索，找出 3 个核心痛点和 5 个 SEO 长尾关键词。',
    expected_output='详细的市场洞察报告。',
    agent=researcher
)

write_task = Task(
    description='根据调研报告撰写 1500 字以上的深度文章，确保标题吸引人且自然植入关键词。',
    expected_output='SEO 文章草稿。',
    agent=writer
)

review_task = Task(
    description='对文章进行润色和 Markdown 排版，添加 H2/H3 标签，确保可以直接发布。',
    expected_output='完美的最终版 Markdown 文章。',
    agent=editor
)

# ==========================================
# 4. 组建团队并运行
# ==========================================

content_crew = Crew(
    agents=[researcher, writer, editor],
    tasks=[research_task, write_task, review_task],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    target_topic = "2024年独立开发者的 AI 产品变现策略"
    result = content_crew.kickoff(inputs={'topic': target_topic})
    
    print("\n\n" + "="*30)
    print("✅ 任务完成！成果已生成。")
    print("="*30 + "\n")
    print(result)

    # 自动保存结果
    with open("output_article.md", "w", encoding="utf-8") as f:
        f.write(str(result))