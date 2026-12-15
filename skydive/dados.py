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
