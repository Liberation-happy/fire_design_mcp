from typing import List

from pydantic import BaseModel, Field


# 耐火等级
class FireResistanceLimit(BaseModel):
    fire_resistance_limit: str = Field(description="建筑耐火等级")


class DesignationRequirements(BaseModel):
    designation_name: str = Field(description="构建名称")
    burning_performance: str = Field(description="燃烧性能")
    fire_resistance_rating: str = Field(description="构建耐火极限")


class DesignationRequirementsList(BaseModel):
    designation_requirements_list: List[DesignationRequirements] = Field(description="构建")
