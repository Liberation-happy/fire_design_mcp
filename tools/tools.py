from tools.base.analyze_building_fire_resistance_limit import analyze_building_fire_resistance_limit
from tools.factory.analyze_factory_material_type import analyze_factory_material_type
from tools.warehouse.analyze_warehouse_evacuation_requirements import analyze_warehouse_evacuation_requirements
from tools.warehouse.analyze_warehouse_material_type import analyze_warehouse_material_type
from tools.base.get_designation_requirements import get_designation_requirements
from tools.factory.get_factory_evacuation_requirements import get_factory_evacuation_requirements
from tools.factory.get_factory_floors_area_layout import get_factory_floors_area_layout
from tools.warehouse.get_warehouse_floors_area_layout import get_warehouse_floors_area_layout

# 公共工具集
base_tools = [
    analyze_building_fire_resistance_limit,
    get_designation_requirements
]

# 工厂工具集
factory_tools = [
    get_factory_evacuation_requirements,
    get_factory_floors_area_layout,
    analyze_factory_material_type
]

# 仓库工具集
warehouse_tools = [
    analyze_warehouse_evacuation_requirements,
    analyze_warehouse_material_type,
    get_warehouse_floors_area_layout
]


