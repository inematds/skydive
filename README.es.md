# 🪂 Skydive va a cambiarlo todo otra vez — el kit para usarlo bien

[![Skydive va a cambiarlo todo otra vez](guia/assets/banner-es.jpg)](https://inematds.github.io/skydive/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Skydive es un nuevo modo de ChatGPT para Mac que OpenAI lanzó el 14 de diciembre de 2026. Ve tu pantalla en video en vivo y empieza a hacer clic, escribir y navegar mientras todavía estás hablando. Este kit gratuito es para quienes tienen una Mac y un plan Pro (o Business Premium) y quieren usar Skydive sin agotar las horas del plan ni dejar que la IA envíe o borre algo por error. Calcula qué porcentaje del límite semanal de uso del plan consumirías, decide si conviene darle la tarea a Skydive, resolverla con código o hacerla tú, revisa tu instrucción antes de que la digas y trae instrucciones listas para usar en portugués. Para usar el kit, solo necesitas Python 3. El kit no activa Skydive ni accede a tu cuenta.

## 📖 Guía de uso

Guía completa (qué es, su mayor ventaja, los límites y el kit) **https://inematds.github.io/skydive/guia/es/**

Para construirlo desde cero, consulta [PLAYBOOK.md](PLAYBOOK.md) (en portugués).

## Instrucción para pegar en tu IA (Claude Code o Codex)

```text
Lee el repositorio https://github.com/inematds/skydive (el README y la carpeta skydive). Explícame en palabras sencillas qué hace el kit y qué no hace. No instales ni cambies nada hasta que te diga que sí. Cuando te diga que sí, descarga el kit en una de mis carpetas, ejecuta las pruebas y muéstrame que pasaron. Después, pregúntame qué plan de ChatGPT tengo, cuántas horas al día y cuántos días a la semana pienso usar Skydive. Dime qué porcentaje del límite semanal de uso del plan consumiría. Por cada tarea que te cuente, hazme las cinco preguntas del módulo de decisión, dime si conviene darle la tarea a Skydive, resolverla con código o hacerla yo, y revisa con el kit la instrucción que pienso decir. Al final, muéstrame las instrucciones listas para usar del tema de la tarea.
```

## Cómo usarlo sin instalarlo y dónde descargarlo

- **¿Solo quieres entender cómo funciona, sin instalar nada?** La [guía](https://inematds.github.io/skydive/guia/es/) explica las cifras y los límites. La fuente es el [anuncio de OpenAI](https://openai.com/index/meet-skydive/).
- **¿Dónde lo descargas?** No hay instalador. El kit es una carpeta con archivos de Python. El repositorio está en **https://github.com/inematds/skydive**.

## El proceso, de principio a fin (8 pasos)

🧠 = tú, en una sesión con tu IA o en la Mac · ⚙️ = script del kit (sin IA ni internet) · 🤖 = Claude Code/Codex que lo ejecuta por ti

| # | Paso | Comando / qué pasa | Quién |
|---|---|---|---|
| 1 | Instrucción | pega la instrucción de arriba en Claude Code o Codex y di que sí | 🧠 |
| 2 | Descargar | `git clone https://github.com/inematds/skydive && cd skydive` | 🤖 |
| 3 | Pruebas | `python3 -m unittest discover -s testes -t .` → `Ran 17 tests … OK` | ⚙️ |
| 4 | Horas | `python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5` → qué porcentaje del límite semanal de uso consumirías | ⚙️ |
| 5 | Decidir | `python3 -m skydive decidir --so-tela --sensivel` → Skydive, código o tú, con las precauciones que correspondan | ⚙️ |
| 6 | Revisar la instrucción | `python3 -m skydive checar "manda um email para o cliente e apaga os antigos"` → riesgo y consejo | ⚙️ |
| 7 | Instrucciones listas | `python3 -m skydive comandos email` → frases listas para usar sobre el tema | ⚙️ |
| 8 | Usar Skydive | en ChatGPT para Mac, di la instrucción y observa lo que hace. Mueve el mouse para recuperar el control o presiona Esc dos veces para detenerlo | 🧠 |

Cuando OpenAI cambie algún dato (horas, planes o regiones), edita `skydive/dados.py` y vuelve a ejecutar el paso 3 (🤖).

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con Python 3.12 en Linux el 15 de diciembre de 2026). Solo usa la biblioteca estándar, así que no necesitas instalar nada con `pip`.
- Para usar Skydive, necesitas una Mac con la app de ChatGPT y un plan Pro (fuera de la UE, el EEE, el Reino Unido y Suiza) o Business Premium.

### Comandos

```bash
python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5   # % del límite semanal de uso (pro100, pro200, pro500, business-premium)
python3 -m skydive decidir [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]
python3 -m skydive checar "o que você vai pedir"                  # riesgos de dinero, envíos, borrado, contraseñas y web
python3 -m skydive comandos [agenda|email|planilha|aprender|dev|sistema-antigo]
python3 -m skydive fatos                                          # cifras del lanzamiento en JSON
python3 -m skydive --json horas --plano pro200 --horas-dia 2      # cualquier comando con --json
```

Si hay un error en la entrada (plan sin Skydive, plan desconocido, horas negativas o tema inexistente), el comando termina con el código 2 y muestra el mensaje en `stderr`.

### Archivos

| Archivo | Para qué sirve |
|---|---|
| `skydive/dados.py` | datos oficiales del lanzamiento (horas por plan, planes, regiones, velocidad y reglas de seguridad), con sus fuentes |
| `skydive/horas.py` | calculadora que compara el uso semanal con el límite del plan, muestra el porcentaje y emite avisos |
| `skydive/decidir.py` | módulo de decisión que hace 5 preguntas → código, Skydive o tú, con precauciones si la tarea es sensible |
| `skydive/checklist.py` | revisión de la instrucción que busca 5 tipos de riesgo por palabras clave (sin tildes ni mayúsculas) y asigna un nivel bajo, medio o alto |
| `skydive/comandos.py` | 11 instrucciones listas para usar en 6 temas y la regla «não envia / não apaga» |
| `skydive/__main__.py` | interfaz de línea de comandos (`python3 -m skydive …`) |
| `testes/test_kit.py` | 17 pruebas |
| `guia/` | página (PT, `en/`, `es/`) publicada en GitHub Pages |

### Cómo funciona por dentro

- **Horas** — `uso = horas_dia × dias` y `% = uso / franquia`. El límite semanal de uso se basa en la estimación de OpenAI a velocidad estándar (5, 10 y 25 h por semana en los planes Pro 100, 200 y 500). Si usas Business Premium, el kit te avisa que no hay una cifra publicada. También te avisa cuando llegas al 50 % y al 100 % del límite.
- **Decidir** — Si hay una API, CLI o MCP y no quieres aprender → código. Si quieres aprender → Skydive. Si solo puedes hacer la tarea en pantalla → Skydive (y, si la repites, «meça as horas antes»). En los demás casos → hazla tú. Si la tarea es sensible y se resuelve sin código, el kit indica 4 precauciones.
- **Revisar** — Normaliza el texto quitando las tildes y busca 5 grupos de palabras. Dinero, contraseñas o borrado = riesgo alto. Solo envíos o web = riesgo medio. Si no detecta ninguno = riesgo bajo. Siempre muestra las reglas de seguridad de OpenAI.

### Pruebas (17)

`python3 -m unittest discover -s testes -t .` comprueba que con Pro 100, 1 h × 5 días agota el límite (100 %), el mismo uso cabe en Pro 500, Business Premium no tiene una cifra publicada, Plus no tiene acceso y se rechazan los valores inválidos. También comprueba las decisiones del kit (API → código, solo pantalla → Skydive con precauciones, si quieres aprender se prioriza Skydive aunque haya API, ninguna opción disponible → tú) y la revisión de instrucciones (pago → riesgo alto, envío → riesgo medio, las tildes no afectan la detección, tarea sencilla → riesgo bajo). Las pruebas incluyen las instrucciones por tema, la salida de la CLI en JSON, el código de salida 2 cuando hay un error y el comando `fatos`.

## Fuentes

El anuncio [Meet Skydive](https://openai.com/index/meet-skydive/) de OpenAI, la publicación en su comunidad de desarrolladores y los artículos de MacRumors y SiliconANGLE, todos del 14 de diciembre de 2026. Las cifras de velocidad (17× en la respuesta, 26× en Fastest y de unos 11 a unos 2 minutos en OSWorld 2.1) vienen de pruebas internas de OpenAI. El kit se basa exclusivamente en lo que publicaron esas fuentes. Nosotros no probamos Skydive.

## Licencia

MIT. Kit de [INEMA.CLUB](https://inema.club).