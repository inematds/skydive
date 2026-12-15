# 🪂 Skydive will change everything again — a kit to help you use it well

[![Skydive will change everything again](guia/assets/banner-en.jpg)](https://inematds.github.io/skydive/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Skydive is a new mode for ChatGPT on Mac, released by OpenAI on December 14, 2026. It sees a live video feed of your screen and starts clicking, typing, and navigating while you’re still talking. This free kit is for Mac users with a Pro or Business Premium plan who want to use Skydive without burning through their plan’s hours or letting the AI send or delete something by mistake. It calculates how much of your plan’s weekly usage limit you’ll use, helps you decide whether Skydive, code, or you should handle the task, checks your prompt before you say it, and provides ready-to-use prompts in Portuguese. The kit only requires Python 3. It doesn’t start Skydive or access your account.

## 📖 User guide

The full guide covers what Skydive is, its biggest benefit, its limits, and how to use the kit. **https://inematds.github.io/skydive/guia/en/**

Build it from scratch with [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)

## Prompt to paste into your AI assistant (Claude Code or Codex)

```text
Read the repository at https://github.com/inematds/skydive, including the README and the skydive folder. Explain in plain language what the kit does and what it doesn’t do. Don’t install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then ask me which ChatGPT plan I have and how many hours per day and days per week I plan to use Skydive. Tell me how much of my plan’s weekly usage limit that would use. For each task I describe, ask me the five questions from the decision tool, tell me whether Skydive, code, or I should handle it, and use the kit to check the prompt I plan to say aloud. Finally, show me the ready-to-use prompts for that task’s topic.
```

## How to use it without installing anything and where to download it

- **Just want to learn about it without installing anything?** The guide has the numbers and limits. [Guide](https://inematds.github.io/skydive/guia/en/) · [OpenAI announcement](https://openai.com/index/meet-skydive/)
- **Where can I download it?** The kit comes as a folder of Python files and requires no installer. **https://github.com/inematds/skydive**

## The process from start to finish (8 steps)

🧠 = you, in a session with your AI assistant or on your Mac · ⚙️ = a kit script (no AI or internet required) · 🤖 = Claude Code or Codex running it for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Prompt | Paste the prompt above into Claude Code or Codex and say yes | 🧠 |
| 2 | Download | `git clone https://github.com/inematds/skydive && cd skydive` | 🤖 |
| 3 | Test | `python3 -m unittest discover -s testes -t .` → `Ran 17 tests … OK` | ⚙️ |
| 4 | Calculate hours | `python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5` → how much of your plan’s weekly usage limit you’ll use | ⚙️ |
| 5 | Decide | `python3 -m skydive decidir --so-tela --sensivel` → Skydive, code, or you, with precautions | ⚙️ |
| 6 | Check the prompt | `python3 -m skydive checar "manda um email para o cliente e apaga os antigos"` → risk level and advice | ⚙️ |
| 7 | Get ready-to-use prompts | `python3 -m skydive comandos email` → ready-to-use prompts for the topic | ⚙️ |
| 8 | Use Skydive | In ChatGPT for Mac, say your prompt and watch what happens. Move the mouse to take back control or press Esc twice to stop. | 🧠 |

When OpenAI updates the hours, plans, or supported regions, edit `skydive/dados.py` and run step 3 again (🤖).

---

## Technical setup

### Prerequisites

- Python 3 (tested with Python 3.12 on Linux on December 15, 2026). The kit uses only the standard library, so there’s nothing to install with `pip`.
- To use Skydive itself, you need a Mac with the ChatGPT app and either a Pro plan (outside the EU/EEA, the United Kingdom, and Switzerland) or a Business Premium plan.

### Commands

```bash
python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5   # % of the plan’s weekly usage limit (pro100, pro200, pro500, business-premium)
python3 -m skydive decidir [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]
python3 -m skydive checar "o que você vai pedir"                  # risks involving money, sending, deletion, passwords, or the web
python3 -m skydive comandos [agenda|email|planilha|aprender|dev|sistema-antigo]
python3 -m skydive fatos                                          # launch figures in JSON
python3 -m skydive --json horas --plano pro200 --horas-dia 2      # any command with --json
```

For invalid input, such as a plan without Skydive access, an unknown plan, negative hours, or an unknown topic, the command exits with code 2 and prints the error message to `stderr`.

### Files

| File | Purpose |
|---|---|
| `skydive/dados.py` | Official launch details (hours per plan, plans, regions, speed, and safety rules) with sources |
| `skydive/horas.py` | Compares weekly usage with the plan’s weekly usage limit and reports the percentage and any warning |
| `skydive/decidir.py` | Uses 5 questions to route the task to code, Skydive, or you, with precautions for sensitive tasks |
| `skydive/checklist.py` | Checks the prompt for 5 groups of risk keywords, ignoring accents and case, and assigns a low, medium, or high risk level |
| `skydive/comandos.py` | 11 ready-to-use prompts across 6 topics and the rule “don’t send / don’t delete” |
| `skydive/__main__.py` | Command-line interface (`python3 -m skydive …`) |
| `testes/test_kit.py` | 17 tests |
| `guia/` | The guide (PT, `en/`, `es/`) published on GitHub Pages |

### How it works under the hood

- **Hours** — `uso = horas_dia × dias`, and `% = uso / franquia`. The plan’s weekly usage limit is based on OpenAI’s estimate at standard speed (5, 10, and 25 hours per week for Pro 100, 200, and 500, respectively). For Business Premium, the kit tells you that OpenAI hasn’t published a figure. Warnings appear at 50% and 100%.
- **Decide** — If an API, CLI, or MCP is available and you don’t want to learn the task, use code. If you want to learn, use Skydive. If the task can only be done on-screen, use Skydive and measure how many hours it takes first if the task recurs. Otherwise, handle it yourself. The tool lists four precautions for sensitive tasks handled by Skydive or by you.
- **Check** — The kit strips accents from the text and looks for five groups of keywords. Money, passwords, or deletion trigger a high risk rating. Sending or web activity alone triggers a medium rating. A prompt with no matches receives a low rating. The kit always prints OpenAI’s safety rules.

### Tests (17)

`python3 -m unittest discover -s testes -t .` covers reaching the weekly usage limit (100%) on Pro 100 with 1 hour a day for 5 days, staying within the limit on Pro 500, the lack of a published figure for Business Premium, no access on Plus, and invalid inputs. It also checks that the decision tool routes tasks with an API to code, screen-only tasks to Skydive with precautions, tasks you want to learn to Skydive even when an API is available, and tasks with none of those conditions to you. The remaining checks cover payments as high risk, sending as medium risk, accent handling, simple tasks as low risk, prompts by topic, JSON output from the CLI, exit code 2 on error, and `fatos`.

## Sources

OpenAI’s Meet Skydive announcement and developer community post, along with coverage from MacRumors and SiliconANGLE, were all published on December 14, 2026. OpenAI’s internal tests reported 17× faster responses, 26× faster responses in Fastest mode, and a drop from about 11 to about 2 minutes on OSWorld 2.1. We haven’t tested Skydive ourselves. The kit relies solely on what these sources published. [Meet Skydive](https://openai.com/index/meet-skydive/)

## License

MIT. A kit from [INEMA.CLUB](https://inema.club).