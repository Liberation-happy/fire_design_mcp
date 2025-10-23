from langchain_community.chat_models import ChatZhipuAI

# 通用大语言模型，使用的是ChatGLM4
llm = ChatZhipuAI(
    api_key="9a43d02617d1675618dacfcd0e79d90d.HBo6CzgYCPT9w6Mg",
    model="glm-4",
    temperature=0
)
