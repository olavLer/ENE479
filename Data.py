import pandas as pd

df = pd.read_excel("biostat-total-omr.xlsx",sheet_name="Biomasse-prod-omr",header=5,usecols=["ÅR"," MÅNED_KODE"," PO_KODE"," PO_NAVN"," UTSETTSÅR"," BIOMASSE_KG"])

land = df[df[" PO_KODE"]=="(null)"]
print(land)
po = df[df[" PO_KODE"]!="(null)"]
print(po)
#print(df.head())
