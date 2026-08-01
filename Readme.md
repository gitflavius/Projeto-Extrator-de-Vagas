# Buscador de Vagas — Dev & Suporte TI

Script em Python que agrega vagas de LinkedIn, Indeed e Google Jobs de uma vez só,
pontua cada vaga por aderência ao perfil (dev full stack + suporte técnico/TI) e
exporta tudo pra uma planilha Excel ordenada.

Feito pra resolver o problema de vasculhar portal por portal manualmente durante
uma busca de emprego ativa.

## O que faz

- Busca simultânea em múltiplos termos (dev full stack, React, .NET, Python, suporte, help desk...)
- Junta resultados de LinkedIn, Indeed e Google Jobs numa lista só
- Remove vagas duplicadas
- Pontua cada vaga por quantas palavras-chave do perfil ela contém (React, Python, SQL, Active Directory etc.)
- Ordena por aderência + data de publicação (mais recente e mais relevante primeiro)
- Salva tudo em `vagas_encontradas.xlsx`

## Como usar

```bash
pip install -r requirements.txt
python buscar_vagas.py
```

O arquivo `vagas_encontradas.xlsx` é gerado na mesma pasta.

## Configuração

Os parâmetros de busca ficam no topo do `buscar_vagas.py`:

- `TERMOS_BUSCA` — lista de cargos/termos pesquisados
- `LOCALIZACAO` — cidade base da busca
- `INCLUIR_REMOTO` — inclui vagas remotas além da localização
- `HORAS_ATRAS` — janela de tempo (vagas publicadas nas últimas N horas)
- `PALAVRAS_CHAVE_PERFIL` — termos usados pra pontuar aderência ao seu perfil

Edite essas variáveis pra adaptar à sua própria busca.

## Stack

- [python-jobspy](https://github.com/Bunsly/JobSpy) — scraping agregado de portais de vaga
- pandas — processamento e ordenação dos dados
- openpyxl — exportação para Excel

## Aviso

Este script apenas **coleta e organiza vagas públicas** — não realiza candidatura
automatizada. Enviar candidaturas em massa de forma automatizada viola os termos
de uso da maioria dos portais (LinkedIn, Gupy) e pode resultar em banimento de conta.