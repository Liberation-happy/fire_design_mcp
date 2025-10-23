# 用于构建RAG系统的索引
from langchain_community.document_loaders import CSVLoader
from langchain_community.vectorstores import FAISS

from base.embeddings import embeddings


# 使用csv文件构建索引
def create_csv_index(file_path, folder_path, index_name):
    loader = CSVLoader(file_path=file_path, encoding="utf-8")
    data = loader.load()
    db = FAISS.from_documents(data, embeddings)
    db.save_local(folder_path, index_name)


# 使用本地txt文件构建索引
def create_local_txt_index(file_path, folder_path, index_name):
    with open(file_path, "r", encoding="utf-8") as file:
        ls = file.readlines()
    db = FAISS.from_texts(ls, embeddings)
    db.save_local(folder_path, index_name)
