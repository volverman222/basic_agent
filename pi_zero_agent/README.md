# Agente para Raspberry Pi Zero W

Versión del agente adaptada a la **Pi Zero W original** (ARMv6, 512 MB de RAM).
Hace lo mismo que el agente de la carpeta principal, pero sin librerías que
haya que compilar en la Pi:

| En el agente normal | Aquí |
|---|---|
| `openai` (depende de `pydantic-core`, en Rust) | `urllib` de la librería estándar |
| `python-dotenv` | `env.py` (lector mínimo de `.env`) |
| `pyyaml` | lector simple de la cabecera de cada `SKILL.md` |
| `rich` | `rich` (Python puro, también disponible con `apt`) |

## Instalación en la Pi

Usa **Raspberry Pi OS Lite (32-bit)**, que es la que soporta la Zero W.

```bash
sudo apt update
sudo apt install -y git python3-rich
git clone https://github.com/volverman222/basic_agent.git
cd basic_agent/pi_zero_agent
nano .env          # escribe: DEEPSEEK_API_KEY=sk-...
python3 agent.py
```

`python3-rich` desde `apt` evita usar `pip`. Si prefieres un entorno virtual:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Notas

- El modelo corre en los servidores de DeepSeek: la Pi solo hace peticiones HTTP,
  así que 512 MB de RAM sobran.
- El arranque tarda unos segundos (importar `rich` es lento en ARMv6).
- Las tools (`bash`, `write_file`, `str_replace`) actúan sobre la Pi y siempre
  piden confirmación `[y/N]`.
- Las skills se buscan en `pi_zero_agent/.agents/skills/`, en `.agents/skills/`
  de la carpeta desde la que lo ejecutes y en `~/.agents/skills/`.
