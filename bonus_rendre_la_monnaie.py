montant_a_rendre = 473
Billets50 = montant_a_rendre // 50 #1
reste = montant_a_rendre % 50 #37
Billets20 = reste // 20 #1
reste = reste % 20 #17
Pieces10 = reste // 10 #1
reste = reste % 10 #7
Pieces5 = reste // 5 #1
reste = reste % 5 #2
Pieces2 = reste // 2 #1
reste = reste % 2 #0
Pieces1 = reste // 1 #0
print(f"Monnaie à rendre : 87")
print(f"Billets de 50 : {Billets50}")
print(f"Billets de 20 : {Billets20}")
print(f"Pièces de 10 : {Pieces10}")
print(f"Pièces de 5 : {Pieces5}")
print(f"Pièces de 2 : {Pieces2}")
print(f"Pièces de 1 : {Pieces1}")