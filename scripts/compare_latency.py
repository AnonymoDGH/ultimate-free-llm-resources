#!/usr/bin/env python3
"""Compara latencia de endpoints OpenAI-compatible configurados en .env."""

from __future__ import annotations

import argparse
import os
import statistics
import time

from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.table import Table

load_dotenv()
console = Console()

# name, env, base_url, model
TARGETS = [
    ("Groq 8B", "GROQ_API_KEY", "https://api.groq.com/openai/v1", "llama-3.1-8b-instant"),
    ("Groq 70B", "GROQ_API_KEY", "https://api.groq.com/openai/v1", "llama-3.3-70b-versatile"),
    (
        "OpenRouter free",
        "OPENROUTER_API_KEY",
        "https://openrouter.ai/api/v1",
        "meta-llama/llama-3.2-3b-instruct:free",
    ),
    ("Cerebras", "CEREBRAS_API_KEY", "https://api.cerebras.ai/v1", "llama3.1-8b"),
    ("Ollama", "OLLAMA_API_KEY", "http://localhost:11434/v1", "llama3.2"),
]


def run_once(client: OpenAI, model: str, prompt: str) -> float:
    t0 = time.perf_counter()
    client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=16,
        temperature=0,
    )
    return time.perf_counter() - t0


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare free provider latency")
    parser.add_argument("--prompt", default="Say hello in one short sentence.")
    parser.add_argument("--runs", type=int, default=3, help="Runs per provider (first is warmup)")
    args = parser.parse_args()

    table = Table(title=f"Latency comparison ({args.runs} runs, warmup discarded)")
    table.add_column("Target")
    table.add_column("Model", overflow="fold")
    table.add_column("n", justify="right")
    table.add_column("mean s", justify="right")
    table.add_column("p50 s", justify="right")
    table.add_column("min s", justify="right")
    table.add_column("Status")

    for name, env, base, model in TARGETS:
        key = os.getenv(env)
        if name == "Ollama":
            key = key or "ollama"
        if not key:
            table.add_row(name, model, "-", "-", "-", "-", f"SKIP ({env})")
            continue

        headers = {}
        if "openrouter" in base:
            headers = {
                "HTTP-Referer": "https://github.com/ultimate-free-llm-resources",
                "X-Title": "latency-bench",
            }
        client = OpenAI(api_key=key, base_url=base, default_headers=headers or None)

        times: list[float] = []
        err = None
        for i in range(args.runs):
            try:
                t = run_once(client, model, args.prompt)
                if i > 0:  # discard warmup
                    times.append(t)
            except Exception as exc:  # noqa: BLE001
                err = str(exc)[:60]
                break

        if err or not times:
            table.add_row(name, model, "0", "-", "-", "-", f"FAIL: {err or 'no data'}")
            continue

        times_sorted = sorted(times)
        mean = statistics.mean(times)
        p50 = times_sorted[len(times_sorted) // 2]
        table.add_row(
            name,
            model,
            str(len(times)),
            f"{mean:.3f}",
            f"{p50:.3f}",
            f"{min(times):.3f}",
            "OK",
        )

    console.print(table)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
