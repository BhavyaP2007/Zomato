import requests
import pandas as pd
from pathlib import Path

root_dir = Path(__file__).parent
df = pd.read_csv(root_dir/"zomato.csv")

df["Currency_Code"] = df["Currency"].replace(
    {
        "Botswana Pula(P)":"BWP",
        "Brazilian Real(R$)":"BRL",
        "Dollar($)":"USD",
        "Emirati Diram(AED)":"AED",
        "Indian Rupees(Rs.)":"INR",
        "Indonesian Rupiah(IDR)":"IDR",
        'NewZealand($)': 'NZD',
        'Pounds(��)': 'GBP', 
        'Qatari Rial(QR)': 'QAR',
        'Rand(R)': 'ZAR',
        'Sri Lankan Rupee(LKR)': 'LKR',
        'Turkish Lira(TL)': 'TRY'
        }
    )
currency_codes = df["Currency_Code"].unique()
values = []
for i in currency_codes:
    url = f"https://open.er-api.com/v6/latest/{i}"
    response = requests.get(url)
    data = response.json()

    rate = data["rates"]["USD"]
    values.append(rate)
currencies = pd.DataFrame(data={
    "Currency_Code":currency_codes,
    "Value":values
})    
df.to_csv(root_dir/"zomato.csv",index=False)
currencies.to_csv(root_dir/"currency.csv",index=False)
    




