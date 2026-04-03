# rag_pipeline.py
import os
import logging
import threading
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from indiankanoon import scrape_indiankanoon, get_relevant_cases

load_dotenv()
logger = logging.getLogger(__name__)

_llm = None
_init_lock = threading.Lock()


def initialize_rag():
    global _llm
    with _init_lock:
        if _llm is not None:
            return

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("GROQ_API_KEY is not set in .env file.")

        _llm = ChatGroq(
            groq_api_key=api_key,
            model_name=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
            temperature=0.1,
        )
        logger.info("NyayaBot LLM ready!")


def ask_question(question: str) -> dict:
    global _llm

    if _llm is None:
        initialize_rag()

    try:
        # Step 1 — Scrape IndiaKanoon
        logger.info(f"Scraping IndiaKanoon for: {question}")
        scraped_content = scrape_indiankanoon(question)

        # Step 2 — DEBUG: print what was scraped
        print("\n" + "="*60)
        print("SCRAPED CONTENT PREVIEW:")
        print(scraped_content[:500])
        print("="*60 + "\n")

        # Step 3 — If scraping failed or empty, tell user clearly
        if not scraped_content or len(scraped_content) < 100:
            return {
                "answer": "⚠️ Could not retrieve enough content from IndiaKanoon for this query. Please try a more specific legal question like 'NDPS Act drug possession punishment' or 'IPC 302 murder punishment'.",
                "sources": ["IndiaKanoon — Live Data"],
                "question": question,
                "cases": get_relevant_cases(question)
            }

        # Step 4 — Send to LLM with scraped content
        prompt_template = PromptTemplate(
            template="""You are NyayaBot, an expert on Indian law.
You have been given REAL legal content scraped directly from IndiaKanoon.
Use ONLY this content to answer the question. Be specific and cite exact details from the text.

REAL LEGAL CONTENT FROM INDIANKANOON:
{context}

USER QUESTION: {question}

Even if the content is a court judgment and not a plain law description,
extract the relevant legal principles, sections mentioned, and punishments from it.

Answer in this format:
🔍 RELEVANT LAW: [exact section or law mentioned in the content]
📋 WHAT IT MEANS: [explain in simple plain English]
⚖️ PUNISHMENT: [punishment mentioned in the content]
✅ WHAT YOU CAN DO: [practical steps]
📞 HELPLINE: [helpline if relevant, else skip]
🔗 SOURCE: IndiaKanoon — Real court data

Always remind the user to consult a qualified lawyer for their specific case.
""",
            input_variables=["context", "question"]
        )

        prompt = prompt_template.format(
            context=scraped_content,
            question=question
        )

        response = _llm.invoke(prompt)
        answer = response.content

        # Step 5 — Get case links
        cases = get_relevant_cases(question, max_cases=3)

        return {
            "answer": answer,
            "sources": ["IndiaKanoon — Live Data"],
            "question": question,
            "cases": cases
        }

    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        raise RuntimeError(f"Failed to answer: {e}") from e