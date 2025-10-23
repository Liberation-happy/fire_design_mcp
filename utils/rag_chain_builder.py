from typing import Type

from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableSequence
from langchain_core.utils.pydantic import TBaseModel
from langchain_core.vectorstores import VectorStoreRetriever

from base.llm import llm


def build_rag_chain(
        prompt_template: str,
        retriever: VectorStoreRetriever,
        parser_model: Type[TBaseModel] | None = None
) -> RunnableSequence:
    prompt = PromptTemplate.from_template(prompt_template)

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    if parser_model is None:

        rag_chain = (
                {"context": retriever | format_docs, "question": RunnablePassthrough()}
                | prompt
                | llm
                | StrOutputParser()
        )

    else:
        rag_chain = (
                {"context": retriever | format_docs, "question": RunnablePassthrough()}
                | prompt
                | llm
                | PydanticOutputParser(pydantic_object=parser_model)
        )

    return rag_chain
