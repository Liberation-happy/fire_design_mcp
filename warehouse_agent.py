from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("warehouse_agent", log_level="ERROR")

@mcp.tool()
def analyze_warehouse_evacuation_requirements_mcp(
    question: str
) -> str:
    """
    该工具可以通过检索上下文，基于给定的仓库特征，给出对应仓库的疏散要求

    Args:
        question (str): 用户提出的问题，包含仓库基本信息
    """

    from tools.warehouse.analyze_warehouse_evacuation_requirements import analyze_warehouse_evacuation_requirements

    response = analyze_warehouse_evacuation_requirements(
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
