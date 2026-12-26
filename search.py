import duckdb
from haystack import Document
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever

# 1. Read the issues saved by load_issues.py
con = duckdb.connect("github_issues.duckdb", read_only=True)
rows = con.sql("SELECT title, body, url FROM github.issues").fetchall()

# 2. Turn each issue into a Haystack Document
docs = [Document(content=f"{title}\n{body or ''}", meta={"title": title, "url": url})
        for title, body, url in rows]

# 3. Store them
store = InMemoryDocumentStore()
store.write_documents(docs)

# 4. Search
retriever = InMemoryBM25Retriever(document_store=store)
question = input("Search issues: ")
for doc in retriever.run(query=question, top_k=5)["documents"]:
    print("-", doc.meta["title"])
    print(" ", doc.meta["url"])