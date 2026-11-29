"""Generate a realistic-ish sales dataset for a small Indian electronics + essentials store chain.
I made this myself because I couldn't find a clean free dataset that had the exact mess
(missing values, duplicate rows, weird date formats) I wanted to practise cleaning on.
Run: python generate_data.py  -> creates data/sales_data.csv
"""
import numpy as np, pandas as pd, os, random
np.random.seed(42); random.seed(42)
os.makedirs("data", exist_ok=True)
cities = ["Delhi","Mumbai","Bengaluru","Hyderabad","Pune","Srinagar","Jaipur","Lucknow"]
categories = {"Electronics": ["Headphones","Mobile Cover","USB Cable","Power Bank","Bluetooth Speaker"],
              "Groceries": ["Atta 10kg","Rice 5kg","Cooking Oil 1L","Tea 500g","Sugar 1kg"],
              "Clothing": ["T-Shirt","Jeans","Hoodie","Kurta","Jacket"],
              "Home": ["LED Bulb","Bedsheet","Pressure Cooker","Water Bottle","Wall Clock"]}
base_price = {"Headphones":1499,"Mobile Cover":399,"USB Cable":299,"Power Bank":1299,"Bluetooth Speaker":1999,
 "Atta 10kg":420,"Rice 5kg":550,"Cooking Oil 1L":180,"Tea 500g":260,"Sugar 1kg":45,
 "T-Shirt":699,"Jeans":1599,"Hoodie":1199,"Kurta":999,"Jacket":2499,
 "LED Bulb":199,"Bedsheet":899,"Pressure Cooker":1499,"Water Bottle":349,"Wall Clock":799}
rows=[]
dates = pd.date_range("2024-01-01","2024-12-31",freq="D")
for i in range(1,5001):
    cat = random.choice(list(categories)); prod = random.choice(categories[cat])
    qty = int(np.random.choice([1,1,1,2,2,3,4,5], p=[.45,.25,.12,.08,.05,.03,.01,.01]))
    price = base_price[prod]*round(random.uniform(0.9,1.15),2)
    discount = random.choice([0,0,0,5,10,15,20])
    rows.append({"order_id":f"ORD{i:05d}","order_date":random.choice(dates).strftime(random.choice(["%Y-%m-%d","%d-%m-%Y"])),
        "city":random.choice(cities),"category":cat,"product":prod,"quantity":qty,
        "unit_price":round(price,2),"discount_pct":discount,
        "payment_mode":random.choice(["UPI","UPI","Card","Cash","NetBanking"]),
        "customer_age":random.choice([None]+list(range(18,65)))})
df=pd.DataFrame(rows)
# deliberately add a few duplicates + messy rows so cleaning actually matters
df=pd.concat([df, df.sample(35, random_state=1)], ignore_index=True)
df.loc[df.sample(40, random_state=2).index,"quantity"]=np.nan
df.to_csv("data/sales_data.csv", index=False)
print(f"Saved data/sales_data.csv with {len(df)} rows (includes some duplicates/missing values on purpose)")
