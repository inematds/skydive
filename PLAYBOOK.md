# PLAYBOOK — Kit Skydive, da pasta vazia ao kit funcionando

**🇧🇷 Português** · [README](README.md) · [Guia](https://inematds.github.io/skydive/guia/)

## 1. O que você vai construir

Um kit de linha de comando, em Python puro, que ajuda a usar o **Skydive** (o modo do ChatGPT para Mac que vê a tela em vídeo ao vivo e age enquanto você fala, lançado pela OpenAI em 14/12/2026) sem queimar as horas do plano e sem deixar a IA enviar ou apagar algo por engano.

No fim você terá seis comandos que rodam no seu computador, sem internet e sem conta:

- `horas`: quanto da franquia semanal o seu uso de Skydive gasta;
- `decidir`: se a tarefa vai para o Skydive, para código ou para você mesmo;
- `checar`: os riscos do pedido antes de falar;
- `comandos`: pedidos prontos em português, por tema;
- `preparo`: o que fazer antes de ligar, durante e ao terminar;
- `placar`: o que o Skydive já fez e não fez nas demonstrações publicadas.

E mais `fatos` (os números do lançamento em JSON) e `--json` em qualquer comando.

```mermaid
flowchart LR
  T[Você conta a tarefa] --> D{decidir}
  D -- tem API e não quer aprender --> C[Código: API, CLI ou MCP]
  D -- só tela ou quer aprender --> H[horas: cabe na franquia?]
  D -- nada disso --> V[Você mesmo]
  H --> K[checar o pedido]
  K --> P[comandos: pedido pronto]
  P --> R[preparo: permissões, fechar o pessoal]
  PL[placar: o que esperar] -.-> T
  R --> S[Fala com o Skydive, olhando a tela]
  dados[(dados.py: números da OpenAI)] -.-> H
  dados -.-> K
```

O desenho do kit: **um arquivo de dados** com tudo o que a fonte publicou (`dados.py`) e **um arquivo por peça**, cada um com uma função que devolve um dicionário (para o `--json`) e uma função `texto()` que escreve a resposta para gente. A linha de comando só liga as peças.

## 2. Antes de começar

| O quê | Detalhe |
|---|---|
| Python 3 | só a biblioteca padrão; nada de `pip install`. Testado com Python 3.12 em Linux, 15/12/2026 |
| Custo | zero. O kit não chama nenhuma API nem modelo |
| Opcional | Claude Code ou Codex, para construir pelos prompts da seção 4 |
| Para usar o Skydive em si | Mac com o app do ChatGPT e plano Pro (fora da UE/EEE, Reino Unido e Suíça) ou Business Premium. Não é preciso para construir nem testar o kit |

As fontes dos números: anúncio [Meet Skydive](https://openai.com/index/meet-skydive/) da OpenAI e o post na comunidade de desenvolvedores dela, MacRumors e SiliconANGLE, todos de 14/12/2026. Velocidade (17×, 26×, OSWorld 2.1 de ~11 para ~2 min) é número da OpenAI, de teste interno.

## 3. A árvore final

```text
skydive/                  a pasta do projeto
├── skydive/              o pacote Python (o kit)
│   ├── __init__.py       descrição e versão
│   ├── __main__.py       a linha de comando: python3 -m skydive <comando>
│   ├── dados.py          os números do lançamento, com a fonte de cada um
│   ├── horas.py          a calculadora de franquia
│   ├── decidir.py        o decisor Skydive × código × você
│   ├── checklist.py      a checagem de riscos do pedido
│   ├── comandos.py       os pedidos prontos por tema
│   ├── preparo.py        a lista antes, durante e ao terminar
│   └── placar.py         o que deu certo e errado nas demonstrações
└── testes/
    ├── __init__.py       vazio (faz da pasta um pacote de testes)
    ├── test_kit.py       17 testes (v1.0)
    └── test_v11.py       12 testes (v1.1)
```

## 4. Passos

### Passo 1 — Criar as pastas

- **Objetivo:** ter o esqueleto do pacote e dos testes.
- **Quem faz:** 🧠 você (ou 🤖 a sua IA).

```bash
mkdir -p ~/projetos/skydive/skydive ~/projetos/skydive/testes
cd ~/projetos/skydive
touch testes/__init__.py
```

- **Conferência:** `ls skydive testes` → mostra `testes/__init__.py` e a pasta `skydive` vazia.

### Passo 2 — Os dados do lançamento

- **Objetivo:** guardar num lugar só tudo o que a fonte disse, com `None` (ou ausência) quando ela não disse. Nenhuma outra peça escreve número solto.
- **Quem faz:** 🧠 você, lendo as fontes; 🤖 a IA pode digitar.
- **Prompt para o Claude Code/Codex:**

```text
Crie skydive/dados.py (só biblioteca padrão) com os números oficiais do lançamento do Skydive, da OpenAI, 14/12/2026:
horas por semana na velocidade padrão se toda a franquia for para o Skydive (pro100: 5, pro200: 10, pro500: 25);
planos com acesso (pro100, pro200, pro500, business-premium) e sem acesso (free, go, plus); regiões onde o Pro fica
de fora (EEE, Reino Unido, Suíça); velocidade (17x resposta padrão, 26x Fastest, OSWorld 2.1 de 11 para 2 minutos);
plataforma (Mac; Windows "em breve"); e as regras de segurança oficiais em frases curtas. Docstring com as fontes.
Não invente número que a fonte não deu (Business Premium não tem horas publicadas).
```

- **Arquivo `skydive/dados.py`:**

```python
# arquivo: skydive/dados.py
"""Números oficiais do lançamento do Skydive (OpenAI, 14/12/2026).

Fontes: anúncio da OpenAI (openai.com/index/meet-skydive e o post "Meet Skydive" na comunidade de
desenvolvedores), MacRumors e SiliconANGLE de 14/12/2026. Os números de velocidade são da própria
OpenAI (teste interno), não de teste independente. Só entra aqui o que a fonte diz; o resto fica None.
"""

DATA_LANCAMENTO = "2026-12-14"

# Horas por semana se TODA a franquia do plano for para o Skydive, na velocidade padrão (Default).
# Fonte: estimativa da OpenAI citada pela MacRumors. A velocidade Fastest gasta mais (só no Pro 500).
HORAS_SEMANA_PADRAO = {
    "pro100": 5.0,
    "pro200": 10.0,
    "pro500": 25.0,
}

# Velocidade Fastest (só no Pro 500): estimativa da OpenAI mostrada no material de lançamento ("Your weekly
# allowance — Pro 500 — Default / Fastest") e repetida nas primeiras demonstrações publicadas.
HORAS_SEMANA_FASTEST = {
    "pro500": 2.7,
}

PLANOS_COM_ACESSO =["pro100", "pro200", "pro500", "business-premium"]
PLANOS_SEM_ACESSO = ["free", "go", "plus"]

# Pro fica de fora nestas regiões no lançamento; Business Premium tem em todo lugar.
REGIOES_PRO_FORA = ["EEE (União Europeia + Islândia, Noruega, Liechtenstein)", "Reino Unido", "Suíça"]

VELOCIDADE = {
    "resposta_vezes_padrao": 17,   # tempo de resposta (ver e clicar) x computer use antigo
    "resposta_vezes_fastest": 26,
    "osworld_minutos_antes": 11,   # tarefa média no OSWorld 2.1, precisão parecida
    "osworld_minutos_skydive": 2,
}

PLATAFORMA = "ChatGPT para Mac (macOS). Windows: 'em breve', sem data."

SEGURANCA_OFICIAL = [
    "Mexer o mouse toma o controle de volta; Esc duas vezes ou o botão na tela param a sessão.",
    "Antes de enviar mensagem ou apagar arquivo de vez, ele pausa alguns segundos e pede revisão.",
    "Imagens da tela, vídeo e áudio não são salvos; transcrição, resumo da tela e registro das ações "
    "podem ser guardados se a checagem de segurança acusar algo.",
    "Ouvir conta na franquia: o tempo em que ele só escuta também gasta.",
]
```

- **Arquivo `skydive/__init__.py`:**

```python
# arquivo: skydive/__init__.py
"""Kit Skydive (INEMA): calculadora de franquia, decisão tela × código, checagem de riscos e pedidos prontos."""

__version__ = "1.1.0"
```

- **Conferência:** `python3 -c "from skydive import dados; print(dados.HORAS_SEMANA_PADRAO)"` → `{'pro100': 5.0, 'pro200': 10.0, 'pro500': 25.0}`

### Passo 3 — A calculadora de horas

- **Objetivo:** dado o plano, as horas por dia, os dias por semana e a velocidade, dizer quanto da franquia isso gasta, avisar a partir de 50% e de 100% e, se estourar, dizer quantas horas faltam.
- **Quem faz:** 🤖 a IA escreve; ⚙️ o kit calcula.
- **Prompt:**

```text
Crie skydive/horas.py com calcular(plano, horas_dia, dias_semana, velocidade="padrao") -> dict e texto(dict) -> str. Use dados.py.
Plano sem acesso (free, go, plus) ou desconhecido: levante uma subclasse de ValueError com a mensagem. Horas < 0 ou
dias fora de 0..7: ValueError. Plano sem horas publicadas (business-premium): percentual None e aviso "confira no
aplicativo". Velocidade "padrao" ou "fastest" (só no Pro 500; fora dele, PlanoInvalido). Senão: percentual, sobra e
aviso (>=100% estoura; >=50% come metade; senão cabe, lembrando que ouvir conta). texto() mostra "faltam: X h" se estourar.
```

- **Arquivo `skydive/horas.py`:**

```python
# arquivo: skydive/horas.py
"""Calculadora: quanto da franquia semanal o seu uso de Skydive gasta."""

from .dados import HORAS_SEMANA_FASTEST, HORAS_SEMANA_PADRAO, PLANOS_COM_ACESSO, PLANOS_SEM_ACESSO

VELOCIDADES = ("padrao", "fastest")


class PlanoInvalido(ValueError):
    pass


def calcular(plano: str, horas_dia: float, dias_semana: int, velocidade: str = "padrao") -> dict:
    plano = plano.strip().lower()
    velocidade = velocidade.strip().lower()
    if velocidade not in VELOCIDADES:
        raise ValueError(f"velocidade: {', '.join(VELOCIDADES)}")
    if velocidade == "fastest" and plano in PLANOS_COM_ACESSO and plano not in HORAS_SEMANA_FASTEST:
        raise PlanoInvalido("a velocidade Fastest só existe no Pro 500")
    if horas_dia < 0 or not 0 <= dias_semana <= 7:
        raise ValueError("horas por dia >= 0 e dias por semana entre 0 e 7")
    if plano in PLANOS_SEM_ACESSO:
        raise PlanoInvalido(f"o plano {plano} não tem Skydive no lançamento (só Pro e Business Premium)")
    if plano not in PLANOS_COM_ACESSO:
        raise PlanoInvalido(f"plano desconhecido: {plano}. Use: {', '.join(PLANOS_COM_ACESSO)}")
    uso = round(horas_dia * dias_semana, 2)
    tabela = HORAS_SEMANA_FASTEST if velocidade == "fastest" else HORAS_SEMANA_PADRAO
    franquia = tabela.get(plano)
    r = {"plano": plano, "velocidade": velocidade, "uso_horas_semana": uso, "franquia_horas_semana": franquia}
    if franquia is None:
        r["percentual"] = None
        r["aviso"] = "a OpenAI não publicou as horas deste plano; confira no aplicativo"
        return r
    pct = round(100 * uso / franquia, 1) if franquia else None
    r["percentual"] = pct
    r["sobra_horas"] = round(franquia - uso, 2)
    if pct is not None and pct >= 100:
        r["aviso"] = "estoura a franquia inteira (e ela é a mesma do ChatGPT e do Codex)"
    elif pct is not None and pct >= 50:
        r["aviso"] = "come metade ou mais da franquia que você também usa no ChatGPT e no Codex"
    else:
        r["aviso"] = "cabe, mas lembre: tempo só ouvindo também conta"
    return r


def texto(r: dict) -> str:
    linhas = [f"Plano: {r['plano']}", f"Seu uso: {r['uso_horas_semana']} h por semana"]
    if r["franquia_horas_semana"] is None:
        linhas.append("Franquia: não publicada")
    else:
        vel = "Fastest" if r.get("velocidade") == "fastest" else "padrão"
        linhas.append(f"Franquia (velocidade {vel}, tudo no Skydive): {r['franquia_horas_semana']} h por semana")
        s = r["sobra_horas"]
        resto = f"sobra: {s} h" if s >= 0 else f"faltam: {round(-s, 2)} h"
        linhas.append(f"Gasta: {r['percentual']}% · {resto}")
    linhas.append(f"Atenção: {r['aviso']}")
    return "\n".join(linhas)
```

- **Conferência:** `python3 -c "from skydive import horas; print(horas.calcular('pro100', 1, 5)['percentual'])"` → `100.0`

### Passo 4 — O decisor

- **Objetivo:** cinco perguntas de sim ou não viram um caminho: código, Skydive ou você mesmo, com cuidados quando a tarefa é sensível.
- **Quem faz:** 🤖 a IA escreve; ⚙️ o kit decide.
- **Prompt:**

```text
Crie skydive/decidir.py com decidir(tem_api, repete, sensivel, so_tela, aprender) -> dict e texto(dict).
Regra: tem API/CLI/MCP e não quer aprender -> "codigo" (se repete, diga que vira script); quer aprender -> "skydive";
só tela -> "skydive" (se repete, mande medir as horas antes); senão -> "voce". Se sensível e o caminho não é código,
acrescente 4 cuidados: olhar a tela (mouse retoma), nada de cartão/senha visível, desconfiar de texto estranho na
página (injeção pela tela), ler a pausa de revisão antes de enviar ou apagar.
```

- **Arquivo `skydive/decidir.py`:**

```python
# arquivo: skydive/decidir.py
"""Decide se uma tarefa vai para o Skydive (usar a tela) ou para código (API, CLI, MCP).

Regra: se existe caminho por código, ele é mais barato, mais rápido e deixa rastro. O Skydive brilha
onde só existe tela: sistema antigo, site sem API, tarefa de uma vez só, ensinar alguém a usar um programa.
"""

PERGUNTAS = [
    ("tem_api", "O programa ou site tem API, linha de comando (CLI) ou servidor MCP?"),
    ("repete", "Você vai repetir esta tarefa toda semana (ou mais)?"),
    ("sensivel", "A tarefa mexe com dinheiro, senha, envio para outras pessoas ou apagar dados?"),
    ("so_tela", "Só dá para fazer clicando na tela (sistema antigo, site sem exportação)?"),
    ("aprender", "Você quer aprender a usar o programa vendo alguém fazer?"),
]


def decidir(tem_api: bool, repete: bool, sensivel: bool, so_tela: bool, aprender: bool) -> dict:
    motivos = []
    if tem_api and not aprender:
        caminho = "codigo"
        motivos.append("existe API/CLI/MCP: código é mais rápido, mais barato e deixa rastro")
        if repete:
            motivos.append("tarefa que repete vira script ou agente uma vez e roda sozinha")
    elif aprender:
        caminho = "skydive"
        motivos.append("ensinar: ele circula onde clicar e você interrompe falando")
    elif so_tela:
        caminho = "skydive"
        motivos.append("só existe tela: é aqui que o computer use rápido vale a franquia")
        if repete:
            motivos.append("se repete muito, as horas somem rápido: meça com 'horas' antes")
    else:
        caminho = "voce"
        motivos.append("tarefa curta sem API: faça você mesmo ou use o Skydive se as mãos estiverem ocupadas")
    cuidados = []
    if sensivel and caminho != "codigo":
        cuidados += [
            "fique olhando a tela o tempo todo; mexer o mouse retoma o controle",
            "não deixe dado de cartão/senha visível em outra janela",
            "desconfie de texto estranho na página: pode ser injeção pela tela",
            "leia a pausa de revisão antes de qualquer envio ou exclusão",
        ]
    return {"caminho": caminho, "motivos": motivos, "cuidados": cuidados}


NOMES = {"codigo": "CÓDIGO (API, CLI ou MCP)", "skydive": "SKYDIVE (usar a tela)", "voce": "VOCÊ MESMO"}


def texto(r: dict) -> str:
    out = [f"Caminho: {NOMES[r['caminho']]}"]
    out += [f"  - {m}" for m in r["motivos"]]
    if r["cuidados"]:
        out.append("Cuidados (tarefa sensível):")
        out += [f"  - {c}" for c in r["cuidados"]]
    return "\n".join(out)
```

- **Conferência:** `python3 -c "from skydive import decidir; print(decidir.decidir(True, True, False, False, False)['caminho'])"` → `codigo`

### Passo 5 — A checagem do pedido

- **Objetivo:** achar no texto do pedido os 6 riscos (dinheiro, envio, apagar, senha, conta, web) e dar o nível.
- **Quem faz:** 🤖 a IA escreve; ⚙️ o kit confere.
- **Prompt:**

```text
Crie skydive/checklist.py com checar(pedido) -> dict e texto(dict). Normalize o texto (minúsculas, sem acento) e
procure 6 grupos por expressão regular: dinheiro, envio, apagar, senha, conta (autorizar app, conectar conta,
integração, permissão), web (site, link, e-mail, caixa de entrada).
Cada achado traz um conselho curto. Nível: alto se dinheiro, senha, apagar ou conta; médio se só outros; baixo se nada.
texto() sempre termina com as regras de segurança de dados.py.
```

- **Arquivo `skydive/checklist.py`:**

```python
# arquivo: skydive/checklist.py
"""Checagem do pedido antes de falar com o Skydive: acha o que é arriscado no que você vai pedir."""

import re
import unicodedata

from .dados import SEGURANCA_OFICIAL

RISCOS = [
    ("dinheiro", r"\b(pag(ar|amento|ue)|pix|transfer|boleto|compr(ar|a)|cartao|banco|fatura)\w*",
     "envolve dinheiro: confira valor e destinatário você mesmo antes de confirmar"),
    ("envio", r"\b(envi(ar|a|e)|mand(ar|a|e)|respond(er|a|e)|post(ar|e|a)|public(ar|a|e)|send)\w*",
     "manda algo para outras pessoas: leia o texto final na pausa de revisão"),
    ("apagar", r"\b(apag(ar|a|ue)|exclu(ir|a|i)|delet\w*|limp(ar|a|e)|esvazi\w*|remov\w*)",
     "apaga coisas: peça para mover para a lixeira, nunca excluir de vez"),
    ("senha", r"\b(senha|login|token|chave|credencia\w*|2fa|codigo de verificacao)",
     "mexe com senha: digite você; não deixe senha aparecer na tela"),
    ("conta", r"\b(autoriz\w*|conect(ar|a|e)\w*|integra\w*|permiss\w*|oauth|confi(o|ar) (neste|nesse) app)",
     "autoriza app ou conecta conta: leia a tela de autorização você mesmo antes de aceitar"),
    ("web", r"\b(site|link|navegador|safari|chrome|pagina|e-?mail|inbox|caixa de entrada)",
     "lê páginas ou e-mails: texto escondido pode tentar dar ordens (injeção pela tela)"),
]


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def checar(pedido: str) -> dict:
    p = _norm(pedido)
    achados = [{"risco": nome, "conselho": conselho} for nome, rx, conselho in RISCOS if re.search(rx, p)]
    nivel = "alto" if any(a["risco"] in ("dinheiro", "senha", "apagar", "conta") for a in achados) else (
        "medio" if achados else "baixo")
    return {"pedido": pedido, "nivel": nivel, "achados": achados}


def texto(r: dict) -> str:
    out = [f"Pedido: {r['pedido']}", f"Risco: {r['nivel'].upper()}"]
    for a in r["achados"]:
        out.append(f"  [{a['risco']}] {a['conselho']}")
    out.append("Sempre (regras da OpenAI):")
    out += [f"  - {s}" for s in SEGURANCA_OFICIAL]
    return "\n".join(out)
```

- **Conferência:** `python3 -c "from skydive import checklist; print(checklist.checar('pagar o boleto')['nivel'])"` → `alto`

### Passo 6 — Os pedidos prontos

- **Objetivo:** frases curtas em português, por tema, cada uma com o resultado e o limite.
- **Quem faz:** 🧠 você escolhe os temas do seu dia; 🤖 a IA escreve.
- **Arquivo `skydive/comandos.py`:**

```python
# arquivo: skydive/comandos.py
"""Pedidos prontos para falar ou digitar no Skydive, por tema. Curto, com o resultado esperado e o limite."""

COMANDOS = {
    "agenda": [
        "Abre a minha agenda e me diz o que tenho amanhã de manhã.",
        "Acha um horário livre de 30 minutos na quinta e cria 'revisão do projeto', sem convidar ninguém.",
    ],
    "email": [
        "Resume os e-mails não lidos de hoje em 5 linhas, do mais urgente para o menos.",
        "Abre o e-mail da Ana sobre o orçamento e escreve um rascunho de resposta. Não envia.",
    ],
    "planilha": [
        "Copia a tabela desta página para uma planilha nova, uma coluna por campo.",
        "Nesta planilha, destaca em amarelo as linhas com valor acima de mil.",
    ],
    "aprender": [
        "Estou aprendendo este programa: me mostra onde clico para exportar em PDF e circula o botão.",
        "Faz devagar: me explica cada passo antes de clicar.",
    ],
    "dev": [
        "Abre o app que está rodando em localhost:3000, faz o cadastro com dados de teste e me diz o que quebrou.",
        "No console da nuvem, acha o serviço que mais gastou este mês e me mostra o gráfico. Não muda nada.",
    ],
    "dados": [
        "Abre as estatísticas dos meus posts dos últimos 14 dias, exporta em CSV e cola no documento aberto, "
        "ordenado por impressões.",
        "Monta uma planilha com os meus últimos 5 vídeos: título, link e visualizações. Colore do mais visto ao menos.",
    ],
    "edicao-voz": [
        "No editor de vídeo, põe o cursor em 15 minutos e 50 segundos e corta ali.",
        "Sobe a saturação para 130. Não gostei, volta. Exporta com o nome 'versao-2'.",
        "Acha a cena em que a pessoa está no palco e para nela. Eu confiro antes de cortar.",
    ],
    "agentes": [
        "Abre o Codex e pede para ele rodar os testes deste projeto; me avisa quando terminar.",
        "Escreve no ChatGPT um pedido para resumir este PDF em 10 tópicos e cola a resposta na nota aberta.",
    ],
    "sistema-antigo": [
        "Neste sistema, copia os 10 primeiros pedidos da lista para a planilha aberta ao lado.",
    ],
}

REGRA = "Termine pedidos sensíveis com 'não envia' ou 'não apaga': você confirma depois, olhando."


def listar(tema=None) -> dict:
    if tema:
        if tema not in COMANDOS:
            raise ValueError(f"tema desconhecido: {tema}. Use: {', '.join(COMANDOS)}")
        return {"temas": {tema: COMANDOS[tema]}, "regra": REGRA}
    return {"temas": COMANDOS, "regra": REGRA}


def texto(r: dict) -> str:
    out = []
    for tema, itens in r["temas"].items():
        out.append(f"[{tema}]")
        out += [f"  · {i}" for i in itens]
    out.append(f"Regra: {r['regra']}")
    return "\n".join(out)
```

- **Conferência:** `python3 -c "from skydive import comandos; print(sum(len(v) for v in comandos.COMANDOS.values()))"` → `18`

### Passo 6b — O preparo

- **Objetivo:** uma lista do que fazer antes de ligar o Skydive, durante e ao terminar.
- **Quem faz:** 🧠 você escolhe os itens; 🤖 a IA escreve.
- **Prompt:**

```text
Crie skydive/preparo.py com três listas: ANTES (pares id, passo: app atualizado, permissões do macOS de controle e
gravação de tela, fechar o que é pessoal, escolher a velocidade, mouse mais lento para aprender, checar o pedido),
DURANTE (os freios) e DEPOIS (parar a escuta no ícone da onda, conferir o resultado). lista() -> dict e texto(dict).
```

- **Arquivo `skydive/preparo.py`:**

```python
# arquivo: skydive/preparo.py
"""Lista de preparo: o que fazer antes de ligar o Skydive e ao terminar."""

ANTES = [
    ("app", "Atualize o app do ChatGPT para Mac (chatgpt.com/download). O botão do Skydive fica no canto inferior "
            "esquerdo, perto do perfil; se não aparecer, feche e abra o app (a liberação é gradual)."),
    ("permissoes", "Dê ao app as permissões que o macOS pede: controle do dispositivo e gravação de tela. "
                   "Sem elas ele não vê nem clica."),
    ("privacidade", "Feche o que é pessoal: ele vê a tela inteira. Banco, conversa privada e senha fora da vista."),
    ("velocidade", "Escolha a velocidade: a padrão rende cerca de 10 vezes mais horas que a Fastest no Pro 500 "
                   "(25 h × 2,7 h por semana)."),
    ("mouse", "Para aprender onde ele clica, deixe a velocidade do mouse do Skydive mais lenta nas configurações."),
    ("pedido", "Rode 'checar' no que vai pedir e termine os pedidos sensíveis com 'não envia' ou 'não apaga'."),
]

DURANTE = [
    "Mexer o mouse toma o controle; quando você para, ele continua.",
    "Esc duas vezes ou o botão na tela param a sessão.",
    "Na pausa de revisão (enviar mensagem, apagar de vez), leia antes de deixar seguir.",
    "Senha você digita; tela de autorização de app você lê.",
]

DEPOIS = [
    "Pare a escuta (o ícone da onda): ligado, ele continua ouvindo e gastando a franquia mesmo em silêncio.",
    "Confira o que ele fez antes de usar o resultado (cena escolhida, planilha, rascunho).",
]


def lista() -> dict:
    return {"antes": [{"id": i, "passo": p} for i, p in ANTES], "durante": DURANTE, "depois": DEPOIS}


def texto(r: dict) -> str:
    out = ["ANTES de ligar:"]
    out += [f"  [ ] {i['passo']}" for i in r["antes"]]
    out.append("DURANTE:")
    out += [f"  - {d}" for d in r["durante"]]
    out.append("AO TERMINAR:")
    out += [f"  [ ] {d}" for d in r["depois"]]
    return "\n".join(out)
```

- **Conferência:** `python3 -m skydive preparo | head -1` → `ANTES de ligar:`

### Passo 6c — O placar

- **Objetivo:** guardar o que o Skydive já fez e não fez nas demonstrações publicadas, para calibrar a expectativa. Não é teste seu: não chame de benchmark.
- **Quem faz:** 🧠 você assiste às demonstrações e anota; 🤖 a IA escreve.
- **Prompt:**

```text
Crie skydive/placar.py com PLACAR: lista de (tema, tarefa, resultado, nota), resultado em funcionou, com ajuda, lento,
falhou ou não faz. listar(resultado=None) filtra (resultado inválido levanta ValueError), ordena pelo resultado e
devolve itens, contagem por resultado e uma lição de uma linha. texto(dict).
```

- **Arquivo `skydive/placar.py`:**

```python
# arquivo: skydive/placar.py
"""Placar do que o Skydive já fez nas demonstrações publicadas na semana do lançamento (dez/2026).

Não são testes nossos: são o que apareceu nas primeiras demonstrações públicas (da OpenAI e de quem já tinha
acesso). Servem para calibrar a expectativa, não como benchmark.
"""

PLACAR = [
    ("jogo", "Partida de StarCraft 2 contra o computador no nível fácil, com ordens por voz no meio",
     "funcionou", "venceu sem ninguém tocar no mouse nem no teclado; contra o fácil, não prova nível alto"),
    ("dados", "Puxar 14 dias de estatísticas de posts, exportar em CSV, ordenar e colar num documento",
     "funcionou", "rápido"),
    ("dados", "Montar planilha com os últimos 5 vídeos de um canal, com visualizações, e colorir",
     "funcionou", "conferir se são mesmo os últimos"),
    ("criativo", "Pintar a Noite Estrelada num app de desenho no navegador",
     "lento", "saiu, mas devagar e simples"),
    ("criativo", "Achar no meio de um vídeo a cena de uma pessoa no palco",
     "com ajuda", "errou a primeira; acertou depois de orientado"),
    ("aprender", "Apontar com seta a ferramenta certa no Photoshop e explicar o passo",
     "funcionou", "demonstração da OpenAI"),
    ("acessibilidade", "Editar vídeo no Premiere só com a voz (cortar, saturação, exportar)",
     "funcionou", "demonstração da OpenAI com um editor que não usa mais o teclado"),
    ("contas", "Conectar contas de redes num painel",
     "com ajuda", "parava nas telas de login e autorização: quem confirma é a pessoa"),
    ("agentes", "Escrever pedidos para outro agente (ChatGPT/Codex) e acompanhar",
     "funcionou", "ele digita no chat por você"),
    ("jogo", "Jogo de tiro e direção em 3D (Cyberpunk): achar um carro e dirigir até o destino",
     "falhou", "se perdeu no movimento 3D rápido"),
    ("voz", "Responder por voz",
     "não faz", "nas demonstrações ele responde agindo e escrevendo, não falando"),
]

ORDEM = {"funcionou": 0, "com ajuda": 1, "lento": 2, "falhou": 3, "não faz": 4}


def listar(resultado=None) -> dict:
    itens = [{"tema": t, "tarefa": a, "resultado": r, "nota": n} for t, a, r, n in PLACAR]
    if resultado:
        if resultado not in ORDEM:
            raise ValueError(f"resultado: {', '.join(ORDEM)}")
        itens = [i for i in itens if i["resultado"] == resultado]
    itens.sort(key=lambda i: ORDEM[i["resultado"]])
    contagem = {k: sum(1 for _, _, r, _ in PLACAR if r == k) for k in ORDEM}
    return {"itens": itens, "contagem": contagem,
            "licao": "Vai bem em clicar, organizar e ensinar na tela; tropeça em movimento 3D rápido; "
                     "login e autorização seguem com você."}


def texto(r: dict) -> str:
    out = [f"[{i['resultado']}] {i['tarefa']} — {i['nota']}" for i in r["itens"]]
    out.append("Placar: " + " · ".join(f"{k} {v}" for k, v in r["contagem"].items()))
    out.append(f"Lição: {r['licao']}")
    return "\n".join(out)
```

- **Conferência:** `python3 -m skydive placar | tail -2 | head -1` → `Placar: funcionou 6 · com ajuda 2 · lento 1 · falhou 1 · não faz 1`

### Passo 7 — A linha de comando

- **Objetivo:** `python3 -m skydive <comando>` com `--json`, e código de saída 2 quando a entrada é inválida.
- **Quem faz:** 🤖 a IA escreve.
- **Arquivo `skydive/__main__.py`:**

```python
# arquivo: skydive/__main__.py
"""Kit Skydive — uso: python3 -m skydive <comando>

  horas    --plano pro100 --horas-dia 1 --dias 5 [--velocidade fastest]   quanto da franquia semanal você gasta
  decidir  [--tem-api] [--repete] [--sensivel] [--so-tela] [--aprender]   Skydive ou código?
  checar   "o que você vai pedir"                     riscos do pedido antes de falar
  preparo                                             o que fazer antes de ligar e ao terminar
  placar   [funcionou|"com ajuda"|lento|falhou|"não faz"]   o que já deu certo e errado nas demonstrações
  comandos [tema]                                     pedidos prontos em português, por tema
  fatos                                               os números oficiais do lançamento
"""

import argparse
import json
import sys

from . import checklist, comandos, dados, decidir, horas, placar, preparo


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="python3 -m skydive", description="Kit Skydive (INEMA)")
    ap.add_argument("--json", action="store_true", help="saída em JSON")
    sub = ap.add_subparsers(dest="cmd", required=True)

    h = sub.add_parser("horas")
    h.add_argument("--plano", required=True)
    h.add_argument("--horas-dia", type=float, required=True)
    h.add_argument("--dias", type=int, default=5)
    h.add_argument("--velocidade", default="padrao", help="padrao ou fastest (só Pro 500)")

    d = sub.add_parser("decidir")
    for k in ("tem-api", "repete", "sensivel", "so-tela", "aprender"):
        d.add_argument(f"--{k}", action="store_true")

    c = sub.add_parser("checar")
    c.add_argument("pedido")

    sub.add_parser("preparo")
    pl = sub.add_parser("placar")
    pl.add_argument("resultado", nargs="?")

    m = sub.add_parser("comandos")
    m.add_argument("tema", nargs="?")

    sub.add_parser("fatos")

    a = ap.parse_args(argv)
    try:
        if a.cmd == "horas":
            r = horas.calcular(a.plano, a.horas_dia, a.dias, a.velocidade); t = horas.texto(r)
        elif a.cmd == "decidir":
            r = decidir.decidir(a.tem_api, a.repete, a.sensivel, a.so_tela, a.aprender); t = decidir.texto(r)
        elif a.cmd == "checar":
            r = checklist.checar(a.pedido); t = checklist.texto(r)
        elif a.cmd == "preparo":
            r = preparo.lista(); t = preparo.texto(r)
        elif a.cmd == "placar":
            r = placar.listar(a.resultado); t = placar.texto(r)
        elif a.cmd == "comandos":
            r = comandos.listar(a.tema); t = comandos.texto(r)
        else:
            r = {k: getattr(dados, k) for k in ("DATA_LANCAMENTO", "HORAS_SEMANA_PADRAO", "PLANOS_COM_ACESSO",
                                                 "HORAS_SEMANA_FASTEST", "PLANOS_SEM_ACESSO", "REGIOES_PRO_FORA", "VELOCIDADE",
                                                 "PLATAFORMA", "SEGURANCA_OFICIAL")}
            t = json.dumps(r, ensure_ascii=False, indent=2)
    except ValueError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- **Conferência:**
  - `python3 -m skydive horas --plano pro100 --horas-dia 1 --dias 5` → termina com `Atenção: estoura a franquia inteira (e ela é a mesma do ChatGPT e do Codex)`
  - `python3 -m skydive horas --plano plus --horas-dia 1; echo $?` → `erro: o plano plus não tem Skydive…` e `2`
  - `python3 -m skydive checar "manda um email para o cliente e apaga os antigos"` → `Risco: ALTO`

### Passo 8 — Os testes

- **Objetivo:** travar o comportamento: cada número da fonte e cada regra do decisor e da checagem têm um teste.
- **Quem faz:** 🤖 a IA escreve; ⚙️ o `unittest` roda.
- **Arquivos:** `testes/test_kit.py` (101 linhas) e `testes/test_v11.py` (12 testes), no repositório. Os 29 testes:
  - **Horas (5):** Pro 100 com 1 h × 5 dias = 100% e "estoura"; Pro 500 cabe (20%, sobra 20 h; o nome com maiúscula funciona); Business Premium sem número publicado; Plus levanta `PlanoInvalido`; horas negativas e 8 dias levantam `ValueError`.
  - **Decidir (4):** API → código; só tela + sensível → Skydive com cuidados; aprender vence API; nada → você.
  - **Checar (4):** pagamento → alto; envio → médio; "Exclui" com maiúscula ainda dá alto; tarefa simples → baixo.
  - **Comandos (1):** tema existente devolve pedidos; tema inexistente levanta erro.
  - **CLI (3):** `--json horas` devolve 100% no Pro 200 com 2 h × 5; erro sai com 2; `fatos` traz `pro500`.
  - **v1.1 (12):** Pro 500 Fastest com 1 h × 5 estoura (2,7 h); Fastest fora do Pro 500 e velocidade inválida dão erro; padrão continua 25 h; autorizar app → alto com o risco `conta`; preparo tem permissões e "pare a escuta"; placar filtra "falhou", soma a contagem e recusa resultado inválido; temas `dados`, `edicao-voz`, `agentes`; CLI com `--velocidade fastest`, `preparo` e `placar`.

O trecho que mostra o jeito de testar a linha de comando sem abrir outro processo:

```python
class Cli(unittest.TestCase):
    def rodar(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli.main(list(args))
        return code, buf.getvalue()
```

```bash
curl -fsSL https://raw.githubusercontent.com/inematds/skydive/main/testes/test_kit.py -o testes/test_kit.py
curl -fsSL https://raw.githubusercontent.com/inematds/skydive/main/testes/test_v11.py -o testes/test_v11.py
python3 -m unittest discover -s testes -t .
```

- **Conferência:** → `Ran 29 tests in 0.00Xs` e `OK`

## 5. Agendamento e monitoramento

Não há agendamento: o kit roda quando você pede, em menos de um segundo, e não grava arquivo nem log. O que muda com o tempo são os **números da OpenAI** (horas, planos, regiões, Windows) e as **demonstrações** do placar. Para não ficar com dado velho:

- quando a OpenAI publicar mudança, edite só `skydive/dados.py`, ajuste o teste que trava aquele número e rode `python3 -m unittest discover -s testes -t .`;
- a data do lançamento fica em `DATA_LANCAMENTO`; `python3 -m skydive fatos` mostra tudo o que o kit está usando.

## 6. Quando der errado

| Sintoma | Causa | Correção |
|---|---|---|
| `No module named skydive` | rodou fora da pasta do projeto | `cd ~/projetos/skydive` antes do `python3 -m skydive` |
| `ModuleNotFoundError` nos testes | rodou `unittest` sem `-t .` | `python3 -m unittest discover -s testes -t .` |
| `erro: plano desconhecido` | nome do plano escrito de outro jeito (ex.: `pro 100`) | use `pro100`, `pro200`, `pro500` ou `business-premium` |
| a checagem não achou um risco óbvio | ela procura palavras; o pedido usou outra | acrescente a palavra no grupo certo de `RISCOS` em `checklist.py` e um teste |

## 7. Próximos passos

- **Outros planos ou números:** quando a OpenAI publicar as horas do Business Premium (ou da Fastest em outro plano), acrescente em `dados.py` e um teste.
- **Placar novo:** demonstração nova vira uma linha em `PLACAR`, com o resultado honesto (funcionou, com ajuda, lento, falhou, não faz).
- **Seus temas:** acrescente em `COMANDOS` os pedidos que você usa toda semana (sempre com o limite no fim: "não envia", "não apaga").
- **Outro produto de computer use:** a estrutura (dados com fonte + uma peça por pergunta + linha de comando + testes) serve para qualquer ferramenta que gaste franquia e aja na tela.
