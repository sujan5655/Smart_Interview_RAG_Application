import os 
from groq import Groq
from app.embeddings import generate_embeddings
from app.vector_db import search_vectors
from dotenv import load_dotenv
load_dotenv()
client=Groq(
  api_key=os.getenv("GROQ_API_KEY")
)

def generate_answer(question,history):
  # convert question into embedding
  embeddings=generate_embeddings([question][0])
  results=search_vectors(embeddings)
  context="\n\n".join(results)
  # prepare conversation
  messages=[
    {
      "role":"system",
      "content":f"""            
      You are a helpful AI assistant.

            Answer questions using the following context:
            {context}

            If the answer is not available in the context,
            say you don't know."""

    }
  ]
  messages.extend(history)
  messages.append({
        "role": "user",
        "content": question
    })
  response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.3
    )
  return response.choices[0].message.content

