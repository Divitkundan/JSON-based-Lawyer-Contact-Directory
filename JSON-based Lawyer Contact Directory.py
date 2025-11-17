# Made By Divit Kundan
import json

lawyers = json.load(open("lawyers.json"))

city = input("City: ").lower()
spec = input("Specialization: ").lower()

results = [l for l in lawyers if city in l["city"].lower() and spec in l["specialization"].lower()]

print("\nLawyers Found:")
for r in results:
    print("-", r["name"])
