from langchain_community.utilities import SQLDatabase

db = SQLDatabase.from_uri("mysql://root:xxz20021124@localhost:3306/firelawllm-agent")
