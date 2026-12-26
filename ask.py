import duckdb
from haystack import Document
from haystack.dataclasses import ChatMessage
from haystack.document_stores.in_memory import InMemoryDocumentStore
from haystack.components.retrievers.in_memory import InMemoryBM25Retriever
from haystack_integrations.components.generators.ollama import OllamaChatGenerator

con = duckdb.connect("github_issues.duckdb", read_only=True)
rows = con.sql("SELECT title, body, url FROM github.issues").fetchall()

store = InMemoryDocumentStore()
store.write_documents([Document(content=f"{t}\n{b or ''}", meta={"title": t, "url": u})
                       for t, b, u in rows])
retriever = InMemoryBM25Retriever(document_store=store)
llm = OllamaChatGenerator(model="llama3.2", timeout=300)

question = input("Ask about issues: ")
docs = retriever.run(query=question, top_k=3)["documents"]

context = "\n\n".join(d.content[:800] for d in docs)  # shortened to keep it fast
prompt = f"""You are helping a developer. Below are GitHub issues.
List each issue that mentions CSV or the question topic, with one line on its problem.
If none are related, say so.

ISSUES:
{context}

Question: {question}"""

print(context)

reply = llm.run(messages=[ChatMessage.from_user(prompt)])["replies"][0]
print(reply.text)

print("\nSources:")
for d in docs:
    print("-", d.meta["url"])