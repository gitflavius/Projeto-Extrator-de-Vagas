"""
Buscador de vagas - Dev Jr/Pleno Full Stack
Puxa vagas de LinkedIn, Indeed e Google Jobs de uma vez só,
filtra por palavra-chave do seu perfil e salva num Excel.

COMO USAR:
1. Instale a lib (uma vez só):
   pip install python-jobspy --break-system-packages

2. Rode o script:
   python buscar_vagas.py

3. Abra o arquivo "vagas_encontradas.xlsx" gerado na mesma pasta.

Rode 1x por dia (ou 2x, manhã e tarde) - vagas de dev viram "velhas" rápido,
quanto antes você aplicar depois da publicação, maior a chance de retorno.
"""

from jobspy import scrape_jobs
import pandas as pd
from datetime import datetime

# ------------------------------------------------------------------
# CONFIGURAÇÃO - ajuste aqui conforme for testando o que traz mais resultado
# ------------------------------------------------------------------

# Termos de busca (rode o script várias vezes trocando isso, ou deixe a lista
# e o script busca todos e junta os resultados)
TERMOS_BUSCA = [
    # dev
    "desenvolvedor full stack",
    "desenvolvedor react",
    "desenvolvedor .net",
    "desenvolvedor python junior",
    "software engineer junior",
    # suporte / TI - pra ampliar o leque com urgência
    "analista de suporte tecnico",
    "suporte de ti",
    "analista de infraestrutura junior",
    "help desk",
    "técnico de suporte",
]

LOCALIZACAO = "Belo Horizonte, MG"
INCLUIR_REMOTO = True   # também busca vagas remotas, sem filtro de cidade
HORAS_ATRAS = 120       # janela mais ampla (5 dias) pra não perder vaga com urgência de vaga
RESULTADOS_POR_TERMO = 40

# Palavras-chave do SEU currículo, pra pontuar/priorizar vagas mais aderentes
# (dev + suporte/TI, já que você tem experiência nas duas frentes)
PALAVRAS_CHAVE_PERFIL = [
    "react", "javascript", "typescript", "node", ".net", "c#",
    "python", "mongodb", "sql", "docker", "azure", "aws",
    "scrapy", "selenium", "api rest", "restful", "scrum", "junior", "pleno",
    "suporte", "help desk", "helpdesk", "infraestrutura", "active directory",
    "erp", "service desk", "ti", "redes", "hardware", "sistemas"
]

# ------------------------------------------------------------------

def buscar():
    todas_vagas = []

    for termo in TERMOS_BUSCA:
        print(f"Buscando: {termo}...")
        try:
            vagas = scrape_jobs(
                site_name=["linkedin", "indeed", "google"],
                search_term=termo,
                google_search_term=f"{termo} vagas Belo Horizonte" if not INCLUIR_REMOTO else f"{termo} vagas remoto Brasil",
                location=LOCALIZACAO,
                results_wanted=RESULTADOS_POR_TERMO,
                hours_old=HORAS_ATRAS,
                country_indeed="Brazil",
                is_remote=INCLUIR_REMOTO,
                linkedin_fetch_description=True,
            )
            if vagas is not None and len(vagas) > 0:
                todas_vagas.append(vagas)
                print(f"  -> {len(vagas)} vagas encontradas")
            else:
                print("  -> nenhuma vaga encontrada")
        except Exception as e:
            print(f"  -> erro nessa busca: {e}")

    if not todas_vagas:
        print("\nNenhuma vaga encontrada em nenhuma busca. Tente aumentar HORAS_ATRAS.")
        return

    df = pd.concat(todas_vagas, ignore_index=True)

    # remove duplicadas (mesma vaga aparece em buscas diferentes)
    df = df.drop_duplicates(subset=["job_url"], keep="first")

    # calcula uma pontuação simples de aderência ao perfil
    def pontuar(row):
        texto = f"{row.get('title', '')} {row.get('description', '')}".lower()
        return sum(1 for palavra in PALAVRAS_CHAVE_PERFIL if palavra in texto)

    df["aderencia_perfil"] = df.apply(pontuar, axis=1)
    df = df.sort_values(by=["aderencia_perfil", "date_posted"], ascending=[False, False])

    # colunas mais úteis primeiro
    colunas_uteis = [
        "aderencia_perfil", "title", "company", "location", "date_posted",
        "job_type", "is_remote", "site", "job_url", "min_amount", "max_amount",
    ]
    colunas_finais = [c for c in colunas_uteis if c in df.columns] + \
                      [c for c in df.columns if c not in colunas_uteis]
    df = df[colunas_finais]

    nome_arquivo = "vagas_encontradas.xlsx"
    df.to_excel(nome_arquivo, index=False)

    print(f"\n{len(df)} vagas únicas salvas em '{nome_arquivo}'")
    print(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("Ordenado por aderência ao seu perfil (maior primeiro).")


if __name__ == "__main__":
    buscar()