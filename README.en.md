# 🪂 Skydive will change everything again — the kit to help you use it well

[![Skydive will change everything again](guia/assets/banner-en.jpg)](https://inematds.github.io/skydive/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Skydive is a new mode in ChatGPT for Mac that OpenAI launched on December 14, 2026. It sees a live video feed of your screen and starts clicking, typing, and navigating while you’re still talking. This free kit is for Mac users with a Pro or Business Premium plan who want to use Skydive without burning through their plan’s hours or letting AI send or delete something by mistake. It calculates how much of your weekly allowance you’ll use, helps you decide whether to give a task to Skydive, handle it with code, or do it yourself, and checks your prompt before you say it. It also includes ready-to-use prompts, a checklist for getting started and wrapping up, and a scorecard of what Skydive has and hasn’t done in published demos. The kit speaks Portuguese. Its responses and ready-to-use prompts are in Portuguese, and the prompt check looks for Portuguese words. All you need to run the kit is Python 3. The kit doesn’t start Skydive or sign in to your account.

## 📖 User guide

The full guide covers what Skydive is, where it saves the most time, its limits, and how to use the kit. **https://inematds.github.io/skydive/guia/en/**

To build it from scratch, see [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese).

## Prompt to paste into your AI (Claude Code or Codex)

```text
Read the repository at https://github.com/inematds/skydive, including the README and the skydive folder. Explain in plain language what the kit does and what it doesn’t do. Don’t install or change anything until I say yes. Once I say yes, download the kit into a folder of mine, run the tests, and show me that they passed. Then ask which ChatGPT plan I have, how many hours per day I plan to use Skydive, and how many days per week, and tell me how much of my weekly allowance that would use. For each task I describe, ask me the five questions from the decision tool, tell me whether it should go to Skydive, to code, or to me, and use the kit to check the prompt I plan to say. At the end, show me the ready-to-use prompts for the task’s topic, the kit’s checklist, and the scorecard showing what has worked in the published demos.
```

## How to use it without installing and where to download it

- **Just want to see how it works without installing anything?** The [guide](https://inematds.github.io/skydive/guia/en/) covers the numbers and limits. See the [OpenAI announcement](https://openai.com/index/meet-skydive/) for the source.
- **Where can I download it?** The kit is a folder of Python files and has no installer. Get it from the repository at **https://github.com/inematds/skydive**

## The process from start to finish (10 steps)

🧠 = you, in a session with your AI or on your Mac · ⚙️ = a kit script (no AI or internet) · 🤖 = Claude Code/Codex running on your behalf

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Prompt | Paste the prompt above into Claude Code or Codex and say yes | 🧠 |
| 2 | Download | `git clone https://github.com/inematds/skydive && cd skydive` | 🤖 |
| 3 | Run tests | `python3 -m unittest discover -s testes -t .` → `Ran 29 tests … OK` | ⚙️ |
| 4 | Calculate hours | `python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5` → how much of the weekly allowance you’ll use (on Pro 500, use `--velocidade fastest`) | ⚙️ |
| 5 | Decide | `python3 -m skydive decidir --so-tela --sensivel` → Skydive, code, or you, with precautions | ⚙️ |
| 6 | Run the prompt check | `python3 -m skydive checar "manda um email para o cliente e apaga os antigos"` → risk and advice | ⚙️ |
| 7 | Find ready-to-use prompts | `python3 -m skydive comandos email` → ready-to-use prompts for the topic | ⚙️ |
| 8 | View the scorecard | `python3 -m skydive placar` → results from published demos (`funcionou`, `com ajuda`, `lento`, `falhou`, or `não faz`) | ⚙️ |
| 9 | Follow the checklist | `python3 -m skydive preparo` → what to do before starting (permissions, closing personal items, speed), during use, and when you finish | ⚙️ |
| 10 | Use Skydive | In ChatGPT for Mac, say the prompt and watch. Move the mouse to take back control, press Esc twice to stop, and click the waveform icon when you’re done to stop listening | 🧠 |

When OpenAI changes any of the figures (hours, plans, regions) or a new demo comes out, edit `skydive/dados.py` (or `skydive/placar.py`) and run step 3 again (🤖).

---

## Technical setup

### Prerequisites

- Python 3 (tested with Python 3.12 on Linux on December 15, 2026). The kit uses only the standard library, so there’s nothing to install with `pip`.
- To use Skydive itself, you need a Mac with the ChatGPT app and a Pro plan (outside the EU/EEA, the United Kingdom, and Switzerland) or Business Premium.

### Commands

```bash
python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5   # % of weekly allowance (pro100, pro200, pro500, business-premium)
python3 -m skydive horas --plano pro500 --horas-dia 1 --velocidade fastest   # Fastest is available only on Pro 500
python3 -m skydive decidir [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]
python3 -m skydive checar "o que você vai pedir"                  # Risks include money, sending, deletion, passwords, accounts, and the web
python3 -m skydive preparo                                        # Before starting, during use, and when you finish
python3 -m skydive placar [funcionou|"com ajuda"|lento|falhou|"não faz"]
python3 -m skydive comandos [agenda|email|planilha|aprender|dev|dados|edicao-voz|agentes|sistema-antigo]
python3 -m skydive fatos                                          # Launch figures in JSON
python3 -m skydive --json horas --plano pro200 --horas-dia 2      # Use --json with any command
```

On invalid input, the kit exits with code 2 and prints the message in Portuguese to `stderr`. This includes plans without Skydive, unknown plans, Fastest on a plan other than Pro 500, invalid speeds or results, negative hours, and unknown topics.

### Files

| File | Purpose |
|---|---|
| `skydive/dados.py` | Official launch figures and sources, covering hours by plan at standard speed and in Fastest, plans, regions, speeds, and safety rules |
| `skydive/horas.py` | Hours calculator that compares weekly usage with the weekly allowance for the chosen plan and speed, then shows the percentage, hours remaining or hours short (`faltam`), and a warning |
| `skydive/decidir.py` | Decision tool that asks five questions and routes the task to code, Skydive, or you, with precautions for sensitive tasks |
| `skydive/checklist.py` | Prompt check that uses Portuguese keywords to identify six types of risk, ignores accents and capitalization, and rates risk as low, medium, or high |
| `skydive/comandos.py` | 18 ready-to-use prompts in Portuguese across nine topics, plus the rule “não envia / não apaga” |
| `skydive/preparo.py` | Checklist with six items before starting, four during use, and two when you finish |
| `skydive/placar.py` | 11 tasks from published demos with their results (`funcionou`, `com ajuda`, `lento`, `falhou`, `não faz`) |
| `skydive/__main__.py` | Command-line interface (`python3 -m skydive …`) |
| `testes/test_kit.py` | 17 tests for v1.0 |
| `testes/test_v11.py` | 12 tests for v1.1 (Fastest, accounts, checklist, scorecard, and new topics) |
| `guia/` | The page (PT, `en/`, `es/`) published on GitHub Pages |

### How it works under the hood

- **Hours calculator.** It multiplies hours per day by days per week and divides the result by the weekly allowance to get the percentage. At standard speed, it uses OpenAI’s estimates of 5, 10, and 25 hours per week for Pro 100, Pro 200, and Pro 500, respectively. Fastest gets about 2.7 hours per week and is available only on Pro 500. There’s no published figure for Business Premium, so the kit flags the missing figure. It warns at 50% and 100% and tells you how many hours you’re short if you go over.
- **Decision tool.** If there’s an API, CLI, or MCP and you don’t want to learn the task, use code. If you want to learn it, use Skydive. If the task can only be done through the screen, use Skydive. For a recurring task in that case, the kit says “meça as horas antes.” Otherwise, do it yourself. Sensitive tasks handled outside code come with four precautions.
- **Prompt check.** The kit normalizes the text by removing accents and looks for six groups of Portuguese keywords. Money, passwords, deletion, or account actions (authorizing an app, connecting an account, or granting permission) count as high risk. Sending or web activity alone counts as medium risk. If none of those keywords appear, the risk is low. The kit always prints OpenAI’s safety rules in Portuguese.
- **Scorecard.** The tasks come from published demos from launch week and help you set expectations. The kit filters tasks by result and counts each result.

### Tests (29)

`python3 -m unittest discover -s testes -t .` covers Pro 100 reaching its limit at 1 hour a day for 5 days (100%), the same usage fitting within Pro 500, Business Premium having no published figure, Plus having no access, and invalid values. It checks that the decision tool routes API tasks to code, screen-only tasks to Skydive with precautions, tasks you want to learn to Skydive even when an API is available, and tasks with no other option to you. It also checks that payments are high risk, sending is medium risk, accents don’t affect matching, and simple tasks are low risk. Other tests cover ready-to-use prompts by topic, JSON output from the CLI, exit code 2 on errors, and `fatos`. In v1.1, the tests verify that 1 hour a day for 5 days exceeds the Pro 500 weekly allowance in Fastest, that Fastest outside Pro 500 and invalid speeds return errors, and that standard speed works as before. They also check that authorizing an app is high risk, that the checklist includes permissions and “pare a escuta,” and that the scorecard filters, counts, and rejects invalid results. The tests also cover new topics and CLI use with Fastest, `preparo`, and `placar`.

## Based on

The sources are OpenAI’s [Meet Skydive](https://openai.com/index/meet-skydive/) announcement, its developer community post, and coverage from MacRumors and SiliconANGLE, all dated December 14, 2026. The published demos from launch week, from OpenAI and people who already had access, inform the scorecard and the Fastest figure of about 2.7 hours per week on Pro 500. The speed figures (17× faster responses, 26× in Fastest, and about 11 minutes down to about 2 minutes on OSWorld 2.1) come from OpenAI’s internal testing. We didn’t test Skydive ourselves. The kit relies entirely on what these sources published.

## License

MIT. A kit from [INEMA.CLUB](https://inema.club).