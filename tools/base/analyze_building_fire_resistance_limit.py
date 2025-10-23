# 分析建筑耐火等级

from base.retriever import fire_resistance_limit_retriever
from schema.base import FireResistanceLimit
from utils.create_index import create_local_txt_index
from utils.rag_chain_builder import build_rag_chain

FOLDER_PATH = "faiss_db/fire_resistance_limit/"

INDEX_NAME = "fire_resistance_limit"

PROMPT_TEMPLATE = """
你是一个用于分析建筑耐火等级的机器人，请使用以下检索到的上下文来回答问题中的建筑的耐火等级，仅告诉我耐火等级即可，
使用json格式返回，json的键为fire_resistance_limit。
问题: {question}的耐火等级为几级
上下文: {context}
回答:
"""


def analyze_building_fire_resistance_limit(question: str) -> str:
    """该工具可以通过检索上下文，基于给定的建筑特征，给出对应建筑的耐火等级"""

    retriever = fire_resistance_limit_retriever

    rag_chain = build_rag_chain(
        prompt_template=PROMPT_TEMPLATE,
        retriever=retriever,
        parser_model=FireResistanceLimit
    )
    response = rag_chain.invoke(question)
    return response.fire_resistance_limit


if __name__ == '__main__':
    create_local_txt_index(
        file_path="../../data/耐火极限判断/content.txt",
        index_name=INDEX_NAME,
        folder_path=FOLDER_PATH
    )
