# 用于对民用建筑进行分类
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough

from base.llm import llm

prompt_template = """
你是一个用于对民用建筑进行分类的机器人，民用建筑可以分为高层民用建筑和单、多层民用建筑，其中高层民用建筑可以分为一类民用建筑和二类民用建筑
除此之外，民用建筑根据其用途可以分为住宅建筑和公共建筑。其中分类的原则如下。请你根据建筑的基本信息对其进行分类。仅告诉我它的类别即可。
注意：宿舍、公寓等非住宅类居住建筑属于公共建筑。

分类原则：
一类高层住宅建筑：建筑高度大于54m的住宅建筑（包括设置商业服务网点的住宅建筑）
二类高层住宅建筑：建筑高度大于27m，小于等于54m的住宅建筑（包括设置商业服务网点的住宅建筑）
单、多层住宅建筑：建筑高度小于等于27m的住宅建筑（包括设置商业服务网点的住宅建筑）
一类高层公共建筑(满足下列一项即可)：
    1. 建筑高度大于50m的公共建筑
    2. 建筑高度24m以上部分任一楼层建筑面积大于1000m2的商店、展览、电信、邮政、财贸金融建筑和其他多种功能组合的建筑
    3. 医疗建筑、重要公共建筑、独立建造的老年人照料设施
    4. 省级及以上的广播电视和防灾指挥调度建筑、网局级和省级电力调度建筑
    5. 藏书超过100万册的图书馆、书库
二类高层公共建筑：除一类高层公共建筑外的其他高层公共建筑
单、多层公共建筑(满足下列一项即可)：
    1. 建筑高度大于24m的单层公共建筑
    2. 建筑高度不大于24m的其他公共建筑

建筑基本信息: {building_info}
"""

prompt = PromptTemplate.from_template(prompt_template)

analyzer = {"building_info": RunnablePassthrough()} | prompt | llm


def analyze_civil_building_type(building_info: str) -> str:
    """通过给出的工厂生产的物质，给出该工厂对应的火灾危险性"""
    response = analyzer.invoke({"building_info": building_info})
    return response.content

