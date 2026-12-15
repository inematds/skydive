# 🪂 Skydive vai mudar tudo novamente — o kit para usar bem

[![Skydive vai mudar tudo novamente](guia/assets/banner.jpg)](https://inematds.github.io/skydive/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Skydive é um modo novo do ChatGPT para Mac, lançado pela OpenAI em 14/12/2026: ele vê a sua tela em vídeo ao vivo e começa a clicar, digitar e navegar enquanto você ainda está falando. Este kit gratuito é para quem tem Mac e plano Pro (ou Business Premium) e quer usar o Skydive sem queimar as horas do plano nem deixar a IA enviar ou apagar algo por engano. Ele calcula quanto da franquia semanal o seu uso gasta, decide se a tarefa vai para o Skydive, para código ou para você, confere o pedido antes de você falar, traz pedidos prontos em português, a lista do que fazer antes de ligar e ao terminar, e o placar do que o Skydive já fez e não fez nas demonstrações publicadas. Para usar o kit, basta Python 3; o kit não liga o Skydive nem entra na sua conta.

## 📖 Guia de uso

Guia completo (o que é, o maior ganho, os limites e o kit): **https://inematds.github.io/skydive/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Pedido para colar na sua IA (Claude Code ou Codex)

```text
Leia o repositório https://github.com/inematds/skydive (o README e a pasta skydive). Me explique em linguagem simples o que o kit faz e o que ele não faz. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois me pergunte o meu plano do ChatGPT e quantas horas por dia, em quantos dias da semana, eu pretendo usar o Skydive, e me diga quanto da franquia da semana isso gasta. Para cada tarefa que eu contar, me faça as cinco perguntas do decisor, diga se ela vai para o Skydive, para código ou para mim, e confira com o kit o pedido que eu pretendo falar. No fim, me mostre os pedidos prontos do tema da tarefa, a lista de preparo do kit e o placar do que já funcionou nas demonstrações publicadas.
```

## Usar sem instalar e onde baixar

- **Quer só entender, sem instalar?** O [guia](https://inematds.github.io/skydive/guia/) traz os números e os limites. Fonte: [anúncio da OpenAI](https://openai.com/index/meet-skydive/).
- **Onde baixar?** Não há instalador: o kit é uma pasta de arquivos Python. Repositório: **https://github.com/inematds/skydive**

## O processo, do início ao fim (10 passos)

🧠 = você, numa sessão com a sua IA ou no Mac · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = Claude Code/Codex rodando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Pedido | cola o pedido acima no Claude Code ou no Codex e diz sim | 🧠 |
| 2 | Baixar | `git clone https://github.com/inematds/skydive && cd skydive` | 🤖 |
| 3 | Testes | `python3 -m unittest discover -s testes -t .` → `Ran 29 tests … OK` | ⚙️ |
| 4 | Horas | `python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5` → quanto da franquia da semana o uso gasta (no Pro 500, `--velocidade fastest`) | ⚙️ |
| 5 | Decidir | `python3 -m skydive decidir --so-tela --sensivel` → Skydive, código ou você, com os cuidados | ⚙️ |
| 6 | Checar o pedido | `python3 -m skydive checar "manda um email para o cliente e apaga os antigos"` → risco e conselho | ⚙️ |
| 7 | Pedido pronto | `python3 -m skydive comandos email` → frases prontas do tema | ⚙️ |
| 8 | Placar | `python3 -m skydive placar` → o que já funcionou, com ajuda, lento, falhou ou não faz nas demonstrações publicadas | ⚙️ |
| 9 | Preparo | `python3 -m skydive preparo` → a lista: permissões, fechar o pessoal, velocidade; durante; ao terminar | ⚙️ |
| 10 | Usar o Skydive | no ChatGPT para Mac, fala o pedido e fica olhando; mexer o mouse retoma o controle, Esc duas vezes para; ao terminar, para a escuta no ícone da onda | 🧠 |

Quando a OpenAI mudar algum número (horas, planos, regiões) ou surgir demonstração nova, o passo é editar `skydive/dados.py` (ou `skydive/placar.py`) e rodar o passo 3 de novo (🤖).

---

## Instalação técnica

### Pré-requisitos

- Python 3 (testado com Python 3.12 em Linux, 15/12/2026). Só biblioteca padrão: nada para instalar com `pip`.
- Para usar o Skydive em si: Mac com o app do ChatGPT e plano Pro (fora da UE/EEE, Reino Unido e Suíça) ou Business Premium.

### Comandos

```bash
python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5   # % da franquia semanal (pro100, pro200, pro500, business-premium)
python3 -m skydive horas --plano pro500 --horas-dia 1 --velocidade fastest   # Fastest: só no Pro 500
python3 -m skydive decidir [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]
python3 -m skydive checar "o que você vai pedir"                  # riscos: dinheiro, envio, apagar, senha, conta, web
python3 -m skydive preparo                                        # antes de ligar, durante, ao terminar
python3 -m skydive placar [funcionou|"com ajuda"|lento|falhou|"não faz"]
python3 -m skydive comandos [agenda|email|planilha|aprender|dev|dados|edicao-voz|agentes|sistema-antigo]
python3 -m skydive fatos                                          # os números do lançamento, em JSON
python3 -m skydive --json horas --plano pro200 --horas-dia 2      # qualquer comando com --json
```

Erro de entrada (plano sem Skydive, plano desconhecido, Fastest fora do Pro 500, velocidade ou resultado inválido, horas negativas, tema inexistente) sai com código 2 e a mensagem em `stderr`.

### Arquivos

| Arquivo | Para quê |
|---|---|
| `skydive/dados.py` | os números oficiais do lançamento (horas por plano na velocidade padrão e na Fastest, planos, regiões, velocidade, regras de segurança) com as fontes |
| `skydive/horas.py` | a calculadora: uso semanal × franquia do plano e da velocidade, %, sobra ou "faltam" e aviso |
| `skydive/decidir.py` | o decisor: 5 perguntas → código, Skydive ou você, com cuidados se a tarefa é sensível |
| `skydive/checklist.py` | a checagem do pedido: 6 riscos por palavra em português (sem acento e sem maiúscula), nível baixo/médio/alto |
| `skydive/comandos.py` | 18 pedidos prontos em 9 temas e a regra "não envia / não apaga" |
| `skydive/preparo.py` | a lista de preparo: 6 itens antes de ligar, 4 durante, 2 ao terminar |
| `skydive/placar.py` | 11 tarefas das demonstrações publicadas com o resultado (funcionou, com ajuda, lento, falhou, não faz) |
| `skydive/__main__.py` | a linha de comando (`python3 -m skydive …`) |
| `testes/test_kit.py` | 17 testes da v1.0 |
| `testes/test_v11.py` | 12 testes da v1.1 (Fastest, conta, preparo, placar, temas novos) |
| `guia/` | a página (PT, `en/`, `es/`) publicada no GitHub Pages |

### Como funciona por dentro

- **Horas:** `uso = horas_dia × dias`; `% = uso / franquia`. Franquia = estimativa da OpenAI para a velocidade padrão (5, 10 e 25 h por semana no Pro 100, 200 e 500). Na Fastest (só Pro 500), ~2,7 h por semana. Business Premium não tem número publicado: o kit avisa em vez de inventar. Aviso a partir de 50% e de 100%; acima disso, diz quantas horas faltam.
- **Decidir:** se existe API/CLI/MCP e você não quer aprender → código. Se quer aprender → Skydive. Se só existe tela → Skydive (e, se repete, "meça as horas antes"). Senão → você mesmo. Tarefa sensível fora do código ganha 4 cuidados.
- **Checar:** normaliza o texto (sem acento) e procura 6 grupos de palavras em português. Dinheiro, senha, apagar ou conta (autorizar app, conectar conta, permissão) = risco alto; só envio ou web = médio; nada = baixo. Sempre imprime as regras de segurança da OpenAI.
- **Placar:** não é teste nosso; são as tarefas mostradas nas demonstrações publicadas na semana do lançamento, para calibrar a expectativa. Filtra por resultado e conta cada um.

### Testes (29)

`python3 -m unittest discover -s testes -t .` cobre: Pro 100 com 1 h × 5 dias estoura (100%); Pro 500 cabe; Business Premium sem número publicado; Plus sem acesso; valores inválidos; decisor com API → código, só tela → Skydive com cuidados, aprender vence API, sem nada → você; pagamento → alto, envio → médio, acento não atrapalha, tarefa simples → baixo; pedidos por tema; CLI em JSON, código de saída 2 no erro e `fatos`. Na v1.1: Pro 500 Fastest com 1 h × 5 estoura; Fastest fora do Pro 500 e velocidade inválida dão erro; a velocidade padrão continua igual; autorizar app → alto; o preparo tem as permissões e o "pare a escuta"; o placar filtra, soma e recusa resultado inválido; temas novos; CLI com Fastest, `preparo` e `placar`.

## Baseado em

Anúncio [Meet Skydive](https://openai.com/index/meet-skydive/) da OpenAI e o post na comunidade de desenvolvedores dela, MacRumors e SiliconANGLE, todos de 14/12/2026, e as demonstrações publicadas na semana do lançamento (da OpenAI e de quem já tinha acesso), que alimentam o placar e o número da Fastest (~2,7 h por semana no Pro 500). Os números de velocidade (17× na resposta, 26× no Fastest, OSWorld 2.1 de ~11 para ~2 minutos) são da OpenAI, de teste interno, não de teste independente. Nós não testamos o Skydive: o kit usa só o que essas fontes publicaram.

## Licença

MIT. Kit do [INEMA.CLUB](https://inema.club).
