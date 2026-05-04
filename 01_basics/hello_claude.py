"""
Module 01 — Basics
Premier appel à l'API Anthropic : envoyer un message et recevoir une réponse.

Concepts couverts :
- Initialisation du client Anthropic
- Structure d'un message (role: user / assistant)
- Paramètres clés : model, max_tokens
- Accès au contenu de la réponse
"""

import anthropic
from dotenv import load_dotenv

load_dotenv()

# Initialisation du client — lit ANTHROPIC_API_KEY depuis .env
client = anthropic.Anthropic()

# Premier appel : message simple
message = client.messages.create(
    model="claude-haiku-4-5-20251001",  # Modèle rapide et économique
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Explique-moi c'est quoi l'informatique quantique en 3 lignes."}
    ]
)

# La réponse est dans message.content[0].text
print("Réponse de Claude :")
print(message.content[0].text)

print("\n--- Métadonnées ---")
print(f"Modèle utilisé   : {message.model}")
print(f"Tokens en entrée : {message.usage.input_tokens}")
print(f"Tokens en sortie : {message.usage.output_tokens}")
print(f"Raison d'arrêt   : {message.stop_reason}")
