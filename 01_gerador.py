import csv
import random
from datetime import date, timedelta
 
ARQUIVO_SAIDA = "transacoes_brutas.csv"
QTD_TRANSACOES = 40
DATA_INICIAL = date(2026, 1, 5)
QTD_DIAS = 4
 
 
def gerar_datas(data_inicial, qtd_dias):
    return [data_inicial + timedelta(days=i) for i in range(qtd_dias)]
 
 
def gerar_transacoes(qtd_transacoes, datas):
    transacoes = []
    for i in range(1, qtd_transacoes + 1):
        transacoes.append({
            "id": i,
            "data": random.choice(datas).isoformat(),
            "tipo": random.choice(["CREDITO", "DEBITO"]),
            "valor": round(random.uniform(10, 1000), 2),
        })
    # Embaralha para simular a chegada desordenada dos lançamentos
    random.shuffle(transacoes)
    return transacoes
 
 
def salvar_csv(transacoes, arquivo_saida):
    with open(arquivo_saida, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "data", "tipo", "valor"])
        writer.writeheader()
        writer.writerows(transacoes)
 
 
def main():
    datas = gerar_datas(DATA_INICIAL, QTD_DIAS)
    transacoes = gerar_transacoes(QTD_TRANSACOES, datas)
    salvar_csv(transacoes, ARQUIVO_SAIDA)
    print(f"[OK] {len(transacoes)} transações brutas geradas em '{ARQUIVO_SAIDA}'.")
 
 
if __name__ == "__main__":
    main()