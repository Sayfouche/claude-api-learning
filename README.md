# Claude API Learning

Projet d'apprentissage — formation "Building with the Claude API" (Anthropic Academy).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copier `.env` et ajouter ta clé API :
```
ANTHROPIC_API_KEY=sk-ant-...
```

## Modules

| Module | Sujet | Concepts |
|--------|-------|----------|
| `01_basics/` | Premiers appels API | client, messages, system prompt, tokens |
| `02_streaming/` | Streaming | stream de tokens en temps réel |
| `03_conversations/` | Mémoire conversationnelle | historique messages, multi-turn |
| `04_vision/` | Vision | analyse d'images |
| `05_tool_use/` | Tool Use | Claude qui appelle des fonctions |
| `06_agents/` | Agents | boucle autonome multi-étapes |

## Lancer un exercice

```bash
source .venv/bin/activate
python 01_basics/hello_claude.py
```
