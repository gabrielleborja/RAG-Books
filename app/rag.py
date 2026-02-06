from openai import OpenAI
from scripts.index import search
import os
import getenv

API_KEY = os.getenv("API_KEY")
client = OpenAI(api_key=API_KEY)

def rag_answer(question: str, k: int = 5):
    results = search(question, k)

    context = "\n\n".join(
        f"[Capítulo {r['metadata']['chapter']}]\n{r['text']}"
        for r in results
    )

    prompt = f"""
Você é um assistente que responde APENAS com base no texto fornecido.
Se a resposta não estiver explicitamente no texto, diga:
"Não há informação suficiente no texto para responder."

Texto:
{context}

Pergunta:
{question}

Responda apenas com informações presentes no texto.


Resposta:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1
    )

    return response.choices[0].message.content


# TESTE
if __name__ == "__main__":
    print(rag_answer("Qual a profissão de Cristiano Palha?"))
