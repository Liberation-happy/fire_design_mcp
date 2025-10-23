from langchain_community.vectorstores import FAISS

from base.embeddings import embeddings

fire_resistance_limit_vector_store = FAISS.load_local(
        folder_path="faiss_db/fire_resistance_limit/",
        index_name="fire_resistance_limit",
        embeddings=embeddings,
        allow_dangerous_deserialization=True
    )

# 获取耐火等级的retriever
fire_resistance_limit_retriever = fire_resistance_limit_vector_store.as_retriever()


factory_floors_area_layout_vector_store = FAISS.load_local(
    folder_path="faiss_db/factory/floors_area_layout",
    index_name="floors_area_layout",
    embeddings=embeddings,
    allow_dangerous_deserialization=True
)

# 获取工厂楼层、面积、房间布置的retriever
factory_floors_area_layout_retriever = factory_floors_area_layout_vector_store.as_retriever()


warehouse_floors_area_layout_vector_store = FAISS.load_local(
    folder_path="faiss_db/warehouse/floors_area_layout",
    index_name="floors_area_layout",
    embeddings=embeddings,
    allow_dangerous_deserialization=True
)

# 获取仓库楼层、面积、房间布置的retriever
warehouse_floors_area_layout_vector_store_retriever = warehouse_floors_area_layout_vector_store.as_retriever()


factory_evacuation_requirements_vector_store = FAISS.load_local(
    folder_path="faiss_db/factory/evacuation_requirements",
    index_name="evacuation_requirements",
    embeddings=embeddings,
    allow_dangerous_deserialization=True
)

# 获取工厂疏散要求的retriever
factory_evacuation_requirements_retriever = factory_evacuation_requirements_vector_store.as_retriever()


