from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("factory_agent", log_level="ERROR")

@mcp.tool()
def get_factory_floors_area_layout_mcp(
    fire_hazard: str,
    fire_resistance_limit: str,
    factory_feature: str
) -> str:
    """
    该工具可以通过检索上下文，基于工厂的火灾危险性、耐火等级得到改建筑最多允许的层数以及每个防火分区最大的允许建筑面积
    
    Args:
        fire_hazard (str): 工厂的火灾危险性
        fire_resistance_limit (str): 工厂的耐火等级
        factory_feature (str): 工厂的特征（如多层厂房等）
    """
    
    from tools.factory.get_factory_floors_area_layout import get_factory_floors_area_layout, FactoryFloorAreaLayoutInput

    response = get_factory_floors_area_layout(
        FactoryFloorAreaLayoutInput(
            fire_hazard=fire_hazard,
            fire_resistance_limit=fire_resistance_limit,
            factory_feature=factory_feature
        )
    )
    
    return response

@mcp.tool()
def get_factory_evacuation_requirements_mcp(
    fire_hazard: str,
    fire_resistance_limit: str,
    factory_feature: str
) -> str:
    """
    该工具可以通过检索上下文，基于给定工厂的火灾危险性和耐火等级，给出其空间内任意一点到最近安全出口直线距离的最低要求
    
    Args:
        fire_hazard (str): 工厂的火灾危险性
        fire_resistance_limit (str): 工厂的耐火等级
        factory_feature (str): 工厂的特征（如多层厂房等）
    """
    
    from tools.factory.get_factory_evacuation_requirements import get_factory_evacuation_requirements, FactoryEvacuationRequirementsInput

    response = get_factory_evacuation_requirements(
        FactoryEvacuationRequirementsInput(
            fire_hazard=fire_hazard,
            fire_resistance_limit=fire_resistance_limit,
            factory_feature=factory_feature
        )
    )
    
    return response

@mcp.tool()
def analyze_factory_material_type_mcp(
    question: str
) -> str:
    """
    该工具可以通过检索上下文，基于给定工厂的火灾危险性和耐火等级，给出其空间内任意一点到最近安全出口直线距离的最低要求
    
    Args:
        question (str): 工厂的火灾危险性和耐火等级
    """
    
    from tools.factory.analyze_factory_material_type import analyze_factory_material_type

    response = analyze_factory_material_type(
        question=question
    )
    
    return response

if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')