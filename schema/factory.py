from pydantic import BaseModel, Field


class FactoryFloorsAreaLayout(BaseModel):
    max_floors: int = Field(description="建筑最多允许层数")
    max_area: int = Field(description="每个防火分区最大允许建筑面积")


class FactoryFloorAreaLayoutInput(BaseModel):
    fire_hazard: str = Field(description="建筑的火灾危险性")
    fire_resistance_limit: str = Field(description="建筑的耐火等级")
    factory_feature: str = Field(description="建筑的特征")


class FactoryEvacuationRequirements(BaseModel):
    evacuation_distance_value: int = Field(description="工厂内任意一点到最近安全出口直线距离的最低要求")


class FactoryEvacuationRequirementsInput(BaseModel):
    fire_hazard: str = Field(description="建筑的火灾危险性")
    fire_resistance_limit: str = Field(description="建筑的耐火等级")
    factory_feature: str = Field(description="建筑的特征")

