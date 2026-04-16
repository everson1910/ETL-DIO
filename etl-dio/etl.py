import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = BASE_DIR / "saida.json"


users = [
    {
        "id": 1,
        "name": "Naruto",
        "account": {
            "number": "00001-1",
            "agency": "0001",
            "balance": 1500.0,
            "limit": 500.0
        },
        "card": {
            "number": "**** **** **** 1111",
            "limit": 1000.0
        },
        "news": []
    },
    {
        "id": 2,
        "name": "Hinata",
        "account": {
            "number": "00002-2",
            "agency": "0001",
            "balance": 2350.0,
            "limit": 800.0
        },
        "card": {
            "number": "**** **** **** 2222",
            "limit": 1500.0
        },
        "news": []
    },
    {
        "id": 3,
        "name": "Sasuke",
        "account": {
            "number": "00003-3",
            "agency": "0001",
            "balance": 980.0,
            "limit": 300.0
        },
        "card": {
            "number": "**** **** **** 3333",
            "limit": 700.0
        },
        "news": []
    }
]



def generate_marketing_message(user: dict) -> str:
    name = user["name"]
    balance = user["account"]["balance"]

    if balance >= 2000:
        return f"{name}, seus investimentos podem crescer ainda mais com planejamento inteligente!"
    if balance >= 1000:
        return f"{name}, investir hoje é um passo importante para fortalecer seu futuro financeiro!"
    return f"{name}, começar a investir agora pode ajudar você a conquistar mais segurança no futuro!"


for user in users:
    message = generate_marketing_message(user)
    user["news"].append({
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": message
    })


with OUTPUT_PATH.open("w", encoding="utf-8") as file:
    json.dump(users, file, indent=2, ensure_ascii=False)

print("ETL concluído com sucesso!")
print(f"Arquivo gerado: {OUTPUT_PATH}")
