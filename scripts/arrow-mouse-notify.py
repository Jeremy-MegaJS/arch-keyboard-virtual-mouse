#!/usr/bin/env python3
"""
Muestra una notificación OSD cuando el controlador de mouse virtual cambia
de estado. Acepta un argumento posicional:

  startup_no_mouse    — arrancó sin mouse externo
  mouse_disconnected  — se desconectó el mouse
  mouse_connected     — se conectó un mouse externo

La notificación se desvanece sola. Si el usuario hace clic en "Leer más",
se abre el archivo de instrucciones con xdg-open.
"""

import os
import subprocess
import sys

# Ruta al archivo de instrucciones detalladas.
# Se instala junto a los scripts y luego se copia a ~/.local/share/arrow-mouse/.
_GUIDE_PATH = os.path.expanduser(
    "~/.local/share/arrow-mouse/CONTROLES.md"
)

# Duración del toast en milisegundos (5 segundos).
_TIMEOUT_MS = 5000

_MESSAGES = {
    "startup_no_mouse": (
        "Mouse virtual activo",
        "Sin mouse externo — las flechas controlan el cursor.\n"
        "Bloq Mayús activa clics. Shift derecho + flechas = scroll.",
    ),
    "mouse_disconnected": (
        "Mouse desconectado",
        "Mouse virtual activado.\n"
        "Flechas mueven el cursor. Shift derecho + flechas = scroll.\n"
        "Bloq Mayús activa clics con las flechas.",
    ),
    "mouse_connected": (
        "Mouse conectado",
        "Mouse físico detectado — teclado en modo normal.",
    ),
}


def open_guide():
    """Abre el archivo de instrucciones con el visor predeterminado."""
    if not os.path.exists(_GUIDE_PATH):
        return
    subprocess.Popen(
        ["xdg-open", _GUIDE_PATH],
        close_fds=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def notify(event: str):
    title, body = _MESSAGES.get(event, ("Arrow Mouse", event))

    # notify-send con acción "Leer más" (--wait bloquea hasta que el usuario
    # interactúa o expira). Usamos un subproceso para no bloquear el llamador.
    cmd = [
        "notify-send",
        "--app-name=Arrow Mouse",
        "--icon=input-mouse",
        f"--expire-time={_TIMEOUT_MS}",
        "--urgency=normal",
        "--action=guide=Leer más",
        title,
        body,
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=_TIMEOUT_MS / 1000 + 2,
        )
        # notify-send imprime el nombre de la acción elegida en stdout.
        if result.stdout.strip() == "guide":
            open_guide()
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass


if __name__ == "__main__":
    event = sys.argv[1] if len(sys.argv) > 1 else "startup_no_mouse"
    notify(event)
