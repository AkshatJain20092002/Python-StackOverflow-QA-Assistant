import time
import logging

import pandas as pd

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

from app.vectorstore import vectorstore
from app.config import *

logging.basicConfig(
    filename="rag_api.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

df = pd.read_csv("data/filtered_python_data.csv")

score_lookup = (
    df[["Title", "QuestionScore", "AnswerScore"]]
    .drop_duplicates("Title")
    .set_index("Title")
    .to_dict("index")
)

search_kwargs = {"k": 3, "fetch_k": 20, "lambda_mult": 0.7}

retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs=search_kwargs)

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

SYSTEM_PROMPT = """
You are a Python programming assistant.

You are provided with retrieved Stack Overflow discussions.

Instructions:
1. Answer ONLY using the retrieved context.
2. Prefer information from the most relevant retrieved question.
3. If multiple sources agree, synthesize them into one answer.
4. Include code examples when available.
5. **If the context is sufficient, include a Sources section at the end with the titles of the retrieved questions used.**
6. If the context is insufficient, respond with exactly:
   I don't have enough information in my knowledge base to answer this.

Do not invent information not present in the retrieved context.
Do not add any Sources section when the context is insufficient.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human",
"""
Context:
{context}

Question:
{input}
"""
    )
])


rag_chain = (
    RunnableParallel({
        "context": retriever,
        "input": RunnablePassthrough(),
    })
    .assign(
        answer=(
            lambda x: {
                "context": "\n\n---\n\n".join(
                    doc.page_content for doc in x["context"]
                ),
                "input": x["input"]
            }
        )
        | prompt | llm | StrOutputParser()
    )
)

async def ask(question: str):

    start_time = time.time()

    try:

        result = await rag_chain.ainvoke(question)

        answer = result["answer"]

        sources = []
        seen = set()

        for doc in result["context"]:

            title = doc.metadata.get("title", "Unknown")

            if title in seen:
                continue

            seen.add(title)

            scores = score_lookup.get(title, {})

            sources.append({
                "title": title,
                "tag": doc.metadata.get("tags"),
                "question_score": scores.get("QuestionScore"),
                "answer_score": scores.get("AnswerScore"),
                "snippet": (
                    doc.page_content[:500]
                    .replace("\n", " ")
                    + " ...(etc)"
                )
            })
        
        end_time = time.time()
        latency_ms = f"{end_time - start_time} sec"
            

        responses =  {
            "question": question,
            "answer": answer,
            "sources": sources,
            "metadata": {
                "response_time": latency_ms,
                "retrieved_documents": len(result["context"]),
                "unique_sources": len(sources),
            }
        }

        logging.info(
            f"SUCCESS | "
            f"Question='{question[:100]}' | "
            f"Latency={latency_ms}| "
            f"Docs={len(result['context'])}"
        )

        return responses

    except Exception as e:
        
        end_time = time.time()
        latency_ms = f"{end_time - start_time} sec"

        logging.error(
            f"ERROR | "
            f"Question='{question[:100]}' | "
            f"Latency={latency_ms}| "
            f"Error={str(e)}"
        )

        raise