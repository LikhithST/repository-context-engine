from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import os

CHROMA_PATH = "db/"

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def main():
    if not os.path.exists(CHROMA_PATH):
        raise FileNotFoundError(f"ChromaDB not found at '{CHROMA_PATH}'. Run ingest.py first.")

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)
    retriever = db.as_retriever(search_kwargs={"k": 3})

    llm = OllamaLLM(model="phi3")

    prompt = PromptTemplate.from_template("""
Use the following context to answer the question.
If you don't know the answer, say so.

Context: {context}

Question: {question}

Answer:""")

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    query = input("Enter your question: ").strip()
    if not query:
        print("No query provided.")
        return

    print(f"\n--- Question: {query} ---")
    answer = chain.invoke(query)
    print("\n--- Answer ---")
    print(answer)

if __name__ == "__main__":
    main()