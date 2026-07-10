#!/usr/bin/env python3
"""Lista modelos gratuitos (:free o price=0) disponibles en OpenRouter."""

from __future__ import annotations

import json
import sys
from typing import Any

import requests
from rich.console import Console
from rich.table import Table

API = "https://openrouter.ai/api/v1/models"
console = Console()


def is_free(model: dict[str, Any]) -> bool:
    model_id = str(model.get("id", ""))
    if model_id.endswith(":free") or ":free" in model_id:
        return True
    pricing = model.get("pricing") or {}
    try:
        prompt = float(pricing.get("prompt") or 1)
        completion = float(pricing.get("completion") or 1)
    except (TypeError, ValueError):
        return False
    return prompt == 0.0 and completion == 0.0


def main() -> int:
    console.print("[bold]Consultando OpenRouter models…[/bold]")
    try:
        r = requests.get(API, timeout=30)
        r.raise_for_status()
    except requests.RequestException as exc:
        console.print(f"[red]Error de red:[/red] {exc}")
        return 1

    data = r.json().get("data") or []
    free = [m for m in data if is_free(m)]
    free.sort(key=lambda m: (-(m.get("context_length") or 0), m.get("id", "")))

    table = Table(title=f"OpenRouter free models ({len(free)})")
    table.add_column("ID", style="cyan", overflow="fold")
    table.add_column("Context", justify="right")
    table.add_column("Modality", overflow="fold")
    table.add_column("Name", overflow="fold")

    for m in free:
        arch = m.get("architecture") or {}
        modality = arch.get("modality") or arch.get("input_modalities") or "-"
        if isinstance(modality, list):
            modality = "+".join(modality)
        table.add_row(
            m.get("id", "?"),
            str(m.get("context_length") or "-"),
            str(modality),
            (m.get("name") or "")[:60],
        )

    console.print(table)
    console.print(
        "\n[dim]Tip: los free models rotan. Guarda este JSON con --json si quieres snapshot.[/dim]"
    )

    if "--json" in sys.argv:
        out = [
            {
                "id": m.get("id"),
                "name": m.get("name"),
                "context_length": m.get("context_length"),
                "pricing": m.get("pricing"),
            }
            for m in free
        ]
        path = "openrouter_free_models.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)
        console.print(f"[green]Guardado[/green] {path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
