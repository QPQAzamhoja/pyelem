sotuvlar = [
  {"mijoz": "Ali", "mahsulot": "Klaviatura", "soni":2, "narx":250000},
  {"mijoz": "Vali", "mahsulot": "Sichqoncha", "soni":5, "narx":90000},
  {"mijoz": "Ali", "mahsulot": "Monitor", "soni":1, "narx":2100000},
]
#1
for sotuv in sotuvlar:
    sotuv["jami"] = sotuv["soni"] * sotuv["narx"]

print("1.Jami qoshilgan sotuvlar:")
for sotuv in sotuvlar:
    print(sotuv)
#2
mijozlar = {sotuv["mijoz"] for sotuv in sotuvlar}
print("\n2. Unikal mijozlar:")
print(mijozlar)
#3
jami_mijoz = {}

for sotuv in sotuvlar:
  ism = sotuv["mijoz"]
  jami_mijoz[ism] = jami_mijoz.get(ism, 0) + sotuv["jami"]

print("\n3. Mijoz boyicha jami")
print(jami_mijoz)
#4
saralangan = sorted(sotuvlar, key=lambda x: x["jami"] , reverse=True)
print("\n4. Jami boyicha saralangan")
for sotuv in saralangan:
  print(sotuv)
#5
qimmat = [sotuv for sotuv in sotuvlar if sotuv["jami"] > 500000]

print("\n5. 500 mingdan qimmat sotuvlar")
print(qimmat)
#6
mahsulotlar = {}

for sotuv in sotuvlar:
  nom = sotuv["mahsulot"]
  mahsulotlar[nom] = mahsulotlar.get(nom, 0) + sotuv["soni"]
print("\n6. Mahsulot boyicha sotilgan son:")
print(mahsulotlar)
