#!/usr/bin/env python3
"""Estima la capacidad diaria combinando free tiers conocidos (julio 2026).

Los números son orientativos: los proveedores cambian cuotas sin aviso.
No sustituye verificar tu dashboard.
"""

from __future__ import annotations

from dataclasses import dataclass

from rich.console import Console
from rich.table import Table

console = Console()


@dataclass
class Tier:
    name: str
    rpd: int | None  # requests/day (None si se mide en tokens)
    notes: str
    no_card: bool = True


# Estimaciones conservadoras documentadas en el README (jul 2026)
TIERS = [
    Tier("Google AI Studio (Flash)", 1500, "Multimodal, 1M ctx; límites por proyecto"),
    Tier("Groq (70B class)", 1000, "Por modelo; TPM/TPD suelen apretar antes"),
    Tier("Groq (8B instant)", 14400, "Ideal clasificación / pasos de agent"),
    Tier("OpenRouter :free (sin top-up)", 50, "20 RPM; muchos modelos"),
    Tier("OpenRouter :free (con $10 top-up)", 1000, "One-time lifetime top-up"),
    Tier("Cerebras free", None, "~1M tokens/día ≈ cientos–miles de req según prompt"),
    Tier("GitHub Models", 100, "50–150 RPD según tier Copilot"),
    Tier("Cloudflare Workers AI", None, "10K neurons/día (no 1:1 con requests)"),
    Tier("Mistral Experiment", None, "Hasta ~1B tokens/mes (opt-in training)"),
    Tier("Cohere trial", 33, "~1000 req/mes non-commercial"),
    Tier("Ollama local", 10**9, "Ilimitado en tu hardware", no_card=True),
]


def main() -> int:
    table = Table(title="Capacidad free diaria estimada (jul 2026)")
    table.add_column("Proveedor")
    table.add_column("RPD est.", justify="right")
    table.add_column("Sin tarjeta")
    table.add_column("Notas", overflow="fold")

    total = 0
    for t in TIERS:
        rpd_s = f"{t.rpd:,}" if isinstance(t.rpd, int) and t.rpd < 10**8 else (
            "∞ local" if t.rpd and t.rpd >= 10**8 else "tokens/neurons"
        )
        if isinstance(t.rpd, int) and t.rpd < 10**8:
            # No sumamos OpenRouter con top-up + sin top-up a la vez
            if "con $10" not in t.name and "local" not in t.name.lower():
                total += t.rpd
        table.add_row(t.name, rpd_s, "✅" if t.no_card else "❌", t.notes)

    console.print(table)
    console.print(
        f"\n[bold green]Suma conservadora (RPD contables, sin double-count top-up, sin local):[/bold green] "
        f"~{total:,} requests/día"
    )
    console.print(
        "[dim]Stack práctico recomendado: Gemini Flash + Groq + OpenRouter free + Ollama.\n"
        "Con $10 one-time en OpenRouter subes free models a 1.000 RPD.[/dim]"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
