import csv
from datetime import date, timedelta
 
ARQUIVO_SAIDA = "resumo_teste.csv"
DATA_INICIAL = date(2026, 1, 5)
QTD_DIAS = 4
VALOR_SIMETRICO = 100.00
 
PRIORIDADE_TIPO = {"CREDITO": 0, "DEBITO": 1}
 
 
def gerar_massa_simetrica(data_inicial, qtd_dias, valor):
    """Para cada dia, cria um par CREDITO/DEBITO de mesmo valor."""
    transacoes = []
    id_seq = 1
    for i in range(qtd_dias):
        dia = (data_inicial + timedelta(days=i)).isoformat()
        transacoes.append({"id": id_seq, "data": dia, "tipo": "CREDITO", "valor": valor})
        id_seq += 1
        transacoes.append({"id": id_seq, "data": dia, "tipo": "DEBITO", "valor": valor})
        id_seq += 1
    return transacoes
 
 
def ordenar_transacoes(transacoes):
    return sorted(
        transacoes,
        key=lambda t: (t["data"], PRIORIDADE_TIPO[t["tipo"]], -t["valor"]),
    )
 
 
def calcular_resumo_diario(transacoes):
    resumo = {}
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
    for dia in sorted(resumo):
        dados = resumo[dia]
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
 
 
def validar_resultado(resumo):
    sucesso = True
    print("\nValidação do teste simétrico (saldo esperado = 0.00):")
    for linha in resumo:
        status = "OK" if linha["saldo_diario"] == 0.00 else "FALHOU"
        if status == "FALHOU":
            sucesso = False
        print(f"  {linha['data']}: saldo = R$ {linha['saldo_diario']:.2f} -> {status}")
    return sucesso
 
 
def main():
    transacoes = gerar_massa_simetrica(DATA_INICIAL, QTD_DIAS, VALOR_SIMETRICO)
    transacoes_ordenadas = ordenar_transacoes(transacoes)
    resumo = calcular_resumo_diario(transacoes_ordenadas)
    salvar_csv(resumo, ARQUIVO_SAIDA)
 
    sucesso = validar_resultado(resumo)
    print(f"\n[RESULTADO FINAL] Teste automatizado: {'SUCESSO' if sucesso else 'FALHA'}")
    print(f"Resumo salvo em '{ARQUIVO_SAIDA}'.")
 
 
if __name__ == "__main__":
    main()