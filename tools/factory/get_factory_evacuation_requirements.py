# 获取工厂内任意一点到最近安全出口直线距离的最低要求
from langchain_core.runnables.utils import Output

from base.retriever import factory_evacuation_requirements_retriever
from schema.factory import FactoryEvacuationRequirementsInput, FactoryEvacuationRequirements
from utils.create_index import create_csv_index
from utils.rag_chain_builder import build_rag_chain

FOLDER_PATH = "../../faiss_db/factory/evacuation_requirements/"
INDEX_NAME = "evacuation_requirements"

PROMPT_TEMPLATE = """
你是一个用于分析工厂内任意一点到最近安全出口直线距离要求的机器人，请使用以下检索到的上下文来回答问题中的工厂内任意一点到最近安全出口直线距离的最低要求,
仅告诉我要求的距离即可，使用json格式返回，key为evacuation_distance_value
问题: {question}
上下文: {context}
回答:
"""


def get_factory_evacuation_requirements(question: FactoryEvacuationRequirementsInput) -> Output:
    """该工具可以通过检索上下文，基于给定工厂的火灾危险性和耐火等级，给出其空间内任意一点到最近安全出口直线距离的最低要求"""

    retriever = factory_evacuation_requirements_retriever

    rag_chain = build_rag_chain(
        prompt_template=PROMPT_TEMPLATE,
        retriever=retriever,
        parser_model=FactoryEvacuationRequirements
    )

    question = "请告诉我火灾危险性为{}类，耐火等级为{}的{}的任意一点至最近安全出口的直线距离要求".format(
        question.fire_hazard,
        question.fire_resistance_limit,
        question.factory_feature
    )

    response = rag_chain.invoke(question)
    return response


if __name__ == '__main__':
    create_csv_index(
        file_path="../../data/安全疏散/factory.csv",
        index_name=INDEX_NAME,
        folder_path=FOLDER_PATH,
    )
