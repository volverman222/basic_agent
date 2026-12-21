"""Capa de presentación en la terminal.

No sabe nada de LLMs ni de tools: solo recibe textos y diccionarios
y decide cómo se ven.
"""

import json
from contextlib import contextmanager

from rich.console import Console, Group
from rich.markdown import Markdown
from rich.padding import Padding
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table
from rich.text import Text

ACCENT = "#7aa2f7"   # azul: el agente
USER = "#9ece6a"     # verde: tú
TOOL = "#e0af68"     # amarillo: tools
MUTED = "#565f89"    # gris: detalles

MAX_TOOL_OUTPUT_LINES = 12


class UI:
    def __init__(self):
        self.console = Console()
        self.totals = {}

    # ----------------------------------------------------------- entrada

    def banner(self, skills=()):
        self.console.print()
        self.console.print(Rule(Text(" coding agent ", style=f"bold {ACCENT}"), style=MUTED))
        self.console.print(Padding(Text("escribe 'salir' o pulsa ctrl-d para terminar", style=MUTED), (0, 0, 0, 2)))
        if skills:
            self.console.print(Padding(Text("skills: " + ", ".join(skills), style=MUTED), (0, 0, 0, 2)))

    def ask(self) -> str:
        self.console.print()
        try:
            text = self.console.input(f"[bold {USER}]>[/] ").strip()
        except (EOFError, KeyboardInterrupt):
            self.console.print()
            return ""
        return "" if text.lower() in ("salir", "exit", "quit") else text

    # ------------------------------------------------------------ salida

    def agent(self, text: str):
        self.console.print(
            Padding(
                Group(Text("agent", style=f"bold {ACCENT}"), Padding(Markdown(text.strip()), (1, 0, 0, 0))),
                (1, 2, 0, 2),
            )
        )

    def tool(self, name: str, args: dict, result: str):
        header = Text.assemble((f"{name} ", f"bold {TOOL}"), (self._format_args(args), MUTED))
        self.console.print(
            Padding(
                Panel(Group(header, Rule(style=MUTED), self._format_result(result)), border_style=MUTED, padding=(0, 1)),
                (1, 2, 0, 2),
            )
        )

    @contextmanager
    def working(self):
        with self.console.status(Text("pensando", style=MUTED), spinner="dots", spinner_style=ACCENT):
            yield

    # ------------------------------------------------------------ tokens

    def usage(self, stats: dict):
        for key, value in stats.items():
            self.totals[key] = self.totals.get(key, 0) + (value or 0)
        parts = " · ".join(f"{v:,} {k.replace('_tokens', '')}" for k, v in stats.items() if v)
        self.console.print(Padding(Text(parts, style=MUTED), (1, 0, 0, 2)))

    def summary(self):
        if not self.totals:
            return
        table = Table.grid(padding=(0, 2))
        table.add_column(style=MUTED)
        table.add_column(style=f"bold {ACCENT}", justify="right")
        for key, value in self.totals.items():
            table.add_row(key.replace("_", " "), f"{value:,}")
        self.console.print(Padding(table, (1, 2)))
        self.console.print(Rule(style=MUTED))

    # ----------------------------------------------------------- helpers

    def _format_args(self, args: dict) -> str:
        if len(args) == 1:
            return str(next(iter(args.values())))
        return json.dumps(args)

    def _format_result(self, result: str) -> Text:
        lines = result.strip().splitlines() or ["(sin salida)"]
        shown = lines[:MAX_TOOL_OUTPUT_LINES]
        body = Text("\n".join(shown), style=MUTED)
        hidden = len(lines) - len(shown)
        if hidden > 0:
            body.append(f"\n… {hidden} líneas más", style=f"italic {TOOL}")
        return body


ui = UI()
