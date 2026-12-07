# Automação de planilhas em Python — v1
# Projeto do plano de estudos (semanas 3 a 6).
# v1: lê um CSV de exemplo, valida cada linha e imprime um relatório simples.
# Só usa dados de exemplo (fictícios). Nunca dados reais de pessoal.

import csv

ARQUIVO_CSV = "pessoal-exemplo.csv"
DISP_VALIDOS = {"DST", "DBQ", "APS", "LTS", "AS"}


def main():
    print("=== Automação de planilhas — v1 ===")
    print(f"Lendo: {ARQUIVO_CSV}\n")

    total_linhas = 0
    erros = []
    avisos = []
    por_om = {}
    por_disp = {}
    nomes_vistos = set()

    with open(ARQUIVO_CSV, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            total_linhas += 1
            numero = total_linhas + 1  # +1 por causa do cabeçalho

            om = (linha.get("OM") or "").strip()
            posto = (linha.get("posto") or "").strip()
            nome = (linha.get("nome") or "").strip()
            disp = (linha.get("disp") or "").strip().upper()

            if not om:
                erros.append(f"linha {numero}: OM vazia")
            if not posto:
                erros.append(f"linha {numero}: posto vazio")
            if not nome:
                erros.append(f"linha {numero}: nome vazio")
            elif nome in nomes_vistos:
                avisos.append(f"linha {numero}: nome duplicado ({nome})")
            else:
                nomes_vistos.add(nome)

            if disp not in DISP_VALIDOS:
                erros.append(f"linha {numero}: DISP inválido ({disp or 'vazio'})")

            if om:
                por_om[om] = por_om.get(om, 0) + 1
            if disp:
                por_disp[disp] = por_disp.get(disp, 0) + 1

    print("Erros e avisos:")
    for erro in erros:
        print(f"  ERRO: {erro}")
    for aviso in avisos:
        print(f"  AVISO: {aviso}")
    if not erros and not avisos:
        print("  Nenhum erro ou aviso encontrado.")

    print("\nPor OM:")
    for om in sorted(por_om):
        print(f"  {om}: {por_om[om]}")

    print("\nPor DISP:")
    for disp in sorted(por_disp):
        print(f"  {disp}: {por_disp[disp]}")

    print(f"\nTotal de linhas lidas: {total_linhas}")
    print(f"Erros encontrados: {len(erros)}")
    print(f"Avisos encontrados: {len(avisos)}")


if __name__ == "__main__":
    main()
