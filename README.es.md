# 🪂 Skydive va a cambiarlo todo otra vez — el kit para usarlo bien

[![Skydive va a cambiarlo todo otra vez](guia/assets/banner-es.jpg)](https://inematds.github.io/skydive/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Skydive es un nuevo modo de ChatGPT para Mac que OpenAI lanzó el 14 de diciembre de 2026. Ve tu pantalla en video en vivo y empieza a hacer clic, escribir y navegar mientras todavía estás hablando. Este kit gratuito es para quienes tienen una Mac y un plan Pro (o Business Premium) y quieren usar Skydive sin agotar las horas del plan ni dejar que la IA envíe o borre algo por error. Calcula cuánto de tu cuota semanal consumes, decide si la tarea le toca a Skydive, al código o a ti, revisa la instrucción antes de que la digas e incluye instrucciones listas, una lista de lo que debes hacer antes de activar Skydive y al terminar, y los resultados de lo que Skydive logró y de lo que quedó sin hacer en las demostraciones publicadas. El kit funciona en portugués: sus respuestas, las instrucciones listas y las palabras que busca en la revisión de la instrucción están en portugués. Para usar el kit solo necesitas Python 3. El kit funciona sin activar Skydive ni acceder a tu cuenta.

## 📖 Guía de uso

Guía completa (qué es, cuál es su mayor ventaja, cuáles son sus límites y cómo usar el kit) **https://inematds.github.io/skydive/guia/es/**

Para construirlo desde cero, consulta [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Instrucción para pegar en tu IA (Claude Code o Codex)

```text
Lee el repositorio https://github.com/inematds/skydive (el README y la carpeta skydive). Explícame en términos sencillos qué hace el kit y qué no hace. No instales ni cambies nada hasta que te dé el sí. Cuando te dé el sí, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Después, pregúntame qué plan de ChatGPT tengo, cuántas horas al día y cuántos días a la semana pienso usar Skydive, y dime cuánto de mi cuota semanal consumiría. Por cada tarea que te cuente, hazme las cinco preguntas del selector de ruta, dime si le toca a Skydive, al código o a mí, y usa el kit para revisar la instrucción que pienso decir. Al final, muéstrame las instrucciones listas del tema de la tarea, la lista de preparación del kit y los resultados de lo que ya funcionó en las demostraciones publicadas.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entender cómo funciona, sin instalar nada?** La [guía](https://inematds.github.io/skydive/guia/es/) incluye las cifras y los límites. Fuente [anuncio de OpenAI](https://openai.com/index/meet-skydive/).
- **¿Dónde lo descargas?** El kit viene en una carpeta de archivos Python y se usa sin instalador. Repositorio **https://github.com/inematds/skydive**

## El proceso, de principio a fin (10 pasos)

🧠 = tú, en una sesión con tu IA o en tu Mac · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = Claude Code/Codex ejecuta los comandos por ti

| # | Paso | Comando / qué sucede | Quién |
|---|---|---|---|
| 1 | Instrucción | pega la instrucción de arriba en Claude Code o Codex y di que sí | 🧠 |
| 2 | Descargar | `git clone https://github.com/inematds/skydive && cd skydive` | 🤖 |
| 3 | Pruebas | `python3 -m unittest discover -s testes -t .` → `Ran 29 tests … OK` | ⚙️ |
| 4 | Horas | `python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5` → cuánto de la cuota semanal consumes (en Pro 500, `--velocidade fastest`) | ⚙️ |
| 5 | Decidir | `python3 -m skydive decidir --so-tela --sensivel` → Skydive, código o tú, con las precauciones correspondientes | ⚙️ |
| 6 | Revisión de la instrucción | `python3 -m skydive checar "manda um email para o cliente e apaga os antigos"` → riesgo y consejo | ⚙️ |
| 7 | Instrucción lista | `python3 -m skydive comandos email` → frases listas para el tema | ⚙️ |
| 8 | Resultados | `python3 -m skydive placar` → lo que se mostró en las demostraciones publicadas, con los resultados `funcionou`, `com ajuda`, `lento`, `falhou` y `não faz` | ⚙️ |
| 9 | Preparación | `python3 -m skydive preparo` → lista de lo que debes hacer antes de activar Skydive (permisos, cerrar lo personal y elegir la velocidad), durante el uso y al terminar | ⚙️ |
| 10 | Usar Skydive | en ChatGPT para Mac, di la instrucción y observa lo que hace. Mueve el mouse para recuperar el control o presiona Esc dos veces para detenerlo. Al terminar, desactiva la escucha con el ícono de la onda | 🧠 |

Cuando OpenAI cambie algún dato (horas, planes, regiones) o aparezca una nueva demostración, edita `skydive/dados.py` (o `skydive/placar.py`) y vuelve a ejecutar el paso 3 (🤖).

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con Python 3.12 en Linux el 15 de diciembre de 2026). El kit solo usa la biblioteca estándar y funciona sin instalar paquetes con `pip`.
- Para usar Skydive, necesitas una Mac con la app de ChatGPT y un plan Pro (fuera de la UE, el EEE, el Reino Unido y Suiza) o Business Premium.

### Comandos

```bash
python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5   # % de la cuota semanal (pro100, pro200, pro500, business-premium)
python3 -m skydive horas --plano pro500 --horas-dia 1 --velocidade fastest   # Fastest: solo en Pro 500
python3 -m skydive decidir [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]
python3 -m skydive checar "o que você vai pedir"                  # riesgos: dinero, envíos, borrado, contraseña, cuenta, web
python3 -m skydive preparo                                        # antes de activar Skydive, durante el uso y al terminar
python3 -m skydive placar [funcionou|"com ajuda"|lento|falhou|"não faz"]
python3 -m skydive comandos [agenda|email|planilha|aprender|dev|dados|edicao-voz|agentes|sistema-antigo]
python3 -m skydive fatos                                          # las cifras del lanzamiento, en JSON
python3 -m skydive --json horas --plano pro200 --horas-dia 2      # cualquier comando con --json
```

Si hay un error de entrada (plan sin Skydive, plan desconocido, Fastest fuera de Pro 500, velocidad o resultado inválidos, horas negativas o tema inexistente), el comando termina con el código 2 y escribe el mensaje en `stderr`.

### Archivos

| Archivo | Para qué sirve |
|---|---|
| `skydive/dados.py` | las cifras oficiales del lanzamiento (horas por plan a velocidad estándar y en Fastest, planes, regiones, velocidad y reglas de seguridad), con sus fuentes |
| `skydive/horas.py` | la calculadora de horas compara el uso semanal con la cuota semanal del plan y la velocidad elegida e indica el porcentaje, las horas que sobran o las que «faltam», y el aviso |
| `skydive/decidir.py` | el selector de ruta usa 5 preguntas para decidir si la tarea le toca al código, a Skydive o a ti, con precauciones si la tarea es delicada |
| `skydive/checklist.py` | la revisión de la instrucción busca palabras en portugués (sin tildes ni mayúsculas) para detectar 6 tipos de riesgo y asigna un nivel bajo, medio o alto |
| `skydive/comandos.py` | 18 instrucciones listas en 9 temas y la regla «não envia / não apaga» |
| `skydive/preparo.py` | la lista de preparación incluye 6 puntos antes de activar Skydive, 4 durante el uso y 2 al terminar |
| `skydive/placar.py` | 11 tareas de las demostraciones publicadas con su resultado (`funcionou`, `com ajuda`, `lento`, `falhou`, `não faz`) |
| `skydive/__main__.py` | la línea de comandos (`python3 -m skydive …`) |
| `testes/test_kit.py` | 17 pruebas de la v1.0 |
| `testes/test_v11.py` | 12 pruebas de la v1.1 (Fastest, cuenta, preparación, resultados y temas nuevos) |
| `guia/` | la página (PT, `en/`, `es/`) publicada en GitHub Pages |

### Cómo funciona por dentro

- **Horas.** `uso = horas_dia × dias` y `% = uso / franquia`. La cuota semanal se basa en la estimación de OpenAI para la velocidad estándar (5, 10 y 25 h por semana en Pro 100, 200 y 500). En Fastest (solo Pro 500), es de ~2,7 h por semana. Para Business Premium, el kit avisa que no hay una cifra publicada. Emite avisos al alcanzar el 50 % y el 100 %. Si superas el 100 %, indica cuántas horas te faltan.
- **Decidir.** Si hay API, CLI o MCP y no quieres aprender, usa código. Si quieres aprender, usa Skydive. Si solo puedes hacer la tarea en pantalla, usa Skydive (y, si la repites, verás «meça as horas antes»). En los demás casos, hazla tú. Si una tarea delicada se hace sin código, el kit da 4 precauciones.
- **Revisar.** Normaliza el texto (quita las tildes) y busca 6 grupos de palabras en portugués. Dinero, contraseñas, borrado o cuentas (autorizar una app, conectar una cuenta, dar permisos) implican riesgo alto. Si solo detecta envíos o uso de la web, el riesgo es medio. Si no detecta ninguno de esos elementos, el riesgo es bajo. Siempre imprime las reglas de seguridad de OpenAI.
- **Resultados.** Recoge las tareas que se vieron en las demostraciones publicadas durante la semana del lanzamiento para que sepas qué esperar. Puedes filtrar por resultado y ver el total de cada uno.

### Pruebas (29)

`python3 -m unittest discover -s testes -t .` comprueba que 1 h × 5 días agota la cuota semanal de Pro 100 (100 %) y cabe en la de Pro 500. Cubre Business Premium sin cifra publicada, Plus sin acceso y valores inválidos. Comprueba que el selector de ruta elige código cuando hay una API, Skydive con precauciones cuando solo hay pantalla, Skydive cuando quieres aprender incluso si hay una API, y que hagas la tarea tú si no hay ninguna opción. También comprueba que un pago tiene riesgo alto, un envío tiene riesgo medio, las tildes no afectan la revisión y una tarea simple tiene riesgo bajo. Incluye las instrucciones por tema, la salida de la CLI en JSON, el código de salida 2 en caso de error y `fatos`. En la v1.1, comprueba que 1 h × 5 supera la cuota semanal de Pro 500 en Fastest, que usar Fastest fuera de Pro 500 o indicar una velocidad inválida da error y que la velocidad estándar conserva sus valores. También comprueba que autorizar una app tiene riesgo alto, que la lista de preparación incluye los permisos y «pare a escuta», y que los resultados se filtran, se cuentan y rechazan valores inválidos. Cubre los temas nuevos y el uso de Fastest, `preparo` y `placar` en la CLI.

## Basado en

El anuncio [Meet Skydive](https://openai.com/index/meet-skydive/) de OpenAI, la publicación en su comunidad de desarrolladores y los artículos de MacRumors y SiliconANGLE, todos del 14 de diciembre de 2026. Las demostraciones publicadas durante la semana del lanzamiento, tanto de OpenAI como de quienes ya tenían acceso, sirven de base para los resultados y la cifra de Fastest (~2,7 h por semana en Pro 500). Las cifras de velocidad (17× en la respuesta, 26× en Fastest y una reducción de ~11 a ~2 minutos en OSWorld 2.1) proceden de pruebas internas de OpenAI. El kit se basa exclusivamente en lo que publicaron esas fuentes. No probamos Skydive directamente.

## Licencia

MIT. Kit de [INEMA.CLUB](https://inema.club).