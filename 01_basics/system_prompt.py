"""
Module 01 — Basics
System prompt : donner une personnalité / des instructions globales à Claude.

Concepts couverts :
- Paramètre "system" : instructions permanentes pour toute la conversation
- Différence entre system prompt et message utilisateur
- Cas d'usage : persona, langue forcée, contraintes de réponse
"""

import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=1024,
    system=(
        "Tu es un assistant expert en développement logiciel. "
        "Tu réponds toujours de façon concise, en français, "
        "et tu illustres chaque concept avec un exemple de code Python."
    ),
    messages=[
        {"role": "user", "content": "C'est quoi une liste chaînée ?"}
    ]
)

print(message.content[0].text)
