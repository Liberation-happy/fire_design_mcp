# 获取厂房的层数、面积以及平面布置的要求
# 使用RAG技术对CSV格式的文件进行问答
from langchain_core.runnables.utils import Output

from base.retriever import factory_floors_area_layout_retriever
from schema.factory import FactoryFloorAreaLayoutInput, FactoryFloorsAreaLayout
from utils.create_index import create_csv_index
from utils.rag_chain_builder import build_rag_chain

FOLDER_PATH = "../../faiss_db/factory/floors_area_layout"

INDEX_NAME = "floors_area_layout"

PROMPT_TEMPLATE = """
你是一个可以基于建筑的火灾危险性和耐火等级，
并使用检索到的上下文来回到问题中建筑的最多允许层数和每个防火分区最大允许建筑面积的机器人。
仅告诉我最多允许层数和每个防火分区最大允许面积即可，要求使用json格式，
最多允许层数的key为max_floors，每个防火分区最大允许建筑面积的key为max_area。每个key的value值为int类型
问题: {question}
上下文: {context}
回答:
"""


def get_factory_floors_area_layout(question: FactoryFloorAreaLayoutInput) -> Output:
    """
    该工具可以通过检索上下文，
    基于工厂的火灾危险性、耐火等级得到改建筑最多允许的层数以及每个防火分区最大的允许建筑面积
    """

    retriever = factory_floors_area_layout_retriever

    rag_chain = build_rag_chain(
        prompt_template=PROMPT_TEMPLATE,
        retriever=retriever,
        parser_model=FactoryFloorsAreaLayout
    )

    question = "请告诉我火灾危险性为{}，耐火等级为{}的{}的最多允许层数和每个防火分区的最大允许建筑面积".format(
        question.fire_hazard,
        question.fire_resistance_limit,
        question.factory_feature
    )

    response = rag_chain.invoke(question)
    return response


if __name__ == '__main__':
    create_csv_index(
        file_path="../../data/厂房和仓库的层数、面积和平面布置/info.csv",
        index_name=INDEX_NAME,
        folder_path=FOLDER_PATH
    )
