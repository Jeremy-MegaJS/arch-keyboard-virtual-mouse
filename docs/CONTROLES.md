# Controles del mouse virtual por teclado

Este documento describe todos los gestos disponibles cuando no hay un mouse
físico conectado. El controlador detecta automáticamente si hay un mouse USB
o Bluetooth; mientras haya uno, las flechas y las teclas especiales funcionan
con normalidad.

---

## Mover el cursor

| Tecla | Acción |
|-------|--------|
| ↑ ↓ ← → | Mover el cursor en esa dirección |

El cursor se mueve a velocidad constante. No hay aceleración progresiva.

---

## Hacer clic

Primero activa **Bloq Mayús** (el LED del teclado se enciende). Los gestos de
clic solo funcionan con Bloq Mayús activo.

| Gesto | Resultado |
|-------|-----------|
| Un toque en ← | Clic izquierdo |
| Dos toques rápidos en ← | Doble clic izquierdo |
| Tres toques rápidos en ← | Activa/desactiva arrastre (clic sostenido) |
| Un toque en → | Clic derecho |
| Doble toque en Shift derecho | Clic central (rueda) |

> **Nota:** los clics izquierdos esperan hasta 180 ms para distinguir un
> toque simple de uno doble. Si necesitas que los clics sean más instantáneos
> puedes ajustar `LEFT_TAP_WINDOW` en `arrow-mouse.py`.

---

## Scroll (desplazarse)

Mantén **Shift derecho** pulsado y usa las flechas:

| Combinación | Resultado |
|-------------|-----------|
| Shift derecho + ↑ | Scroll arriba |
| Shift derecho + ↓ | Scroll abajo |
| Shift derecho + ← | Scroll a la izquierda |
| Shift derecho + → | Scroll a la derecha |

---

## Flechas como teclas normales (selección de texto, atajos)

Si necesitas usar las flechas para seleccionar texto o navegar en un campo
de texto, activa primero **Bloq Mayús** y luego mantén **Shift derecho**
pulsado. Mientras ambas condiciones estén activas, las flechas funcionan
exactamente igual que en cualquier teclado normal: mueven el cursor de texto,
seleccionan con Shift, etc.

| Condición | Las flechas hacen |
|-----------|------------------|
| Sin Bloq Mayús, sin Shift derecho | Mueven el cursor del mouse |
| Con Shift derecho (sin Bloq Mayús) | Scroll |
| Con Bloq Mayús (sin Shift derecho) | Clics |
| Con Bloq Mayús **y** Shift derecho | Teclas de teclado normales |

---

## Cuando conectas un mouse físico

El controlador detecta el mouse en segundos. Las flechas y el Bloq Mayús
recuperan su comportamiento habitual de inmediato. Al desconectar el mouse
el controlador vuelve al modo virtual automáticamente.

---

## Ajustes de velocidad

Los valores configurables están al principio de `~/.local/bin/arrow-mouse.py`:

| Constante | Valor actual | Qué controla |
|-----------|-------------|--------------|
| `CURSOR_SPEED` | 800.0 | Píxeles por segundo del cursor |
| `SCROLL_TICKS_PER_SECOND` | 30.0 | Velocidad del scroll |
| `LEFT_TAP_WINDOW` | 0.18 s | Tiempo máximo para distinguir toques de clic |
| `LEFT_HOLD_THRESHOLD` | 0.10 s | Tiempo mínimo para considerar "mantener" ← |
| `FPS` | 120 | Fotogramas por segundo del bucle de movimiento |

Después de editar el archivo, reinicia el servicio:

```bash
systemctl --user restart arrow-mouse.service
```

---

## Verificar que todo funciona

```bash
systemctl --user status arrow-mouse.service
journalctl --user -u arrow-mouse.service -b --no-pager
```

---

*Proyecto: [arch-keyboard-virtual-mouse](https://github.com/Jeremy-MegaJS/arch-keyboard-virtual-mouse)*
