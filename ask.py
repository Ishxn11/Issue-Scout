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
llm = OllamaChatGenerator(
    model="llama3.2",
    timeout=300,
    generation_kwargs={"temperature": 0},
)

question = input("Ask about issues: ")
docs = retriever.run(query=question, top_k=1)["documents"]

context = "\n\n".join(
    f"### Issue {d.meta['url'].split('/')[-1]}: {d.meta['title']}\n{d.content[:800]}"
    for d in docs
)

prompt = f"""Answer the question in one or two sentences, using only the text below.
Do not mention anything the question did not ask about.
If the text doesn't answer it, reply only: I don't know.

{context}

Question: {question}"""

print(context)

reply = llm.run(messages=[ChatMessage.from_user(prompt)])["replies"][0]
print(reply.text)

print("\nSources:")
for d in docs:
    print("-", d.meta["url"])