import csv
 
ARQUIVO_ENTRADA = "transacoes_brutas.csv"
ARQUIVO_SAIDA = "transacoes_ordenadas.csv"
 
PRIORIDADE_TIPO = {"CREDITO": 0, "DEBITO": 1}
 
 
def ler_transacoes(arquivo_entrada):
    with open(arquivo_entrada, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        transacoes = list(reader)
    for t in transacoes:
        t["valor"] = float(t["valor"])
        t["id"] = int(t["id"])
    return transacoes
 
 
def ordenar_transacoes(transacoes):
    return sorted(
        transacoes,
        key=lambda t: (t["data"], PRIORIDADE_TIPO[t["tipo"]], -t["valor"]),
    )
 
 
def salvar_csv(transacoes, arquivo_saida):
    with open(arquivo_saida, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "data", "tipo", "valor"])
        writer.writeheader()
        writer.writerows(transacoes)
 
 
def main():
    transacoes = ler_transacoes(ARQUIVO_ENTRADA)
    transacoes_ordenadas = ordenar_transacoes(transacoes)
    salvar_csv(transacoes_ordenadas, ARQUIVO_SAIDA)
    print(f"[OK] {len(transacoes_ordenadas)} transações ordenadas em '{ARQUIVO_SAIDA}'.")
 
 
if __name__ == "__main__":
    main()