# 获取对应火灾危险性建筑的构建要求
import ast

from langchain.chains.sql_database.query import create_sql_query_chain

from base.db import db
from base.llm import llm
from schema.base import DesignationRequirementsList, DesignationRequirements

chain = create_sql_query_chain(llm, db)


def get_designation_requirements(fire_resistance_limit: str) -> list[dict[str, str]]:
    """在得到建筑的耐火等级的基础上，获取对应耐火等级下所有构建的名称及其对应的燃烧性能和耐火极限"""
    response = chain.invoke({
        "question": "给出在耐火等级为{}时所有构建的名称及其对应的燃烧性能和耐火极限。只给出sql语句即可,无需markdown格式".format(
            fire_resistance_limit)})
    retrieve_response = ast.literal_eval(db.run(response))
    designation_requirements_list = []
    for res in retrieve_response:
        designation_requirements = DesignationRequirements(
            designation_name=res[0],
            burning_performance=res[1],
            fire_resistance_rating=res[2]
        )
        designation_requirements_list.append(designation_requirements)
    designation_requirements_list = DesignationRequirementsList(
        designation_requirements_list=designation_requirements_list
    )
    res = []
    for i in designation_requirements_list.designation_requirements_list:
        res.append({
            "designation_name": i.designation_name,
            "burning_performance": i.burning_performance,
            "fire_resistance_rating": i.fire_resistance_rating
        })
    return res

if __name__ == '__main__':
    fire_resistance_limit = "二级"
    response = get_designation_requirements(fire_resistance_limit=fire_resistance_limit)
    print(response)


