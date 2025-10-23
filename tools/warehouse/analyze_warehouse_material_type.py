# 用于分析存储在仓库中的物质的火灾危险性
from base.llm import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough

PROMPT_TEMPLATE = """
你是一个用于对仓库火灾危险性进行分类的机器人，通过给出的物质，判断符合哪种火灾危险性，只返回种类即可，具体分类及特征如下，符合下列的一项即为对应种类：

甲类：
    1. 闪点小于28摄氏度的液体
    2. 爆炸下限小于10%的气体
    3. 常温下能自行分解或在空气中氧化能导致迅速自燃或爆炸的物质
    4. 常温下受到水或空气中水蒸气的作用，能产生可燃气体并引起燃烧或爆炸的物质
    5. 遇酸、受热、撞击、摩擦、催化以及遇有机物或硫磺等易燃的无机物，极易引起燃烧或爆炸的强氧化剂
    6. 受撞击、摩擦或与氧化剂、有机物接触时能引起燃烧或爆炸的物质
乙类：
    1. 闪点不小于28摄氏度但小于60摄氏度的液体
    2. 爆炸下限不小于10%的气体
    3. 不属于甲类的氧化剂
    4. 不属于甲类的易燃固体
    5. 助燃气体
    6. 常温下与空气接触能缓慢氧化，积热不散引起自燃的物品
丙类：
    1. 闪点不小于60摄氏度的液体
    2. 可燃固体
丁类：
    难燃物品
戊类：
    不燃烧物品

物质：{material}
"""


def analyze_warehouse_material_type(material_name: str) -> str:
    """通过给出的工厂生产的物质，给出该工厂对应的火灾危险性"""
    prompt = PromptTemplate.from_template(PROMPT_TEMPLATE)
    analyzer = {"material": RunnablePassthrough()} | prompt | llm
    response = analyzer.invoke({"material": material_name})
    return response.content
