from langchain_classic.chains import RetrievalQA
from llm import get_llm
from prompts import get_prompt
from vectorstore import create_vectorstore

def build_rag_chain():

    llm = get_llm()
    vectorstore = create_vectorstore()
    retriever = vectorstore.as_retriever()

    prompt = get_prompt()

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type_kwargs={"prompt": prompt},
    )

    return chain