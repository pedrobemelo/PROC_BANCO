import csv
from collections import OrderedDict
 
ARQUIVO_ENTRADA = "transacoes_ordenadas.csv"
ARQUIVO_SAIDA = "resumo_diario.csv"
 
 
def ler_transacoes(arquivo_entrada):
    with open(arquivo_entrada, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        transacoes = list(reader)
    for t in transacoes:
        t["valor"] = float(t["valor"])
    return transacoes
 
 
def calcular_resumo_diario(transacoes):
    resumo = OrderedDict()
    for t in transacoes:
        dia = t["data"]
        if dia not in resumo:
            resumo[dia] = {"qtd_operacoes": 0, "total_credito": 0.0, "total_debito": 0.0}
        resumo[dia]["qtd_operacoes"] += 1
        if t["tipo"] == "CREDITO":
            resumo[dia]["total_credito"] += t["valor"]
        else:
            resumo[dia]["total_debito"] += t["valor"]
 
    linhas = []
    for dia, dados in resumo.items():
        saldo = round(dados["total_credito"] - dados["total_debito"], 2)
        linhas.append({
            "data": dia,
            "qtd_operacoes": dados["qtd_operacoes"],
            "total_credito": round(dados["total_credito"], 2),
            "total_debito": round(dados["total_debito"], 2),
            "saldo_diario": saldo,
        })
    return linhas
 
 
def salvar_csv(linhas, arquivo_saida):
    campos = ["data", "qtd_operacoes", "total_credito", "total_debito", "saldo_diario"]
    with open(arquivo_saida, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(linhas)
 
 
def main():
    transacoes = ler_transacoes(ARQUIVO_ENTRADA)
    resumo = calcular_resumo_diario(transacoes)
    salvar_csv(resumo, ARQUIVO_SAIDA)
    print(f"[OK] Resumo diário calculado para {len(resumo)} dia(s) em '{ARQUIVO_SAIDA}'.")
    for linha in resumo:
        print(f"  {linha['data']}: {linha['qtd_operacoes']} op. | saldo = R$ {linha['saldo_diario']:.2f}")
 
 
if __name__ == "__main__":
    main()