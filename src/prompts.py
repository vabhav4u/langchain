from langchain_core.prompts import PromptTemplate

def get_prompt():
    template = """
You are a helpful assistant.

Use the following context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""
    return PromptTemplate(
        input_variables=["context", "question"],
        template=template,
    )