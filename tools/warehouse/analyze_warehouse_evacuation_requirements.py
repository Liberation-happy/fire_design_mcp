# 用于分析仓库的安全疏散需要满足的要求
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough

from base.llm import llm

PROMPT_TEMPLATE = """
你是一个用于分析仓库的安全疏散需要满足什么要求的机器人。
你需要根据仓库的特征，以及下述的仓库安全疏散的相关要求，解析出对应仓库需要满足的要求，并对要求进行整理。形成一段文字。
仓库的安全疏散要求：
3.8.1 仓库的安全出口应分散布置。每个防火分区或一个防火分区的每个楼层，其相邻2个安全出口最近边缘之间的水平距离不应小于5m。
3.8.2 每座仓库的安全出口不应少于2个，当一座仓库的占地面积不大于300m²时，可设置1个安全出口。仓库内每个防火分区通向疏散走道、楼梯或室外的出口不宜少于2个，当防火分区的建筑面积不大于100m²时，可设置1个出口。通向疏散走道或楼梯的门应为乙级防火门。
3.8.3 地下或半地下仓库（包括地下或半地下室）的安全出口不应少于2个；当建筑面积不大于100m²时，可设置1个安全出口。
    地下或半地下仓库（包括地下或半地下室），当有多个防火分区相邻布置并采用防火墙分隔时，每个防火分区可利用防火墙上通向相邻防火分区的甲级防火门作为第二安全出口，但每个防火分区必须至少有1个直通室外的安全出口。
3.8.4 冷库、粮食筒仓、金库的安全疏散设计应分别符合现行国家标准《冷库设计规范》GB 50072和《粮食钢板筒仓设计规范》GB 50322等标准的规定。
3.8.5 粮食筒仓上层面积小于1000m²，且作业人数不超过2人时，可设置1个安全出口。
3.8.6 仓库、筒仓中符合本规范第6.4.5条规定的室外金属梯，可作为疏散楼梯，但筒仓室外楼梯平台的耐火极限不应低于0.25h。
3.8.7 高层仓库的疏散楼梯应采用封闭楼梯间。
3.8.8 除一、二级耐火等级的多层戊类仓库外，其他仓库内供垂直运输物品的提升设施宜设置在仓库外，确需设置在仓库内时，应设置在井壁的耐火极限不低于2.00h的井筒内。室内外提升设施通向仓库的入口应设置乙级防火门或符合本规范第6.5.3条规定的防火卷帘。

仓库的特征: {warehouse_feature}

"""


prompt = PromptTemplate.from_template(PROMPT_TEMPLATE)

analyzer = {"warehouse_feature": RunnablePassthrough()} | prompt | llm


def analyze_warehouse_evacuation_requirements(warehouse_feature: str) -> str:
    """该工具可以通过给定的仓库特征（火灾危险性、建筑面积、建筑高度，存储物质）等分析仓库的安全疏散需要满足的要求"""
    response = analyzer.invoke({"warehouse_feature": warehouse_feature})
    return response.content


if __name__ == '__main__':
    res = analyze_warehouse_evacuation_requirements("占地面积为250m²的高层仓库，储存的物质为钢铁")
    print(res)



