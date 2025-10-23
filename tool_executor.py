from tools.base.analyze_building_fire_resistance_limit import analyze_building_fire_resistance_limit
from tools.civil_building.analyze_civil_building_type import analyze_civil_building_type
from tools.factory.get_factory_floors_area_layout import get_factory_floors_area_layout, FactoryFloorAreaLayoutInput

# 尝试调用get_factory_floors_area_layout
# response = get_factory_floors_area_layout(
#     FactoryFloorAreaLayoutInput(
#         fire_hazard="乙类",
#         fire_resistance_limit="二级",
#         factory_feature="多层厂房"
#     )
# )

# print(response)

# 尝试调用get_warehouse_floors_area_layout
# response = get_warehouse_floors_area_layout(
#     "我有一个仓库，它的火灾危险性为甲类，属于3、4项，耐火等级为一级。请告诉我该仓库的最多允许层数，单层仓库每座仓库的最大允许占地面积以及单层仓库每个防火分区的最大允许建筑面积"
# )
#
# print(response)

# 尝试调用analyze_building_fire_resistance_limit
# response = analyze_building_fire_resistance_limit("高层厂房的耐火等级为几级")
# print(response)

# 尝试调用get_factory_evacuation_requirements
# response = get_factory_evacuation_requirements(
#     "请告诉我火灾危险性为乙类，耐火等级为二级的多层工厂的任意一点至最近安全出口的直线距离要求"
# )
# print(response)

# 尝试调用get_designation_requirements
# response = get_designation_requirements(
#     "不低于二级"
# )
# print(response)


# 尝试调用analyze_civil_building_type
# response = analyze_civil_building_type(
#     "建筑高度为30m的住宅建筑"
# )
# print(response)


