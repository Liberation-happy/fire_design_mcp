# 获取仓库的层数、面积以及平面布置的要求
# 使用RAG技术对CSV格式的文件进行回答
from langchain_core.runnables.utils import Output
from pydantic import BaseModel, Field

from base.retriever import warehouse_floors_area_layout_vector_store_retriever
from utils.create_index import create_csv_index
from utils.rag_chain_builder import build_rag_chain

FOLDER_PATH = "../../faiss_db/warehouse/floors_area_layout"

INDEX_NAME = "floors_area_layout"

PROMPT_TEMPLATE = """
你是一个可以基于仓库的火灾危险性和耐火等级，
并使用检索到的上下问来回答问题中仓库的最多允许层数、每座仓库最大允许占地面积、每个防火分区的最大允许建筑面积的机器人。
仅告诉我最多允许层数，每座仓库的最大允许占地面积以及每个防火分区的最大允许建筑面积。
并以json格式输出，分别对应的key值为max_floors、max_covered_area以及max_building_area。每个key的value值使用int类型
问题: {question}
上下文: {context}
回答: 
"""


class WarehouseFloorsAreaLayout(BaseModel):
    max_floors: int = Field(description="仓库的最多允许层数")
    max_covered_area: int = Field(description="每座仓库最大允许占地面积")
    max_building_area: int = Field(description="每个防火分区的最大允许建筑面积")


def get_warehouse_floors_area_layout(question: str) -> Output:
    """
    该工具可以通过检索上下文，
    基于仓库的火灾危险性、耐火等级得到该仓库最多允许层数、每座仓库最大允许占地面积、每个防火分区的最大允许建筑面积
    """

    retriever = warehouse_floors_area_layout_vector_store_retriever

    rag_chain = build_rag_chain(
        prompt_template=PROMPT_TEMPLATE,
        retriever=retriever,
        parser_model=WarehouseFloorsAreaLayout
    )
    response = rag_chain.invoke(question)
    return response


if __name__ == '__main__':
    create_csv_index(
        file_path="../../data/厂房和仓库的层数、面积和平面布置/warehouse.csv",
        index_name=INDEX_NAME,
        folder_path=FOLDER_PATH
    )
