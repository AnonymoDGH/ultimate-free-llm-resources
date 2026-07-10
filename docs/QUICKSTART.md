# Quickstart — stack free en 10 minutos

## 1. Cuentas sin tarjeta (elige 2–3)

1. [Google AI Studio](https://aistudio.google.com) → Get API key  
2. [Groq Console](https://console.groq.com) → API Keys  
3. [OpenRouter](https://openrouter.ai) → Keys  
4. (Opcional) [Cerebras](https://cloud.cerebras.ai) · [GitHub Models](https://github.com/marketplace/models)

## 2. Local ilimitado

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2
ollama run llama3.2 "Hola"
```

## 3. Repo scripts

```bash
git clone https://github.com/AnonymoDGH/ultimate-free-llm-resources.git
cd ultimate-free-llm-resources
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# edita .env con tus keys
python scripts/list_openrouter_free.py
python scripts/test_providers.py
python scripts/stack_free_daily.py
```

## 4. Primer chat multi-provider (LiteLLM opcional)

```bash
pip install litellm
export OPENROUTER_API_KEY=...
python -c "
from litellm import completion
r = completion(
    model='openrouter/google/gemma-4-31b-it:free',
    messages=[{'role':'user','content':'Hola'}],
)
print(r.choices[0].message.content)
"
```

## 5. Buenas prácticas

- No mandes secretos a free tiers con training de datos (Gemini free fuera de EU, Mistral Experiment).
- Cachea respuestas y usa el modelo más pequeño que funcione.
- Para producción: paga un tier con SLA; free es para prototipo.
- Combina providers: si Groq da 429, fallback a Gemini u OpenRouter.
