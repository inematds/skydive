# CLAUDE.md — skydive (kit para usar o Skydive do ChatGPT)

- Repo `inematds/skydive` (público); autor de commit `inematds <inematds@gmail.com>`.
- Kit em Python puro, só biblioteca padrão, sem rede e sem IA. Testes: `python3 -m unittest discover -s testes -t .` (29).
- Todo número do Skydive mora em `skydive/dados.py`, com a fonte. Só entra o que a OpenAI (ou imprensa citando a
  OpenAI) publicou; o resto fica `None`/ausente. Velocidade (17×, 26×, OSWorld) é "segundo a OpenAI, teste interno".
- O placar (`placar.py`) é de "demonstrações publicadas", nunca testes nossos.
- Nunca dizer que testamos o Skydive. Não citar o autor do vídeo de referência nem o patrocinador dele.
- Guia: `guia/` (PT, `en/`, `es/`) pela skill `projetos-landing-guia`; corpo em `~/projetos/output/skydive-guia/`
  (`novo-guia.py skydive --monta` / `--idiomas`). Depois de todo `--idiomas`: `python3 ~/projetos/output/skydive-guia/acertos.py` e `--guarda` (exemplo em português, termos únicos EN/ES). Não editar `guia/*.html` à mão.
  Antes do push: `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/skydive` até PRONTO.
- Vídeo: a marca `<!-- VIDEO: … -->` fica até o explicavideo sair; aí entra o embed nos 3 idiomas + README.
- Mudou comando ou número → README (3 idiomas, "O processo, do início ao fim"), PLAYBOOK e testes no mesmo commit.
- Pages por GitHub Actions (`.github/workflows/pages.yml`); push que toca o workflow vai por SSH.
