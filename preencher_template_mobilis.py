import csv
from datetime import datetime

INPUT_FILE = "FaturaExemplo.csv"
OUTPUT_FILE = "Template_cartaodecredito_mobilis.csv"

def parse_data(data_raw):
    data_raw = data_raw.strip()
    for fmt in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            data = datetime.strptime(data_raw, fmt)
            return data.strftime("%d/%m/%Y")
        except Exception:
            continue
    return data_raw

def converte_linha(row):
    data = row.get("Data de compra", "").strip()
    descricao = row.get("Descrição", "").strip()
    valor_rs = row.get("Valor (em R$)", "").replace(".", "").replace(",", ".").replace("R$", "").replace(" ", "")
    try:
        valor = float(valor_rs)
    except Exception:
        valor = 0.0
    categoria = row.get("Categoria", "").strip()
    return {
        "Data": parse_data(data),
        "Descrição": descricao,
        "Valor": valor,
        "Conta": "Cartão de Crédito",
        "Categoria": categoria
    }

def main():
    transacoes = []
    with open(INPUT_FILE, encoding="utf-8") as fin:
        leitor = csv.DictReader(fin, delimiter=";")
        for row in leitor:
            if not row.get("Data de compra", "").strip() or not row.get("Valor (em R$)", "").strip():
                continue
            transacao = converte_linha(row)
            transacoes.append(transacao)
    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as fout:
        campos = ["Data", "Descrição", "Valor", "Conta", "Categoria"]
        writer = csv.DictWriter(fout, fieldnames=campos, delimiter=";")
        writer.writeheader()
        for t in transacoes:
            writer.writerow(t)
    print(f"Arquivo '{OUTPUT_FILE}' gerado com sucesso!")

if __name__ == "__main__":
    main()
