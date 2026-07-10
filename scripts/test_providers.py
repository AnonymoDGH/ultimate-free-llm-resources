#!/usr/bin/env python3
"""Smoke-test de proveedores configurados en .env (OpenAI-compatible)."""

from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.table import Table

load_dotenv()
console = Console()


@dataclass
class Provider:
    name: str
    env_key: str
    base_url: str
    model: str
    extra_headers: Optional[dict] = None


PROVIDERS = [
    Provider(
        "OpenRouter",
        "OPENROUTER_API_KEY",
        "https://openrouter.ai/api/v1",
        "meta-llama/llama-3.3-70b-instruct:free",
        {"HTTP-Referer": "https://github.com/ultimate-free-llm-resources", "X-Title": "free-llm-test"},
    ),
    Provider("Groq", "GROQ_API_KEY", "https://api.groq.com/openai/v1", "llama-3.1-8b-instant"),
    Provider("Cerebras", "CEREBRAS_API_KEY", "https://api.cerebras.ai/v1", "llama3.1-8b"),
    Provider("DeepSeek", "DEEPSEEK_API_KEY", "https://api.deepseek.com", "deepseek-chat"),
    Provider("Mistral", "MISTRAL_API_KEY", "https://api.mistral.ai/v1", "mistral-small-latest"),
    Provider("SambaNova", "SAMBANOVA_API_KEY", "https://api.sambanova.ai/v1", "Meta-Llama-3.3-70B-Instruct"),
    Provider("xAI", "XAI_API_KEY", "https://api.x.ai/v1", "grok-beta"),
    Provider(
        "GitHub Models",
        "GITHUB_TOKEN",
        "https://models.inference.ai.azure.com",
        "gpt-4o-mini",
    ),
    Provider("NVIDIA NIM", "NVIDIA_API_KEY", "https://integrate.api.nvidia.com/v1", "meta/llama-3.1-8b-instruct"),
    Provider("Ollama local", "OLLAMA_API_KEY", "http://localhost:11434/v1", "llama3.2"),
]


def probe(p: Provider) -> tuple[str, str, float]:
    key = os.getenv(p.env_key)
    # Ollama no requiere key real
    if p.name == "Ollama local":
        key = key or "ollama"
    if not key:
        return "SKIP", f"falta {p.env_key}", 0.0

    client = OpenAI(api_key=key, base_url=p.base_url, default_headers=p.extra_headers or {})
    t0 = time.perf_counter()
    try:
        r = client.chat.completions.create(
            model=p.model,
            messages=[{"role": "user", "content": "Reply with exactly: OK"}],
            max_tokens=8,
            temperature=0,
        )
        elapsed = time.perf_counter() - t0
        text = (r.choices[0].message.content or "").strip()[:40]
        return "OK", text, elapsed
    except Exception as exc:  # noqa: BLE001 — queremos mostrar cualquier fallo de API
        elapsed = time.perf_counter() - t0
        msg = str(exc)
        if len(msg) > 80:
            msg = msg[:77] + "..."
        return "FAIL", msg, elapsed


def main() -> int:
    table = Table(title="Smoke test free/trial providers")
    table.add_column("Provider")
    table.add_column("Status")
    table.add_column("Latency (s)", justify="right")
    table.add_column("Detail", overflow="fold")

    any_ok = False
    for p in PROVIDERS:
        status, detail, elapsed = probe(p)
        style = {"OK": "green", "FAIL": "red", "SKIP": "yellow"}.get(status, "")
        table.add_row(p.name, f"[{style}]{status}[/{style}]", f"{elapsed:.2f}" if elapsed else "-", detail)
        if status == "OK":
            any_ok = True

    console.print(table)
    if not any_ok:
        console.print(
            "\n[yellow]Ningún provider respondió OK.[/yellow] "
            "Copia .env.example → .env y añade al menos una API key, "
            "o arranca Ollama local."
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
