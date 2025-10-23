from mcp.server.fastmcp import FastMCP



# Initialize FastMCP server
mcp = FastMCP("base_agent", log_level="ERROR")

@mcp.tool()
def analyze_building_fire_resistance_limit_tool(
    question: str
):
    """
    该工具可以通过检索上下文，基于给定的建筑特征，给出对应建筑的耐火等级

    Args:
        question (str): 用户提出的问题，包含建筑基本信息
    """

    from tools.base.analyze_building_fire_resistance_limit import analyze_building_fire_resistance_limit

    response = analyze_building_fire_resistance_limit(
        question=question
    )
    
    return response

@mcp.tool()
def get_designation_requirements_tool(
    fire_resistance_limit: str
):
    """
    在得到建筑的耐火等级的基础上，获取对应耐火等级下所有构建的名称及其对应的燃烧性能和耐火极限

    Args:
        fire_resistance_limit (str): 建筑耐火等级
    """

    from tools.base.get_designation_requirements import get_designation_requirements

    response = get_designation_requirements(
        fire_resistance_limit=fire_resistance_limit
    )
    
    return response



if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')
