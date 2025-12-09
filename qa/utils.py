from typing import List
import os

from dotenv import load_dotenv

from .models import FAQ

# Load environment variables from .env if present
load_dotenv()

# Try to import OpenAI, but don't require it
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None  # type: ignore

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Create OpenAI client only if both the library and key exist
client = OpenAI(api_key=OPENAI_API_KEY) if (OpenAI and OPENAI_API_KEY) else None


def retrieve_top_faqs(question: str, top_k: int = 2) -> List[FAQ]:
    """
    Very simple retrieval: score FAQs based on word overlap with the question.
    No external libraries needed. Good enough for this small dataset.
    """

    faqs = list(FAQ.objects.all())
    if not faqs:
        return []

    q_words = set(question.lower().split())

    scored = []
    for faq in faqs:
        text = f"{faq.question} {faq.answer}".lower()
        words = set(text.split())
        score = len(q_words & words)
        scored.append((score, faq))

    # Sort by score descending
    scored.sort(key=lambda x: x[0], reverse=True)

    # Take FAQs with positive score, or fallback to first few
    top = [faq for score, faq in scored if score > 0][:top_k]
    if not top:
        top = faqs[:top_k]

    return top


def generate_ai_answer(question: str, top_faqs: List[FAQ]) -> str:
    """
    Generates an AI-style answer.

    - If OpenAI client works: uses gpt-4o-mini.
    - If OpenAI fails (no key, quota, network, etc.): falls back to a
      rule-based answer built directly from the retrieved FAQs.
    """

    # Build context from retrieved FAQs for both OpenAI and fallback
    context = "\n".join([f"Q: {faq.question}\nA: {faq.answer}" for faq in top_faqs])

    prompt = f"""
You are a legal FAQ assistant.

Use the following context to answer the user's question clearly and accurately.

Context:
{context}

User Question:
{question}
"""

    # Try OpenAI first
    try:
        if not client:
            # If there is no client configured, go straight to fallback
            raise Exception("OpenAI client not configured or API key missing")

        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a legal FAQ assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )

        return completion.choices[0].message.content.strip()

    except Exception as e:
        # IMPORTANT: this catches quota errors (insufficient_quota),
        # network issues, invalid key, etc.
        print("[OpenAI Fallback Triggered]", str(e))

        # Fallback: build a clear answer directly from the FAQs
        if top_faqs:
            fallback = "Based on our legal FAQs, here is the best available guidance:\n\n"
            for faq in top_faqs:
                fallback += f"• {faq.answer}\n"
            fallback += (
                "\nThis information is general in nature. For case-specific legal "
                "advice, please consult an attorney."
            )
            return fallback

        # Extreme edge case: no FAQs at all
        return (
            "I'm unable to generate a response right now because no FAQ data is "
            "available. Please try again later or consult a legal professional."
        )