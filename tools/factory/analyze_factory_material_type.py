# 用以分析工厂生产物质属于的火灾危险性

from base.llm import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough

prompt_template = """
你是一个用于对仓库火灾危险性进行分类的机器人，通过给出的物质，判断符合哪种火灾危险性，只返回种类即可，具体分类及特征如下，符合下列的一项即为对应种类：

甲类：
    1. 闪点小于28摄氏度的液体
    2. 爆炸下限小于10%的气体
    3. 常温下能自行分解或在空气中氧化能导致迅速自燃或爆炸的物质
    4. 常温下受到水或空气中水蒸气的作用，能产生可燃气体并引起燃烧或爆炸的物质
    5. 遇酸、受热、撞击、摩擦、催化以及遇有机物或硫磺等易燃的无机物，极易引起燃烧或爆炸的强氧化剂
    6. 受撞击、摩擦或与氧化剂、有机物接触时能引起燃烧或爆炸的物质
    7. 在密闭设备内操作温度不小于物质本身自燃点的生产
乙类：
    1. 闪点不小于28摄氏度但小于60摄氏度的液体
    2. 爆炸下限不小于10%的气体
    3. 不属于甲类的氧化剂
    4. 不属于甲类的易燃固体
    5. 助燃气体
    6. 能与空气形成爆炸性混合物的浮游状态的粉尘、纤维、闪点不小于60摄氏度的液体雾滴
丙类：
    1. 闪点不小于60摄氏度的液体
    2. 可燃固体
丁类：
    1. 对不燃烧物质进行加工，并在高温或熔化状态下经常产生强辐射热、火花或火焰的生产
    2. 利用气体、液体、固体作为燃料或将气体、液体进行燃烧作其他用的各种生产
    3. 常温下使用或加工难燃烧物质的生产
戊类：
    常温下使用或加工不燃烧物质的生产

物质：{material}
"""

prompt = PromptTemplate.from_template(prompt_template)

analyzer = {"material": RunnablePassthrough()} | prompt | llm


def analyze_factory_material_type(material_name: str) -> str:
    """通过给出的工厂生产的物质，给出该工厂对应的火灾危险性"""
    response = analyzer.invoke({"material": material_name})
    return response.content
