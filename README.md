# 🚀 Ultimate Free LLM API Resources

> **La colección más completa de recursos gratuitos de LLMs** - APIs, modelos, herramientas, servicios y más.

[![License](https://img.sh-badge.vercel.app/badge/license/MIT/green)](LICENSE)
[![Stars](https://img.sh-badge.vercel.app/badge/stars/⭐/yellow)](https://github.com/yourusername/ultimate-free-llm-resources)
[![Contributors](https://img.sh-badge.vercel.app/badge/contributors/🤝/blue)](CONTRIBUTING.md)

> **⚠️ Advertencia:** Por favor, no abuses de estos servicios gratuitos. El uso excesivo puede resultar en la pérdida de acceso para toda la comunidad.

---

## 📋 Tabla de Contenidos

- [🆓 Proveedores de API Gratuitos](#proveedores-de-api-gratuitos)
  - [Proveedores Completamente Gratuitos](#proveedores-completamente-gratuitos)
  - [Proveedores con Créditos de Prueba](#proveedores-con-créditos-de-prueba)
  - [Proveedores Freemium](#proveedores-freemium)
- [🏠 Hosting de Modelos Local](#hosting-de-modelos-local)
- [🤖 Modelos Open Source](#modelos-open-source)
- [🛠️ Herramientas y Frameworks](#herramientas-y-frameworks)
- [🔗 APIs Alternativas y Bridges](#apis-alternativas-y-bridges)
- [📊 Comparativa de Modelos](#comparativa-de-modelos)
- [💻 Scripts de Utilidad](#scripts-de-utilidad)
- [📚 Recursos de Aprendizaje](#recursos-de-aprendizaje)
- [🤝 Contribuir](#contribuir)

---

## 🆓 Proveedores de API Gratuitos

### Proveedores Completamente Gratuitos

<details>
<summary><strong>📌 OpenRouter</strong> <a href="https://openrouter.ai">openrouter.ai</a></summary>

**Límites:**
- 20 requests/minute
- 50 requests/day
- Hasta 1000 requests/day con $10 de recarga

**Modelos Gratuitos:**
- `google/gemma-3-27b-it:free` - 27B parámetros
- `google/gemma-3-12b-it:free` - 12B parámetros
- `google/gemma-3-4b-it:free` - 4B parámetros
- `meta-llama/llama-3.1-405b-instruct:free` - 405B parámetros
- `meta-llama/llama-3.2-3b-instruct:free` - 3B parámetros
- `meta-llama/llama-3.3-70b-instruct:free` - 70B parámetros
- `nousresearch/hermes-3-llama-3.1-405b:free`
- `mistralai/mistral-small-3.1-24b-instruct:free`
- `qwen/qwen-2.5-vl-7b-instruct:free`
- `deepseek/deepseek-r1-0528:free`
- `openai/gpt-oss-120b:free`
- `openai/gpt-oss-20b:free`

**Ejemplo:**
```python
import requests

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": "Bearer YOUR_API_KEY",
        "HTTP-Referer": "https://your-site.com",
    },
    json={
        "model": "google/gemma-3-27b-it:free",
        "messages": [{"role": "user", "content": "Hola!"}]
    }
)
```
</details>

<details>
<summary><strong>📌 Google AI Studio</strong> <a href="https://aistudio.google.com">aistudio.google.com</a></summary>

**Nota:** Los datos se usan para entrenamiento fuera de UK/CH/EEA/EU.

**Límites:**
- 250,000 tokens/minute
- 20 requests/day
- 5 requests/minute

**Modelos:**
| Modelo | Contexto | Límites |
|--------|----------|---------|
| Gemini 3 Flash | 1M+ tokens | 5 req/min, 20 req/día |
| Gemini 2.5 Flash | 1M+ tokens | 5 req/min, 20 req/día |
| Gemma 3 27B | 128K tokens | 30 req/min, 14,400 req/día |
| Gemma 3 12B | 128K tokens | 30 req/min, 14,400 req/día |
| Gemma 3 4B | 128K tokens | 30 req/min, 14,400 req/día |

**Ejemplo:**
```python
import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel('gemini-2.5-flash')
response = model.generate_content("Hola!")
```
</details>

<details>
<summary><strong>📌 HuggingFace Inference</strong> <a href="https://huggingface.co/docs/api-inference">docs</a></summary>

**Límites:**
- Modelos < 10GB: serverless
- Créditos: $0.10/mes

**Modelos Disponibles:**
- Mistral, Llama, Qwen, Phi, Gemma
- Modelos de visión multimodal
- Modelos de audio (TTS/STT)

**Ejemplo:**
```python
from huggingface_hub import InferenceClient

client = InferenceClient(model="meta-llama/Llama-3.2-3B-Instruct")
response = client.chat.completions.create(
    messages=[{"role": "user", "content": "Hola!"}]
)
```
</details>

<details>
<summary><strong>📌 Groq</strong> <a href="https://groq.com">groq.com</a></summary>

**Características:**
- Inferencia ultra-rápida (LPUs)
- OpenAI-compatible API

**Modelos:**
- Llama 3.1 70B, 8B
- Mixtral 8x7B, 8x22B
- Gemma 2 9B, 27B
- Whisper Large v3 (STT)

**Ejemplo:**
```python
from groq import Groq

client = Groq(api_key="YOUR_API_KEY")
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Hola!"}]
)
```
</details>

<details>
<summary><strong>📌 Together AI</strong> <a href="https://together.ai">together.ai</a></summary>

**Límites:**
- $25 en créditos gratuitos
- 1M tokens de cómputo gratuito

**Modelos:**
- Mixtral 8x7B, 8x22B
- Llama 2, Llama 3
- RedPajama
</details>

<details>
<summary><strong>📌 Cerebras</strong> <a href="https://cloud.cerebras.ai">cloud.cerebras.ai</a></summary>

**Límites:**
- 30 requests/minute
- 1M tokens/hour
- 14,400 requests/day

**Modelos:**
- gpt-oss-120b
- Qwen 3 235B A22B Instruct
- Llama 3.3 70B
- Qwen 3 32B
- Llama 3.1 8B
</details>

<details>
<summary><strong>📌 DeepSeek</strong> <a href="https://platform.deepseek.com">platform.deepseek.com</a></summary>

**Límites:**
- Plan gratuito disponible
- $5 en créditos nuevos usuarios

**Modelos:**
- DeepSeek V3
- DeepSeek R1 (Reasoning)
- DeepSeek Coder V2
</details>

<details>
<summary><strong>📌 Novita AI</strong> <a href="https://novita.ai">novita.ai</a></summary>

**Límites:**
- $0.5 en créditos gratuitos
- Modelos open-source

**Modelos:**
- Llama 3.1, 3.2, 3.3
- Qwen 2.5
- Mistral
</details>

<details>
<summary><strong>📌 Hyperbolic</strong> <a href="https://hyperbolic.xyz">hyperbolic.xyz</a></summary>

**Límites:**
- $2 en créditos gratuitos
- GPUs baratas

**Modelos:**
- Llama 3.1
- Mixtral
- Qwen 2.5
</details>

<details>
<summary><strong>📌 Nebius AI</strong> <a href="https://nebius.ai">nebius.ai</a></summary>

**Límites:**
- $30 en créditos gratuitos (máximo de todos)
- GPUs H100/A100 disponibles

**Modelos:**
- Llama 3.1
- Mistral
- Qwen 2.5
</details>

<details>
<summary><strong>📌 Replicate</strong> <a href="https://replicate.com">replicate.com</a></summary>

**Límites:**
- $5 en créditos gratuitos
- Miles de modelos de la comunidad

**Categorías:**
- LLMs (Llama, Mistral, etc.)
- Visión computacional
- Audio
- Video
</details>

<details>
<summary><strong>📌 Fal.ai</strong> <a href="https://fal.ai">fal.ai</a></summary>

**Límites:**
- $5 en créditos gratuitos
- Inferencia rápida con GPU

**Modelos:**
- Llama 3.1
- SDXL, Flux
- Whisper
</details>

<details>
<summary><strong>📌 Fireworks AI</strong> <a href="https://fireworks.ai">fireworks.ai</a></summary>

**Límites:**
- $1/mes en créditos
- Velocidad extrema

**Modelos:**
- Llama 3.1, 3.2
- Mixtral
- Firefunction v2
</details>

<details>
<summary><strong>📌 Baseten</strong> <a href="https://baseten.co">baseten.co</a></summary>

**Límites:**
- $10 en créditos gratuitos
- Hosting de modelos personalizados

**Modelos:**
- Llama 2, 3
- Mistral
- Modelos personalizados
</details>

<details>
<summary><strong>📌 Modal</strong> <a href="https://modal.com">modal.com</a></summary>

**Límites:**
- $30 en créditos gratuitos
- Servless GPU compute

**Uso:**
- Hosting de modelos
- Jobs de procesamiento
- APIs personalizadas
</details>

<details>
<summary><strong>📌 Cloudflare Workers AI</strong> <a href="https://developers.cloudflare.com/workers-ai">docs</a></summary>

**Límites:**
- $5/mes en plan free
- Edge computing global

**Modelos:**
- Llama 2, 3
- Mistral
- Gemma
- Modelos de visión
</details>

<details>
<summary><strong>📌 Azure AI (Free Tier)</strong> <a href="https://azure.microsoft.com/free">azure.microsoft.com</a></summary>

**Límites:**
- $200 en créditos por 30 días
- Uso de servicios AI gratuitos tras 30 días

**Modelos:**
- GPT-4o mini
- GPT-3.5 Turbo
- Embeddings
</details>

<details>
<summary><strong>📌 Anthropic Claude (Free Tier)</strong> <a href="https://console.anthropic.com">console.anthropic.com</a></summary>

**Límites:**
- $5 en créditos gratuitos
- Claude 3 Haiku y 3.5 Sonnet

**Modelos:**
- Claude 3.5 Sonnet
- Claude 3.5 Haiku
- Claude 3 Opus
</details>

<details>
<summary><strong>📌 Cohere</strong> <a href="https://cohere.com">cohere.com</a></summary>

**Límites:**
- Plan gratuito con límites
- API key gratuita

**Modelos:**
- Command R
- Command R+
- Aya (multilingüe)
- Embeddings
</details>

<details>
<summary><strong>📌 AI21 Labs</strong> <a href="https://www.ai21.com">ai21.com</a></summary>

**Límites:**
- Plan gratuito disponible
- Créditos para pruebas

**Modelos:**
- Jamba 1.5
- Jamba 1.5 Mini
- Jurassic-2
</details>

<details>
<summary><strong>📌 Perplexity API</strong> <a href="https://perplexity.ai">perplexity.ai</a></summary>

**Límites:**
- $5 en créditos gratuitos
- Web search integrado

**Modelos:**
- sonar-small-online
- sonar-medium-online
- llama-3.1-sonar-small-128k-online
</details>

<details>
<summary><strong>📌 Lepton AI</strong> <a href="https://lepton.ai">lepton.ai</a></summary>

**Límites:**
- Créditos gratuitos disponibles
- Hosting rápido

**Modelos:**
- Llama 3.1
- Mixtral
- Mistral
</details>

<details>
<summary><strong>📌 Mnemonic AI</strong> <a href="https://mnemonic.ai">mnemonic.ai</a></summary>

**Límites:**
- Plan gratuito con límites
- Modelos de código

**Modelos:**
- Codestral
- Qwen Coder
- CodeLlama
</details>

<details>
<summary><strong>📌 ModelScope (Alibaba)</strong> <a href="https://modelscope.cn">modelscope.cn</a></summary>

**Límites:**
- Plan gratuito para China
- Modelos chinos

**Modelos:**
- Qwen
- Yi
- Baichuan
</details>

<details>
<summary><strong>📌 Ollama (Local)</strong> <a href="https://ollama.com">ollama.com</a></summary>

**Características:**
- 100% gratis (local)
- Cientos de modelos
- API simple

**Modelos:**
- Llama 3.1, 3.2, 3.3
- Mistral
- Qwen
- DeepSeek
- Gemma
- Phi
- Y cientos más

**Ejemplo:**
```bash
# Instalar
curl -fsSL https://ollama.com/install.sh | sh

# Descargar modelo
ollama pull llama3.3

# Usar API
ollama run llama3.3 "Hola!"
```
</details>

<details>
<summary><strong>📌 LM Studio (Local)</strong> <a href="https://lmstudio.ai">lmstudio.ai</a></summary>

**Características:**
- 100% gratis (local)
- Interfaz gráfica
- API local

**Modelos:**
- HuggingFace integration
- GGUF, GGML formatos
</details>

<details>
<summary><strong>📌 Jan (Local)</strong> <a href="https://jan.ai">jan.ai</a></summary>

**Características:**
- Open source
- Local-first
- Multi-plataforma

**Modelos:**
- Soporta GGUF
- Extensible
</details>

<details>
<summary><strong>📌 GPT4Free</strong> <a href="https://github.com/xtekky/gpt4free">github.com</a></summary>

**Características:**
- Open source (GPL)
- Múltiples proveedores
- OpenAI-compatible API

**Nota:** Incluye reverse engineering de algunos servicios.
</details>

<details>
<summary><strong>📌 KoboldAI (Local)</strong> <a href="https://koboldai.org">koboldai.org</a></summary>

**Características:**
- Open source
- Storywriting focus
- Local execution

**Modelos:**
- Pygmalion
- MythoMax
- Modelo personalizados
</details>

<details>
<summary><strong>📌 Text Generation WebUI</strong> <a href="https://github.com/oobabooga/text-generation-webui">github.com</a></summary>

**Características:**
- Open source
- Extensivo plugin system
- Soporta múltiples formatos

**Modelos:**
- GGUF, GGML
- ExLlamaV2
- GPTQ, AWQ
</details>

<details>
<summary><strong>📌 vLLM</strong> <a href="https://vllm.readthedocs.io">docs</a></summary>

**Características:**
- High throughput
- PagedAttention
- OpenAI-compatible

**Ejemplo:**
```bash
pip install vllm
python -m vllm.entrypoints.openai.api_server --model meta-llama/Llama-3.1-8B-Instruct
```
</details>

<details>
<summary><strong>📌 TensorRT-LLM</strong> <a href="https://nvidia.github.io/TensorRT-LLM">docs</a></summary>

**Características:**
- NVIDIA optimized
- Maximum performance
- FP8, INT8 quantization

**Hardware:** NVIDIA GPUs (A100, H100, RTX)
</details>

<details>
<summary><strong>📌 LocalAI</strong> <a href="https://localai.io">localai.io</a></summary>

**Características:**
- Drop-in OpenAI replacement
- Docker ready
- Multiple backends

**Modelos:**
- GGUF
- GPTQ
- Stable Diffusion
</details>

<details>
<summary><strong>📌 FastChat</strong> <a href="https://github.com/lm-sys/FastChat">github.com</a></summary>

**Características:**
- OpenAI-compatible
- Vicuna training
- LMSYS arena

**Modelos:**
- Vicuna
- T5
- Custom models
</details>

<details>
<summary><strong>📌 Petals</strong> <a href="https://petals.dev">petals.dev</a></summary>

**Características:**
- Distributed inference
- Run 70B+ models on consumer hardware
- Swarm computing

**Modelos:**
- BLOOM 176B
- Llama 2 70B
</details>

<details>
<summary><strong>📌 Predibase</strong> <a href="https://predibase.com">predibase.com</a></summary>

**Límites:**
- $20 en créditos gratuitos
- Fine-tuning de modelos

**Modelos:**
- Llama 3
- Mistral
- Modelos fine-tuned personalizados
</details>

<details>
<summary><strong>📌 Anyscale</strong> <a href="https://anyscale.com">anyscale.com</a></summary>

**Límites:**
- Créditos gratuitos para pruebas
- OpenAI-compatible

**Modelos:**
- Llama 3
- Mixtral
- Qwen
</details>

<details>
<summary><strong>📌 GooseAI</strong> <a href="https://goose.ai">goose.ai</a></summary>

**Límites:**
- Plan gratuito disponible
- OpenAI-compatible

**Modelos:**
- GPT-NeoX
- Fairseq
</details>

<details>
<summary><strong>📌 Nomic AI</strong> <a href="https://nomic.ai">nomic.ai</a></summary>

**Límites:**
- Plan gratuito disponible
- Embeddings y LLMs

**Modelos:**
- Nomic GPT4All
- Nomic Embed
</details>

<details>
<summary><strong>📌 Voyage AI</strong> <a href="https://voyageai.com">voyageai.com</a></summary>

**Límites:**
- $200M en tokens gratuitos
- Embeddings de alta calidad

**Modelos:**
- voyage-3
- voyage-3-lite
</details>

<details>
<summary><strong>📌 Pinecone Serverless</strong> <a href="https://pinecone.io">pinecone.io</a></summary>

**Límites:**
- Serverless free tier
- Vector database con embedding

**Uso:**
- RAG
- Semantic search
</details>

<details>
<summary><strong>📌 ChromaDB</strong> <a href="https://www.trychroma.com">trychroma.com</a></summary>

**Características:**
- 100% gratis (open source)
- Local o cloud
- Vector database

**Ejemplo:**
```python
import chromadb

client = chromadb.Client()
collection = client.create_collection("docs")
```
</details>

<details>
<summary><strong>📌 Weaviate Cloud</strong> <a href="https://weaviate.io">weaviate.io</a></summary>

**Límites:**
- Free tier para sandbox
- Vector database con módulos

**Módulos:**
- OpenAI embeddings
- Cohere embeddings
- Multi2Vec
</details>

<details>
<summary><strong>📌 Qdrant Cloud</strong> <a href="https://qdrant.io">qdrant.io</a></summary>

**Límites:**
- 1GB gratuito
- High performance vector DB

**Ejemplo:**
```python
from qdrant_client import QdrantClient

client = QdrantClient(url="https://xyz-example.qdrant.io")
```
</details>

<details>
<summary><strong>📌 Milvus Cloud</strong> <a href="https://zilliz.com">zilliz.com</a></summary>

**Límites:**
- Free tier disponible
- Enterprise vector DB

**Características:**
- GPU acceleration
- Multi-tenancy
</details>

<details>
<summary><strong>📌 LanceDB</strong> <a href="https://lancedb.com">lancedb.com</a></summary>

**Características:**
- 100% gratis (open source)
- Serverless
- Lance format

**Ejemplo:**
```python
import lancedb

db = lancedb.connect("./my_lancedb")
```
</details>

<details>
<summary><strong>📌 LangChain</strong> <a href="https://langchain.com">langchain.com</a></summary>

**Características:**
- Open source framework
- Multi-provider support
- Agentic workflows

**Ejemplo:**
```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")
```
</details>

<details>
<summary><strong>📌 LlamaIndex</strong> <a href="https://llamaindex.ai">llamaindex.ai</a></summary>

**Características:**
- Data framework para LLMs
- RAG ready
- Data connectors

**Ejemplo:**
```python
from llama_index import VectorStoreIndex

index = VectorStoreIndex.from_documents(documents)
```
</details>

<details>
<summary><strong>📌 AutoGPT</strong> <a href="https://github.com/Significant-Gravitas/AutoGPT">github.com</a></summary>

**Características:**
- Autonomous agent
- Multi-step tasks
- Tool use

**Uso:**
- Task automation
- Research
</details>

<details>
<summary><strong>📌 CrewAI</strong> <a href="https://crewai.com">crewai.com</a></summary>

**Características:**
- Multi-agent framework
- Role-based agents
- Collaborative tasks

**Ejemplo:**
```python
from crewai import Agent, Task, Crew

agent = Agent(role="Researcher", goal="Research topic")
```
</details>

<details>
<summary><strong>📌 OpenAI Swarm</strong> <a href="https://github.com/openai/swarm">github.com</a></summary>

**Características:**
- Lightweight multi-agent orchestration
- Educational framework
- Minimal dependencies

**Ejemplo:**
```python
from swarm import Agent

agent = Agent(name="Assistant", instructions="You are helpful")
```
</details>

<details>
<summary><strong>📌 Semantic Kernel</strong> <a href="https://learn.microsoft.com/semantic-kernel">docs</a></summary>

**Características:**
- Microsoft framework
- Multi-language support
- Enterprise ready

**Lenguajes:**
- Python
- C#
- Java
</details>

<details>
<summary><strong>📌 Haystack by deepset</strong> <a href="https://haystack.deepset.ai">haystack.deepset.ai</a></summary>

**Características:**
- Open source NLP framework
- RAG pipelines
- LLM integration

**Uso:**
- Question answering
- Document search
</details>

<details>
<summary><strong>📌 DSPy</strong> <a href="https://dspy.ai">dspy.ai</a></summary>

**Características:**
- Programmatic prompting
- Compiler for LLM programs
- Optimizations

**Ejemplo:**
```python
import dspy

class RAG(dspy.Module):
    def forward(self, query):
        context = dspy.Retrieve(k=5)(query)
        return dspy.ChainOfThought(context=context)(query)
```
</details>

<details>
<summary><strong>📌 Outlines</strong> <a href="https://outlines.dev">outlines.dev</a></summary>

**Características:**
- Structured generation
- Type-safe LLM outputs
- Regex, JSON, Pydantic

**Ejemplo:**
```python
import outlines

model = outlines.models.transformers("meta-llama/Llama-3.1-8B-Instruct")
generator = outlines.generate.json(model, MySchema)
```
</details>

<details>
<summary><strong>📌 Instructor</strong> <a href="https://python.useinstructor.com">python.useinstructor.com</a></summary>

**Características:**
- Structured outputs from LLMs
- Pydantic integration
- OpenAI-compatible

**Ejemplo:**
```python
from openai import OpenAI
from pydantic import BaseModel
import instructor

client = instructor.from_openai(OpenAI())
```
</details>

<details>
<summary><strong>📌 Guidance</strong> <a href="https://github.com/guidance-ai/guidance">github.com</a></summary>

**Características:**
- Control token-by-token
- Multi-LLM support
- Efficient generation

**Ejemplo:**
```python
import guidance

program = guidance('''
{{#system}}You are helpful.{{/system}}
{{#user}}Hello!{{/user}}
{{#assistant}}{{gen "response"}}{{/assistant}}
''')
```
</details>

<details>
<summary><strong>📌 LMQL</strong> <a href="https://lmql.ai">lmql.ai</a></summary>

**Características:**
- SQL-like LLM programming
- Constraint-based generation
- Interleaved generation

**Ejemplo:**
```python
import lmql

@lmql.query
def generate():
    '''lmql
    "Hello, my name is" [NAME] where len(TOKENS(NAME)) < 10
    '''
```
</details>

<details>
<summary><strong>📌 Text-grad</strong> <a href="https://github.com/microsoft/TextGrad">github.com</a></summary>

**Características:**
- Microsoft framework
- Gradient-based optimization for LLMs
- Automatic differentiation

**Uso:**
- Prompt optimization
- Chain optimization
</details>

<details>
<summary><strong>📌 ChainForge</strong> <a href="https://chainforge.ai">chainforge.ai</a></summary>

**Características:**
- Visual prompt engineering
- A/B testing
- Multi-provider comparison

**Uso:**
- Prompt testing
- Model comparison
</details>

<details>
<summary><strong>📌 Promptfoo</strong> <a href="https://promptfoo.dev">promptfoo.dev</a></summary>

**Características:**
- LLM evaluation framework
- Test prompts systematically
- CI/CD integration

**Ejemplo:**
```bash
npx promptfoo eval
```
</details>

<details>
<summary><strong>📌 Ragas</strong> <a href="https://ragas.io">ragas.io</a></summary>

**Características:**
- RAG evaluation framework
- Metrics: faithfulness, relevancy
- Synthesize test data

**Ejemplo:**
```python
from ragas import evaluate
result = evaluate(dataset)
```
</details>

<details>
<summary><strong>📌 TruLens</strong> <a href="https://www.trulens.org">trulens.org</a></summary>

**Características:**
- LLM application evaluation
- Traceability
- Feedback functions

**Ejemplo:**
```python
from trulens.apps.custom import TruCustomApp
```
</details>

<details>
<summary><strong>📌 DeepEval</strong> <a href="https://deepeval.ai">deepeval.ai</a></summary>

**Características:**
- LLM testing framework
- Unit testing for prompts
- Integration with CI/CD

**Ejemplo:**
```python
from deepeval import assert_test
from deepeval.test_case import LLMTestCase
```
</details>

<details>
<summary><strong>📌 Llama 3</strong> <a href="https://llama.meta.com/llama-3">meta.com</a></summary>

**Modelos:**
- Llama 3.1 (8B, 70B, 405B)
- Llama 3.2 (1B, 3B, 11B, 90B)
- Llama 3.3 (70B optimizado)

**Características:**
- 128K - 1M contexto
- Multilingual
- Coding optimized (Llama 3.3)
</details>

<details>
<summary><strong>📌 Gemma 3</strong> <a href="https://ai.google.dev/gemma">google.com</a></summary>

**Modelos:**
- Gemma 3 (27B, 12B, 4B, 1B)
- Gemma 3 N (multimodal)

**Características:**
- 128K contexto
- Multilingual
- Vision + Text
</details>

<details>
<summary><strong>📌 Qwen 2.5 / 3</strong> <a href="https://huggingface.co/collections/Qwen/qwen25-66681cbb5509d9f4b96d972">huggingface.co</a></summary>

**Modelos:**
- Qwen 2.5 (0.5B - 72B)
- Qwen 3 (32B, 235B, etc.)
- Qwen Coder (programación)
- Qwen VL (visión)

**Características:**
- 128K contexto
- Chinese/English optimization
- Coding excellence
</details>

<details>
<summary><strong>📌 DeepSeek V3 / R1</strong> <a href="https://github.com/deepseek-ai">github.com</a></summary>

**Modelos:**
- DeepSeek V3 (685B MoE)
- DeepSeek R1 (reasoning)
- DeepSeek Coder V2

**Características:**
- State-of-the-art performance
- Reasoning chain-of-thought
- Coding excellence
</details>

<details>
<summary><strong>📌 Mistral</strong> <a href="https://mistral.ai">mistral.ai</a></summary>

**Modelos:**
- Mistral Small 3.1 (24B)
- Mistral Large 24B
- Mistral 7B
- Mixtral 8x7B, 8x22B

**Características:**
- Efficient design
- Multilingual
- Coding optimized
</details>

<details>
<summary><strong>📌 Phi-4</strong> <a href="https://huggingface.co/microsoft">huggingface.co</a></summary>

**Modelos:**
- Phi-4 (14B)
- Phi-4 Mini (3.8B)
- Phi-3.5 (MoE)

**Características:**
- Small but powerful
- Microsoft research
- Reasoning excellence
</details>

<details>
<summary><strong>📌 Stable LM</strong> <a href="https://stability.ai">stability.ai</a></summary>

**Modelos:**
- Stable LM 2 12B
- Stable LM Zephyr 3B

**Características:**
- Stability AI
- Open source
</details>

<details>
<summary><strong>📌 Yi Series</strong> <a href="https://huggingface.co/01-ai">huggingface.co</a></summary>

**Modelos:**
- Yi-1.5 (6B, 9B, 34B)
- Yi-Large
- Yi-Coder

**Características:**
- 01-AI (China)
- Bilingual (CN/EN)
</details>

<details>
<summary><strong>📌 Baichuan</strong> <a href="https://www.baichuan-ai.com">baichuan-ai.com</a></summary>

**Modelos:**
- Baichuan 2 (7B, 13B)
- Baichuan-NL

**Características:**
- Chinese optimization
- Open source
</details>

<details>
<summary><strong>📌 InternLM</strong> <a href="https://github.com/InternLM">github.com</a></summary>

**Modelos:**
- InternLM 2 (7B, 20B)
- InternLM 2.5

**Características:**
- Shanghai AI Lab
- Long context
</details>

<details>
<summary><strong>📌 SOLAR 10.7B</strong> <a href="https://huggingface.co/upstage">huggingface.co</a></summary>

**Características:**
- Upstage (Korea)
- Efficient scaling
- DPO optimized
</details>

<details>
<summary><strong>📌 FALCON</strong> <a href="https://huggingface.co/tiiuae">huggingface.co</a></summary>

**Modelos:**
- Falcon 2 11B
- Falcon 180B

**Características:**
- TII (UAE)
- Open source
</details>

<details>
<summary><strong>📌 MPT Series</strong> <a href="https://huggingface.co/mosaicml">huggingface.co</a></summary>

**Modelos:**
- MPT-7B
- MPT-30B

**Características:**
- MosaicML (Databricks)
- Open source
</details>

<details>
<summary><strong>📌 BLOOM</strong> <a href="https://huggingface.co/bigscience">huggingface.co</a></summary>

**Modelos:**
- BLOOM 176B
- BLOOMZ

**Características:**
- BigScience
- Multilingual
</details>

<details>
<summary><strong>📌 GLM-4 / GLM-4.5</strong> <a href="https://open.bigmodel.cn">open.bigmodel.cn</a></summary>

**Modelos:**
- GLM-4 (9B)
- GLM-4-Air
- GLM-4.5

**Características:**
- Zhipu AI (China)
- Function calling
</details>

<details>
<summary><strong>📌 CodeLlama</strong> <a href="https://huggingface.co/collections/meta-llama/code-llama-65f5174476431d7a56e2a7f6">huggingface.co</a></summary>

**Modelos:**
- CodeLlama 34B, 13B, 7B
- Python specialist

**Características:**
- Coding optimized
- Meta
</details>

<details>
<summary><strong>📌 StarCoder2</strong> <a href="https://huggingface.co/bigcode">huggingface.co</a></summary>

**Modelos:**
- StarCoder2 15B, 7B, 3B

**Características:**
- BigCode
- Coding
- Multi-language
</details>

<details>
<summary><strong>📌 GPT4All</strong> <a href="https://gpt4all.io">gpt4all.io</a></summary>

**Características:**
- Local LLMs
- Cross-platform
- Simple install

**Modelos:**
- Llama, Mistral, etc.
- GGUF format
</details>

<details>
<summary><strong>📌 CTranslate2</strong> <a href="https://opennmt.net/CTranslate2">opennmt.net</a></summary>

**Características:**
- Fast inference
- CPU/GPU support
- Open source

**Ejemplo:**
```python
import ctranslate2

generator = ctranslate2.Generator("model/", device="cpu")
```
</details>

<details>
<summary><strong>📌 llama.cpp</strong> <a href="https://github.com/ggerganov/llama.cpp">github.com</a></summary>

**Características:**
- C++ implementation
- CPU inference
- GGUF format

**Ejemplo:**
```bash
./main -m model.gguf -p "Hello"
```
</details>

<details>
<summary><strong>📌 ExLlamaV2</strong> <a href="https://github.com/turboderp/exllamav2">github.com</a></summary>

**Características:**
- GPU-only inference
- Maximum speed
- Flash Attention

**Requisito:** NVIDIA GPU
</details>

<details>
<summary><strong>📌 AWQ (Activation-aware Weight Quantization)</strong> <a href="https://github.com/casper-hansen/AutoAWQ">github.com</a></summary>

**Características:**
- 4-bit quantization
- Minimal quality loss
- Fast inference

**Ejemplo:**
```python
from awq import AutoAWQForCausalLM

model = AutoAWQForCausalLM.from_quantized("model")
```
</details>

<details>
<summary><strong>📌 GPTQ</strong> <a href="https://github.com/qwopqwop200/GPTQ-for-LLaMa">github.com</a></summary>

**Características:**
- 4-bit quantization
- GPU optimized
</details>

<details>
<summary><strong>📌 Bitsandbytes</strong> <a href="https://github.com/TimDettmers/bitsandbytes">github.com</a></summary>

**Características:**
- 8-bit optimizer
- 8-bit quantization
- HuggingFace integration

**Ejemplo:**
```python
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

config = BitsAndBytesConfig(load_in_8bit=True)
model = AutoModelForCausalLM.from_pretrained("model", quantization_config=config)
```
</details>

<details>
<summary><strong>📌 AutoGPTQ</strong> <a href="https://github.com/AutoGPTQ/AutoGPTQ">github.com</a></summary>

**Características:**
- Easy GPTQ usage
- HuggingFace integration
- Multiple backends
</details>

<details>
<summary><strong>📌 QuIP#</strong> <a href="https://github.com/Cornell-RelaxML/quip-sharp">github.com</a></summary>

**Características:**
- 3-4 bit quantization
- Near-original quality
</details>

<details>
<summary><strong>📌 LLM.int8()</strong> <a href="https://huggingface.co/blog/8bit">blog</a></summary>

**Características:**
- 8-bit inference
- Outlier handling
</details>

<details>
<summary><strong>📌 Pruned models</strong> <a href="https://arxiv.org/abs/2310.06694">paper</a></summary>

**Características:**
- Sparse models
- Faster inference
</details>

<details>
<summary><strong>📌 Speculative decoding</strong> <a href="https://arxiv.org/abs/2211.17192">paper</a></summary>

**Características:**
- Draft model + verify
- 2-3x speedup

**Implementaciones:**
- vLLM
- TensorRT-LLM
- llama.cpp
</details>

---

## 📊 Comparativa de Modelos

### Benchmark Comparisons (MMLU, HumanEval, etc.)

| Modelo | Parámetros | MMLU | HumanEval | Contexto | Tipo |
|--------|-----------|------|-----------|----------|------|
| DeepSeek R1 | - | ~88% | ~92% | 64K | Reasoning |
| GPT-4o | - | ~87% | ~90% | 128K | Prop |
| Claude 3.5 Sonnet | - | ~88% | ~92% | 200K | Prop |
| Llama 3.3 70B | 70B | ~82% | ~81% | 128K | Open |
| Llama 3.1 405B | 405B | ~88% | ~89% | 128K | Open |
| Qwen 2.5 72B | 72B | ~86% | ~84% | 128K | Open |
| Gemma 3 27B | 27B | ~80% | ~77% | 128K | Open |
| Mistral Large 24B | 24B | ~81% | ~78% | 128K | Open |
| Phi-4 | 14B | ~79% | ~82% | 128K | Open |

### Por categoría

#### 🏆 Mejores para Código
1. **DeepSeek Coder V2** - State-of-the-art
2. **Claude 3.5 Sonnet** - Excelente para código
3. **GPT-4o** - Muy bueno
4. **Qwen Coder** - Mejor open-source
5. **StarCoder2** - Open source

#### 🏆 Mejores para Razonamiento
1. **DeepSeek R1** - Open-source reasoning champion
2. **Claude 3.5 Sonnet** - Propietario top
3. **GPT-4o** - Propietario top
4. **Phi-4** - Pequeño pero potente
5. **Llama 3.3 70B** - Mejor razonamiento open-source grande

#### 🏆 Mejores para Chat General
1. **Claude 3.5 Sonnet** - Natural conversations
2. **GPT-4o** - Versátil
3. **Llama 3.3 70B** - Open-source top
4. **Mistral Large** - Buen balance
5. **Qwen 2.5 72B** - Multilingual

#### 🏆 Mejores Eficiencia (small models)
1. **Phi-4 Mini** (3.8B) - Pequeño pero potente
2. **Llama 3.2 1B/3B** - Eficientes
3. **Gemma 3 4B/1B** - Google efficiency
4. **Qwen 2.5 0.5B - 7B** - Full range
5. **MiniCPM** - Tiny but useful

#### 🏆 Mejores Multimodal
1. **GPT-4V** - Vision + text
2. **Claude 3.5 Sonnet** - Vision
3. **Gemini Pro Vision** - Google vision
4. **Qwen 2.5 VL** - Open-source vision
5. **Llama 3.2 Vision** - Meta vision

#### 🏆 Mejores para Producción (latencia, coste)
1. **Llama 3.3 70B** - Mejor balance
2. **Mistral 7B** - Rápido y barato
3. **Gemma 3 4B** - Google efficiency
4. **Qwen 2.5 7B** - Good speed
5. **Phi-4** - Small but powerful

---

## 💻 Scripts de Utilidad

Ver el directorio `scripts/` para:
- `fetch_all_models.py` - Obtiene modelos de todas las APIs
- `compare_models.py` - Compara modelos en benchmarks
- `test_latency.py` - Mide latencia de APIs
- `generate_benchmark.py` - Genera benchmark personalizado
- `monitor_usage.py` - Monitorea uso de APIs
- `export_report.py` - Exporta reportes en varios formatos

---

## 📚 Recursos de Aprendizaje

### Documentación Oficial
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Anthropic Claude Docs](https://docs.anthropic.com)
- [HuggingFace Transformers](https://huggingface.co/docs/transformers)
- [LangChain Docs](https://python.langchain.com)
- [LlamaIndex Docs](https://docs.llamaindex.ai)

### Cursos
- [ deeplearning.ai LLM courses](https://www.deeplearning.ai/courses/)
- [Coursera AI courses](https://www.coursera.org/browse/arts-and-humanities/artificial-intelligence)
- [Udemy LLM courses](https://www.udemy.com/topic/machine-learning/llm/)

### Papers Importantes
- "Attention Is All You Need" (Transformer)
- "Language Models are Few-Shot Learners" (GPT-3)
- "Constitutional AI" (Anthropic)
- "Training Compute-Optimal Large Language Models" (Chinchilla)

### Comunidades
- [r/LocalLLaMA](https://reddit.com/r/LocalLLaMA)
- [HuggingFace Discord](https://discord.gg/huggingface)
- [LangChain Discord](https://discord.gg/langchain)
- [GitHub Discussions](https://github.com/topics/llm)

---

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Por favor lee [CONTRIBUTING.md](CONTRIBUTING.md) para detalles.

### Cómo contribuir:
1. Fork el repo
2. Crea una branch (`git checkout -b feature/nueva-feature`)
3. Commit tus cambios (`git commit -m 'Add nueva feature'`)
4. Push a la branch (`git push origin feature/nueva-feature`)
5. Abre un Pull Request

---

## ⚖️ Licencia

Este proyecto está bajo la licencia MIT - ver [LICENSE](LICENSE) para más detalles.

---

## 🙏 Agradecimientos

- A todos los proveedores de APIs gratuitas
- A la comunidad open-source de LLMs
- A [cheahjs/free-llm-api-resources](https://github.com/cheahjs/free-llm-api-resources) por la inspiración

---

## 📄 Nota de Responsabilidad

Este repositorio es solo para fines educativos y de investigación. El uso de cualquier servicio mencionado es responsabilidad del usuario. Siempre respete los términos de servicio de cada proveedor.

---

## 🔗 Enlaces Útiles

- [🌐 Sitio Web](https://yourusername.github.io/ultimate-free-llm-resources)
- [📖 Documentación](https://yourusername.github.io/ultimate-free-llm-resources/docs)
- [🐛 Reportar Issues](https://github.com/yourusername/ultimate-free-llm-resources/issues)
- [💬 Discusiones](https://github.com/yourusername/ultimate-free-llm-resources/discussions)

---

<div align="center">

**⭐ Si te gusta este proyecto, dale una estrella en GitHub! ⭐**

Made with ❤️ by the community

</div>
