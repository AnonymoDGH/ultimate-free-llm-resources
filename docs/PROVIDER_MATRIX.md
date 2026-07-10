# Matriz rápida de proveedores (julio 2026)

Fuente de datos estructurada: [`../data/providers.csv`](../data/providers.csv)

## Forever-free (sin tarjeta)

| Proveedor | RPM | Diario | OpenAI SDK | Multimodal | Notas de privacidad |
|-----------|-----|--------|------------|------------|---------------------|
| Google AI Studio | 5–30 | ~1.5K RPD Flash | Parcial | Excelente | Training fuera EU/UK |
| Groq | 30–60 | ~1K RPD (14.4K en 8B) | Sí | Texto (+ Whisper) | No training (ToS free) |
| Cerebras | 5–30 | ~1M tokens | Sí | Texto | Catálogo volátil |
| OpenRouter free | 20 | 50 / 1K c/ $10 | Sí | Según modelo | No training OR |
| GitHub Models | 10–15 | 50–150 | Sí | Según modelo | Preview, no prod |
| Mistral Experiment | var | ~1B tok/mes | Sí | Sí (Pixtral) | Opt-in training |
| Cloudflare Workers AI | alto | 10K neurons | Parcial | Texto/img/audio | Edge |
| NVIDIA NIM | ~40 | créditos | Sí | Variado | Prototyping |
| HF Inference Providers | bajo | $0.10/mes | Sí | Variado | Hub ecosystem |

## Trial credits

| Proveedor | Crédito típico | Caducidad | Mejor para |
|-----------|----------------|-----------|------------|
| Modal | ~$30/mo | mensual | GPU jobs |
| Baseten | ~$30 | — | Deploy custom |
| SambaNova | ~$5 + free tier | ~30d credits | Llama grande |
| Fireworks | ~$1 | — | OSS rápido |
| Hyperbolic | ~$1–5 | — | GPUs baratas |
| AI21 | ~$10 | 3 meses | Jamba |
| DeepSeek | grant tokens | — | Reasoning barato |
| xAI | ~$25 | var | Grok |

## Local (siempre free)

Ollama · LM Studio · llama.cpp · vLLM · Jan · LocalAI · GPT4All · Open WebUI

## Cómo apilar

```
Usuario / App
    │
    ├─► Gemini Flash     (volumen + visión)
    ├─► Groq 8B/70B      (latencia)
    ├─► OpenRouter free  (variedad / fallback)
    ├─► Cerebras         (throughput)
    └─► Ollama           (offline / PII)
```

Si un provider devuelve 429 → siguiente en la cadena (LiteLLM `fallbacks` o tu propio router).
