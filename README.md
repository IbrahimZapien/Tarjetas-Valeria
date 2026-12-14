# Tarjetas de Valeria

Tarjetas para que Valeria aprenda a reconocer letras, sílabas y palabras escritas (con las manos LSM de cada letra como apoyo), diseñadas según los gustos de Valeria
(juegos de pelota y monedas, slime, ramen y comida coreana, carritos veloces pero tiernos, cocinar, nadar, hoteles).

📚 **Todas las tarjetas juntas en un solo PDF:** [tarjetas/TODAS-LAS-TARJETAS.pdf](tarjetas/TODAS-LAS-TARJETAS.pdf)

| Palabra | Tarjeta |
|---|---|
| estrella | [PDF A4](tarjetas/estrella.pdf) |
| taco | [PDF A4](tarjetas/taco.pdf) |
| moto | [PDF A4](tarjetas/moto.pdf) |
| pizza | [PDF A4](tarjetas/pizza.pdf) |
| luna | [PDF A4](tarjetas/luna.pdf) |
| paloma | [PDF A4](tarjetas/paloma.pdf) |
| pollo | [PDF A4](tarjetas/pollo.pdf) |

## Diseño base

![Diseño base](plantilla/base/diseno-base.png)

La tarjeta de "estrella" es el diseño base aprobado (commit `41fe6a8`). Todas las tarjetas nuevas siguen este formato: una hoja A4 con escena, mano LSM, boca y letra por columna, arcos por sílaba.

## Pedir una tarjeta nueva

Abre una sesión de Claude Code con este repositorio y escribe, por ejemplo:

> Hazme la tarjeta de **ramen**.

Claude sigue las reglas de `CLAUDE.md`. Resultado: `tarjetas/<palabra>.pdf`, listo para imprimir en A4. Para generar una tarjeta a mano: `node generar.js tarjetas/<palabra>.json`
(necesita Node y Playwright).
