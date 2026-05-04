import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Load environment variables
load_dotenv()

# Configuration
README_PATH = "data/README.md"  # Ensure your README is here
CHROMA_PATH = "db/"

def main():
    # 1. Load the README
    if not os.path.exists(README_PATH):
        print(f"Error: {README_PATH} not found.")
        return

    print(f"--- Loading {README_PATH} ---")
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # 2. Specialized Markdown Chunking
    # We define which headers indicate a new section/context
    headers_to_split_on = [
        ("#", "Header 1"),
        ("##", "Header 2"),
        ("###", "Header 3"),
    ]

    print("--- Applying Markdown Header Splitting ---")
    markdown_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=headers_to_split_on, 
        strip_headers=False # We keep headers in the text for extra context
    )
    md_header_splits = markdown_splitter.split_text(content)

    # 3. Recursive Sub-chunking
    # If a section (like 'API Reference') is still too large, 
    # we break it into smaller pieces but keep the header metadata.
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    final_chunks = text_splitter.split_documents(md_header_splits)
    print(f"Split into {len(final_chunks)} chunks with structural metadata.")

    # 4. Embeddings
    # Using the 'all-MiniLM-L6-v2' local model from the video
    print("--- Generating Embeddings & Saving to VectorDB ---")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 5. VectorDB (Chroma)
    # This creates the DB and saves it locally
    db = Chroma.from_documents(
        documents=final_chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH
    )
    
    print(f"Successfully indexed README to {CHROMA_PATH}.")

if __name__ == "__main__":
    main()