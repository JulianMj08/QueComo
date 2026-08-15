from ollama import chat
import json
import time

from ai.prompts import PROMPT_EXTRACT_TICKET
from ai.preprocessing import preprocess_invoice


def extract_ticket(route_img: str):

    # -----------------------------
    # 1. PREPROCESAMIENTO
    # -----------------------------

    inicio = time.time()

    processed_image = preprocess_invoice(route_img)

    fin = time.time()

    print(f"⏱️ Preprocesamiento: {fin - inicio:.2f} segundos")


    # -----------------------------
    # 2. OLLAMA
    # -----------------------------

    inicio = time.time()

    response = chat(
        model="gemma3:4b",
        format="json",
        messages=[
            {
                "role": "user",
                "content": PROMPT_EXTRACT_TICKET,
                "images": [processed_image]
            }
        ]
    )

    fin = time.time()

    print(f"🤖 Ollama: {fin - inicio:.2f} segundos")


    # -----------------------------
    # 3. JSON
    # -----------------------------

    inicio = time.time()

    result = json.loads(response.message.content)

    fin = time.time()

    print(f"📦 JSON: {fin - inicio:.2f} segundos")

    return result





# from ollama import chat
# import json

# from ai.prompts import PROMPT_EXTRACT_TICKET
# from ai.preprocessing import preprocess_invoice

# def extract_ticket(route_img: str):

#     processed_image = preprocess_invoice(route_img)

#     response = chat(
#         model="qwen2.5vl:3b",
#         format="json",
#         messages=[
#             {
#                 "role": "user",
#                 "content": PROMPT_EXTRACT_TICKET,
#                 "images": [processed_image]
#             }
#         ]
#     )

#     return json.loads(response.message.content)
    # return response.message.content