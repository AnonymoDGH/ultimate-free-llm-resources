# 🚀 Ultimate Free LLM Resources

> **La colección más completa de recursos gratuitos de LLMs (julio 2026)** — APIs forever-free, créditos de prueba, modelos open-weight, herramientas locales, frameworks y comparativas.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Updated](https://img.shields.io/badge/updated-2026--07-blue.svg)](#)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> **⚠️ Advertencia:** No abuses de estos servicios gratuitos. El uso excesivo puede hacer que se pierdan para toda la comunidad. Solo se listan proveedores **legítimos** (sin reverse-engineering de chatbots).

> **📌 Nota:** Los free tiers cambian con frecuencia. Verifica siempre en la documentación oficial. Última revisión de este repo: **10 de julio de 2026**.

---

## 📋 Tabla de Contenidos

- [⚡ Resumen rápido (stack $0)](#-resumen-rápido-stack-0)
- [🆓 Proveedores Forever-Free](#-proveedores-forever-free)
- [💳 Proveedores con Créditos de Prueba](#-proveedores-con-créditos-de-prueba)
- [📊 Tabla Comparativa de Free Tiers](#-tabla-comparativa-de-free-tiers)
- [🏠 Hosting Local](#-hosting-local)
- [🤖 Modelos Open Source / Open Weight](#-modelos-open-source--open-weight)
- [🛠️ Frameworks y Herramientas](#️-frameworks-y-herramientas)
- [🗄️ Vector DBs gratuitos](#️-vector-dbs-gratuitos)
- [📈 Comparativa de Modelos](#-comparativa-de-modelos)
- [💻 Scripts de Utilidad](#-scripts-de-utilidad)
- [📚 Aprendizaje](#-aprendizaje)
- [🤝 Contribuir](#-contribuir)
- [⚖️ Licencia y Disclaimer](#️-licencia-y-disclaimer)

---

## ⚡ Resumen rápido (stack $0)

Estrategia recomendada para prototipar **sin tarjeta** combinando free tiers:

| Prioridad | Proveedor | Por qué | Capacidad práctica |
|-----------|-----------|---------|-------------------|
| 1 | **Google AI Studio** | Mejor free tier multimodal + 1M contexto | ~1.500 req/día (Flash) |
| 2 | **Groq** | Inferencia ultra-rápida (LPU) | ~1.000 req/día por modelo |
| 3 | **Cerebras** | Tokens/día generosos, muy rápido | ~1M tokens/día |
| 4 | **OpenRouter `:free`** | Muchos modelos con 1 sola key | 50 RPD (1.000 con $10 top-up) |
| 5 | **GitHub Models** | Acceso a modelos frontier para experimentos | 50–150 RPD |
| 6 | **Mistral** | Plan Experiment generoso (opt-in training) | ~1B tokens/mes |
| 7 | **Ollama (local)** | Ilimitado, privado, offline | Solo tu hardware |

**Stack típico:** Gemini Flash (volumen) + Groq (latencia) + OpenRouter free (variedad) + Ollama (offline) ≈ decenas de miles de requests/día a $0.

---

## 🆓 Proveedores Forever-Free

### OpenRouter
**Sitio:** [openrouter.ai](https://openrouter.ai) · **Tarjeta:** No · **OpenAI-compatible:** Sí

**Límites:**
- 20 requests/minuto
- 50 requests/día (modelos `:free`)
- Hasta **1.000 requests/día** con un top-up de $10 de por vida
- Cuota compartida entre todos los modelos free

**Modelos free destacados (jul 2026 — rotan con frecuencia):**
| Modelo | ID | Contexto | Mejor para |
|--------|-----|----------|------------|
| NVIDIA Nemotron 3 Ultra | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | Agentes, research largo |
| NVIDIA Nemotron 3 Super | `nvidia/nemotron-3-super-120b-a12b:free` | 1M | Multi-agente, docs |
| Gemma 4 31B | `google/gemma-4-31b-it:free` | 262K | Multimodal, multilingüe |
| GPT-OSS 120B | `openai/gpt-oss-120b:free` | 131K | Reasoning + tools |
| GPT-OSS 20B | `openai/gpt-oss-20b:free` | 131K | Ligero / local-friendly |
| Llama 3.3 70B | `meta-llama/llama-3.3-70b-instruct:free` | 131K | Chat general estable |
| Poolside Laguna | `poolside/laguna-m.1:free` | 262K | Coding agentic |
| Cohere North Mini Code | `cohere/north-mini-code:free` | 256K | Código / terminal |
| Qwen3 Next 80B-A3B | `qwen/qwen3-next-80b-a3b-instruct:free` | 262K | RAG, tool use |
| Hermes 3 405B | `nousresearch/hermes-3-llama-3.1-405b:free` | 131K | Generalista |

Lista viva: [openrouter.ai/models](https://openrouter.ai/models) → filtro free / pricing $0.

```python
import requests

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": "Bearer YOUR_API_KEY",
        "HTTP-Referer": "https://your-site.com",
        "X-Title": "My App",
    },
    json={
        "model": "google/gemma-4-31b-it:free",
        "messages": [{"role": "user", "content": "Hola!"}],
    },
)
print(response.json()["choices"][0]["message"]["content"])
```

---

### Google AI Studio (Gemini)
**Sitio:** [aistudio.google.com](https://aistudio.google.com) · **Tarjeta:** No · **OpenAI-compatible:** Parcial (SDK propio + endpoint compatible)

**⚠️ Privacidad:** Fuera de UK/CH/EEA/EU, los datos del free tier **pueden usarse para entrenamiento**.

**Límites orientativos (varían por proyecto/modelo — verifica en AI Studio):**

| Modelo | RPM | RPD | TPM | Contexto |
|--------|-----|-----|-----|----------|
| Gemini 2.5 / 3 Flash | ~15 | ~1.500 | ~1M | 1M+ |
| Gemini Flash-Lite | ~30 | ~1.500 | ~1M | 1M+ |
| Gemini 2.5 Pro (si free) | ~5 | ~50 | ~1M | 1M+ |
| Gemma 3 / 4 | ~30 | alto | alto | 32K–128K+ |

```python
import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")
print(model.generate_content("Hola!").text)
```

---

### Groq
**Sitio:** [console.groq.com](https://console.groq.com) · **Tarjeta:** No · **OpenAI-compatible:** Sí  
**Hardware:** LPU — latencia extremadamente baja.

| Modelo | RPM | RPD | TPM | TPD |
|--------|-----|-----|-----|-----|
| `llama-3.1-8b-instant` | 30 | 14.400 | 6K | 500K |
| `llama-3.3-70b-versatile` | 30 | 1.000 | 12K | 100K |
| `meta-llama/llama-4-scout-17b-16e-instruct` | 30 | 1.000 | 30K | 500K |
| `qwen/qwen3-32b` | 60 | 1.000 | 6K | 500K |
| `openai/gpt-oss-120b` | 30 | 1.000 | 8K | 200K |
| `openai/gpt-oss-20b` | 30 | 1.000 | 8K | 200K |
| `moonshotai/kimi-k2-instruct` | 60 | 1.000 | 10K | 300K |
| Whisper Large v3 / turbo | — | — | audio | STT |

```python
from groq import Groq

client = Groq(api_key="YOUR_API_KEY")
r = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Hola!"}],
)
print(r.choices[0].message.content)
```

---

### Cerebras
**Sitio:** [cloud.cerebras.ai](https://cloud.cerebras.ai) · **Tarjeta:** No · **OpenAI-compatible:** Sí  
**Hardware:** Wafer-scale engine — throughput brutal.

**Límites típicos free:**
- ~30 RPM (algunos planes trial ~5 RPM)
- ~1M tokens/día · ~1M tokens/hora
- Catálogo de modelos **volátil** (revisa dashboard)

**Modelos frecuentes:** Llama 3.3 70B, Qwen3 32B, GPT-OSS 120B, GLM variants.

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://api.cerebras.ai/v1",
)
r = client.chat.completions.create(
    model="llama-3.3-70b",
    messages=[{"role": "user", "content": "Hola!"}],
)
print(r.choices[0].message.content)
```

---

### GitHub Models
**Sitio:** [github.com/marketplace/models](https://github.com/marketplace/models) · **Tarjeta:** No (cuenta GitHub) · **OpenAI-compatible:** Sí

**Límites (preview / Copilot Free):** ~10–15 RPM · ~50–150 RPD · caps de tokens por request (p.ej. 8K in / 4K out en tiers bajos).

**Modelos típicos:** GPT-4o / GPT-4.1, o-series, Llama, Phi, Mistral, Grok, DeepSeek (catálogo rotativo).

Ideal para **experimentar** dentro del ecosistema GitHub, no para producción.

```python
from openai import OpenAI

client = OpenAI(
    api_key="GITHUB_TOKEN",
    base_url="https://models.inference.ai.azure.com",
)
r = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Hola!"}],
)
print(r.choices[0].message.content)
```

---

### Mistral (La Plateforme)
**Sitio:** [console.mistral.ai](https://console.mistral.ai) · **Tarjeta:** No (Experiment) · **OpenAI-compatible:** Sí

**Límites Experiment:** hasta ~1B tokens/mes, rate limits por workspace. Suele requerir **phone verification** y opt-in a training de datos.

**Modelos:** Mistral Small / Large / Medium, Codestral, Magistral (reasoning), Devstral (coding), Pixtral (visión).

**Codestral** (endpoint separado): ~30 RPM · ~2.000 RPD — excelente para completion de código.

---

### Hugging Face Inference Providers
**Sitio:** [huggingface.co/docs/inference-providers](https://huggingface.co/docs/inference-providers) · **Tarjeta:** No

- Free users: ~$0.10/mes en créditos de Inference Providers
- Serverless: rate-limited, modelos populares con cold starts
- PRO ($9/mes): más cuota + ZeroGPU
- Gateway unificado a Groq, Together, Fireworks, Cerebras, etc.

```python
from huggingface_hub import InferenceClient

client = InferenceClient(token="HF_TOKEN")
r = client.chat.completions.create(
    model="meta-llama/Llama-3.3-70B-Instruct",
    messages=[{"role": "user", "content": "Hola!"}],
)
print(r.choices[0].message.content)
```

---

### NVIDIA NIM
**Sitio:** [build.nvidia.com](https://build.nvidia.com) · **Tarjeta:** No · **OpenAI-compatible:** Sí

Free prototyping tier (~40 RPM, créditos diarios). Catálogo amplio: Llama, Nemotron, DeepSeek, Kimi, modelos de visión/audio.

---

### Cloudflare Workers AI
**Sitio:** [developers.cloudflare.com/workers-ai](https://developers.cloudflare.com/workers-ai) · **Tarjeta:** No

- ~10.000 neurons/día en free plan
- Edge global, ideal para apps serverless
- Modelos: Llama, Mistral, Gemma, embeddings, FLUX (imagen), Whisper

```bash
curl https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/ai/run/@cf/meta/llama-3.1-8b-instruct \
  -H "Authorization: Bearer $CF_TOKEN" \
  -d '{"messages":[{"role":"user","content":"Hola!"}]}'
```

---

### Cohere
**Sitio:** [dashboard.cohere.com](https://dashboard.cohere.com) · **Tarjeta:** No (trial)

- ~20 RPM · ~1.000 llamadas/mes (trial)
- ⚠️ Trial suele ser **non-commercial**
- Modelos: Command R / R+ / A, Embed 4, Rerank — excelente para RAG

---

### SambaNova Cloud
**Sitio:** [cloud.sambanova.ai](https://cloud.sambanova.ai) · **Tarjeta:** No

- Free tier persistente + ~$5 créditos signup (caducan ~30 días)
- Hardware RDU propio, muy rápido
- Modelos: Llama 3.3 70B, Llama 4, Qwen, DeepSeek V3.x

---

### DeepSeek
**Sitio:** [platform.deepseek.com](https://platform.deepseek.com) · **Tarjeta:** Variable por región

- Créditos de bienvenida / balance grant (históricamente ~5M tokens)
- Tras el grant: **muy barato** (a menudo el $/token más bajo del mercado)
- Modelos: DeepSeek V3 / V4 Flash-Pro, R1 (reasoning), Coder

---

### xAI (Grok)
**Sitio:** [console.x.ai](https://console.x.ai) · **Tarjeta:** Suele no pedirse al inicio

- ~$25 créditos de signup (programas varían)
- Modelos: Grok 3 / 4 / Fast — fuerte en actualidad y estilo conversacional

---

### Otros forever-free / keyless útiles

| Proveedor | Notas |
|-----------|-------|
| [Chutes](https://chutes.ai) | OSS models, community tier |
| [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) | Multi-provider + BYOK |
| [OpenCode Zen](https://opencode.ai) | Free routing / dev tools |
| [ModelScope](https://modelscope.cn) | Fuerte en China (Qwen, etc.) |
| [SiliconFlow](https://siliconflow.cn) | Open models, free tier regional |
| [Ollama Cloud](https://ollama.com) | Modelos cloud + local unificados |

---

## 💳 Proveedores con Créditos de Prueba

| Proveedor | Créditos | Notas |
|-----------|----------|-------|
| [Modal](https://modal.com) | ~$30/mes | GPU serverless genérico |
| [Baseten](https://baseten.co) | ~$30 | Deploy de modelos custom |
| [AI21](https://www.ai21.com) | ~$10 / 3 meses | Jamba series |
| [Upstage](https://www.upstage.ai) | ~$10 / 3 meses | Solar Pro/Mini |
| [Hyperbolic](https://hyperbolic.xyz) | ~$1–5 | GPUs baratas, OSS grandes |
| [Fireworks](https://fireworks.ai) | ~$1 signup | Inferencia OSS ultra-rápida |
| [Nebius](https://nebius.com) | ~$1+ | H100/A100, open models |
| [Novita](https://novita.ai) | ~$0.50 / 1 año | OSS catalog |
| [Scaleway](https://www.scaleway.com) | ~1M tokens | EU data residency |
| [Alibaba Model Studio](https://www.alibabacloud.com) | tokens Qwen | International |
| [Inference.net](https://inference.net) | trial | Open models |
| [NLP Cloud](https://nlpcloud.com) | ~$15 | Phone verification |
| [Azure AI](https://azure.microsoft.com/free) | $200 / 30 días | Incluye OpenAI en Azure |
| [Replicate](https://replicate.com) | ~$5 | Miles de modelos comunidad |
| [Fal.ai](https://fal.ai) | trial | Imagen/video + LLM |
| [Predibase](https://predibase.com) | trial | Fine-tuning |

> **Together AI:** el crédito universal de signup **ya no está** de forma fiable; suele pedir mínimo ~$5. Sigue siendo excelente para open models de pago.

---

## 📊 Tabla Comparativa de Free Tiers

| Proveedor | Tipo | Tarjeta | RPM | Diario | Mejor uso |
|-----------|------|---------|-----|--------|-----------|
| Google AI Studio | Forever | No | 5–30 | ~1.5K RPD | Multimodal, volumen |
| Groq | Forever | No | 30–60 | ~1K RPD | Latencia mínima |
| Cerebras | Forever | No | 5–30 | ~1M tok | Prompts largos / speed |
| OpenRouter free | Forever | No | 20 | 50–1K RPD | Variedad de modelos |
| GitHub Models | Forever | No | 10–15 | 50–150 | Experimentar frontier |
| Mistral Experiment | Forever* | No | var | ~1B tok/mes | EU + coding |
| Cloudflare Workers AI | Forever | No | alto | 10K neurons | Edge / serverless |
| NVIDIA NIM | Forever | No | ~40 | créditos | Probar Nemotron/OSS |
| Cohere | Trial | No | 20 | ~1K/mes | RAG / embeddings |
| SambaNova | Free+trial | No | 10–30 | $5 credits | Llama grande rápido |
| HuggingFace | Forever | No | bajo | $0.10/mes | Hub + gateway |
| DeepSeek | Grant+pago | var | alto | grant | Reasoning barato |
| Ollama local | Forever | — | ∞ | ∞ | Privacidad total |

\* Opt-in a training de datos en Experiment.

---

## 🏠 Hosting Local

| Herramienta | Mejor para | API OpenAI | GUI | OSS |
|-------------|------------|------------|-----|-----|
| **[Ollama](https://ollama.com)** | Devs, scripts, API local | ✅ | 3rd party | ✅ |
| **[LM Studio](https://lmstudio.ai)** | Principiantes, comparar modelos | ✅ | ✅ Desktop | ❌ |
| **[llama.cpp](https://github.com/ggerganov/llama.cpp)** | Control total, CPU/GPU | ✅ server | CLI | ✅ |
| **[vLLM](https://github.com/vllm-project/vllm)** | Producción, alto throughput | ✅ | — | ✅ |
| **[Jan](https://jan.ai)** | Chat privado desktop | ✅ | ✅ | ✅ |
| **[GPT4All](https://gpt4all.io)** | Docs locales / enterprise light | ✅ | ✅ | ✅ |
| **[LocalAI](https://localai.io)** | Drop-in OpenAI + multimodal | ✅ | Web | ✅ |
| **[Open WebUI](https://openwebui.com)** | UI multi-usuario sobre Ollama | vía backend | ✅ | ✅ |
| **[MLX](https://github.com/ml-explore/mlx)** | Apple Silicon nativo | 3rd | — | ✅ |
| **[SGLang](https://github.com/sgl-project/sglang)** | Serving HF de alto rendimiento | ✅ | — | ✅ |
| **[Exo](https://github.com/exo-explore/exo)** | Inferencia distribuida en red local | var | — | ✅ |
| **[KoboldCpp](https://github.com/LostRuins/koboldcpp)** | Escritura creativa | multi | ✅ | ✅ |
| **[Text Generation WebUI](https://github.com/oobabooga/text-generation-webui)** | Plugins, muchos backends | ✅ | ✅ | ✅ |
| **[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)** | Máx. perf NVIDIA | ✅ | — | ✅ |

### Quickstart Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.3
ollama pull qwen3:8b
ollama pull deepseek-r1:8b
ollama run llama3.3 "Explica transformers en 3 líneas"
```

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
r = client.chat.completions.create(
    model="llama3.3",
    messages=[{"role": "user", "content": "Hola!"}],
)
print(r.choices[0].message.content)
```

### Quickstart vLLM (GPU)

```bash
pip install vllm
python -m vllm.entrypoints.openai.api_server \
  --model Qwen/Qwen3-8B \
  --max-model-len 8192
```

---

## 🤖 Modelos Open Source / Open Weight

### Tier frontier (2026)

| Modelo | Params | Licencia | Contexto | Destaca en |
|--------|--------|----------|----------|------------|
| **DeepSeek V4 Pro / Flash** | MoE 1.6T / lighter | MIT | hasta 1M | Coding + reasoning barato |
| **Kimi K2.x (Moonshot)** | MoE ~1T | Modified MIT | 256K+ | Agentic coding |
| **GLM-5.x (Z.ai)** | MoE ~744B | MIT | long | Enterprise, clean license |
| **Llama 4 Scout / Maverick** | MoE | Llama Community | 1M–10M | Ultra long context |
| **Qwen3 / 3.6 series** | 0.6B–235B+ | Apache 2.0 | 128K–1M | Coding, multilingüe |
| **Gemma 4** | 2B–31B | Apache 2.0 | 128K–256K | Local / multimodal |
| **Mistral Large 3 / Small 4** | var | Apache 2.0 | 256K | EU, multilingual |
| **Phi-4 / Phi-4 Mini** | 14B / 3.8B | MIT | 128K | Edge + reasoning |
| **GPT-OSS 120B / 20B** | 120B / 20B | Apache 2.0 | 131K | Open reasoning OpenAI |
| **Nemotron 3** | Nano→Ultra | NVIDIA | hasta 1M | Agentes (free en OR) |

### Por caso de uso

| Caso | Top open | Alternativa local pequeña |
|------|----------|---------------------------|
| Código | Qwen3-Coder, DeepSeek V4, Devstral | Qwen3 8B / 14B |
| Razonamiento | DeepSeek R1 / V4, GPT-OSS 120B | DeepSeek-R1 distill 8B–32B |
| Chat general | Llama 3.3 70B, Gemma 4 31B | Llama 3.2 3B, Gemma 4B |
| Long context / RAG | Llama 4 Scout (10M), Qwen long | Gemma / Qwen 32K–128K |
| Edge / móvil | Phi-4 Mini, Gemma 2B–4B, Qwen 0.6B–3B | mismos |
| Multimodal | Gemma 4, Qwen-VL, Llama 4 | Gemma 4B vision |

### Cuantización / runtime

| Tech | Uso |
|------|-----|
| **GGUF + llama.cpp / Ollama** | CPU/GPU consumer, más portable |
| **AWQ / GPTQ / EXL2** | GPU NVIDIA, máxima velocidad |
| **bitsandbytes (8/4-bit)** | HF Transformers, fine-tune |
| **MLX quant** | Mac Apple Silicon |
| **Speculative decoding** | 2–3× speedup (vLLM, llama.cpp, TRT-LLM) |

---

## 🛠️ Frameworks y Herramientas

### Orquestación / Agents
| Proyecto | Qué es |
|----------|--------|
| [LangChain](https://langchain.com) / [LangGraph](https://langchain.com/langgraph) | Chains + agents con estado |
| [LlamaIndex](https://www.llamaindex.ai) | RAG y data connectors |
| [CrewAI](https://www.crewai.com) | Multi-agente por roles |
| [AutoGen](https://github.com/microsoft/autogen) | Multi-agente Microsoft |
| [OpenAI Swarm / Agents SDK](https://github.com/openai/swarm) | Orquestación ligera |
| [Semantic Kernel](https://learn.microsoft.com/semantic-kernel) | Enterprise multi-lenguaje |
| [Haystack](https://haystack.deepset.ai) | Pipelines NLP/RAG |
| [DSPy](https://dspy.ai) | Prompting programático optimizable |
| [PydanticAI](https://ai.pydantic.dev) | Agents type-safe |
| [Smolagents](https://github.com/huggingface/smolagents) | Agents mínimos HF |

### Structured output
| Proyecto | Qué es |
|----------|--------|
| [Instructor](https://python.useinstructor.com) | Pydantic + LLM |
| [Outlines](https://outlines-dev.github.io/outlines/) | Generación con constraints |
| [Guidance](https://github.com/guidance-ai/guidance) | Control token a token |
| [LMQL](https://lmql.ai) | Query language para LLMs |

### Evaluación
| Proyecto | Qué es |
|----------|--------|
| [Promptfoo](https://www.promptfoo.dev) | Eval + CI para prompts |
| [Ragas](https://docs.ragas.io) | Métricas RAG |
| [DeepEval](https://deepeval.com) | Unit tests para LLM apps |
| [TruLens](https://www.trulens.org) | Tracing + feedback |
| [LangSmith](https://www.langchain.com/langsmith) | Observability LangChain |

### Routing / gateways open source
| Proyecto | Qué es |
|----------|--------|
| [LiteLLM](https://github.com/BerriAI/litellm) | 100+ providers, 1 interfaz OpenAI |
| [Portkey](https://portkey.ai) | Gateway + observability |
| [OpenRouter](https://openrouter.ai) | Hosted multi-model router |

---

## 🗄️ Vector DBs gratuitos

| DB | Free tier | Notas |
|----|-----------|-------|
| [Chroma](https://www.trychroma.com) | OSS local + cloud | Ideal para empezar |
| [Qdrant](https://qdrant.tech) | 1GB cloud + OSS | Alto rendimiento |
| [Weaviate](https://weaviate.io) | Sandbox free | Módulos embeddings |
| [Milvus / Zilliz](https://zilliz.com) | Free tier | Enterprise scale |
| [LanceDB](https://lancedb.com) | OSS serverless | Formato Lance |
| [Pinecone](https://www.pinecone.io) | Serverless free | Managed clásico |
| [pgvector](https://github.com/pgvector/pgvector) | OSS en Postgres | Si ya usas SQL |
| [Voyage AI](https://www.voyageai.com) | tokens free | Embeddings de calidad |
| [Nomic Embed](https://www.nomic.ai) | free/OSS | Embeddings locales |

---

## 📈 Comparativa de Modelos

> Cifras orientativas de benchmarks públicos 2025–2026 (MMLU / coding / reasoning varían por versión). Úsalas como guía, no como ranking absoluto.

### Clase frontier (propietario + open top)

| Modelo | Tipo | Fortaleza | Contexto típico |
|--------|------|-----------|-----------------|
| Claude 4.x Sonnet/Opus | Prop | Código, escritura, agents | 200K+ |
| GPT-5.x / o-series | Prop | General + tools | 128K+ |
| Gemini 2.5/3 Pro-Flash | Prop | Multimodal + long context | 1M+ |
| DeepSeek V4 / R1 | Open | Reasoning + precio | 64K–1M |
| Qwen3-Coder / Max | Open/API | Coding agentic | 256K–1M |
| Llama 4 Scout | Open | Longest context | hasta 10M |
| Kimi K2.x | Open | Agents | 256K |
| Grok 4 | Prop | Actualidad / estilo | var |

### Mejores free/API para cada tarea

| Tarea | Mejor free API | Alternativa |
|-------|----------------|-------------|
| Volumen diario | Gemini Flash (AI Studio) | Groq 8B instant |
| Latencia | Groq / Cerebras | Cloudflare edge |
| Código gratis | OpenRouter free (Qwen/Poolside/Nemotron) | Codestral free |
| Reasoning gratis | GPT-OSS 120B free / DeepSeek grant | R1 distill en Groq |
| Multimodal gratis | Gemini Flash / Gemma 4 free | HF vision models |
| Privacidad | Ollama + Qwen3/Gemma4 local | Jan / LM Studio |

---

## 💻 Scripts de Utilidad

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env       # rellena las keys que tengas
```

| Script | Descripción |
|--------|-------------|
| [`scripts/list_openrouter_free.py`](scripts/list_openrouter_free.py) | Lista modelos `:free` vivos en OpenRouter |
| [`scripts/test_providers.py`](scripts/test_providers.py) | Smoke-test de providers configurados en `.env` |
| [`scripts/compare_latency.py`](scripts/compare_latency.py) | Compara latencia entre endpoints OpenAI-compatible |
| [`scripts/stack_free_daily.py`](scripts/stack_free_daily.py) | Estima capacidad diaria del stack free |

Ejemplos:

```bash
python scripts/list_openrouter_free.py
python scripts/test_providers.py
python scripts/compare_latency.py --prompt "Say hi in one word"
python scripts/stack_free_daily.py
```

---

## 📚 Aprendizaje

### Docs oficiales
- [OpenAI Platform](https://platform.openai.com/docs)
- [Anthropic Docs](https://docs.anthropic.com)
- [Google AI Gemini](https://ai.google.dev/gemini-api/docs)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [LangChain](https://python.langchain.com) · [LlamaIndex](https://docs.llamaindex.ai)

### Cursos
- [deeplearning.ai](https://www.deeplearning.ai/courses/) — short courses LLM/RAG/agents
- [fast.ai](https://www.fast.ai) — practical deep learning
- [Hugging Face NLP Course](https://huggingface.co/learn)

### Papers clave
- *Attention Is All You Need* (Transformers)
- *Language Models are Few-Shot Learners* (GPT-3)
- *Training Compute-Optimal LLMs* (Chinchilla)
- *Constitutional AI* (Anthropic)
- *DeepSeek-R1* / *Llama 3 / 4* tech reports

### Comunidades
- [r/LocalLLaMA](https://www.reddit.com/r/LocalLLaMA)
- [Hugging Face Discord](https://huggingface.co/join/discord)
- [LMSYS Arena](https://lmarena.ai) — rankings humanos
- [Artificial Analysis](https://artificialanalysis.ai) — speed/quality/price

### Listas hermanas
- [cheahjs/free-llm-api-resources](https://github.com/cheahjs/free-llm-api-resources) — lista canónica de free APIs (inspiración principal)
- [awesome-llm](https://github.com/Hannibal046/Awesome-LLM)

---

## 🤝 Contribuir

Lee [CONTRIBUTING.md](CONTRIBUTING.md). Resumiendo:

1. Fork → branch → edita con datos **verificados**
2. Solo providers legítimos
3. Incluye límites, URL y fecha de verificación
4. Abre PR

¿Murió un free tier? Abre un issue con fuente.

---

## ⚖️ Licencia y Disclaimer

**Licencia:** [MIT](LICENSE)

**Responsabilidad:** Este repositorio es educativo. El uso de cada servicio es responsabilidad del usuario; respeta siempre los ToS, límites y leyes de tu jurisdicción. No garantizamos que un free tier siga activo mañana.

**Privacidad:** Algunos free tiers (p.ej. Google AI Studio fuera de EU/UK, Mistral Experiment) usan datos para entrenamiento. No envíes secretos ni PII.

---

### 🙏 Agradecimientos

- Comunidad open-source de LLMs
- [cheahjs/free-llm-api-resources](https://github.com/cheahjs/free-llm-api-resources)
- Todos los proveedores que mantienen free tiers generosos

---

<div align="center">

**⭐ Si te sirve, deja una estrella en GitHub ⭐**

Hecho con ❤️ por la comunidad · Actualizado julio 2026

</div>
