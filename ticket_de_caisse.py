article = input("Article :")
prix = float(input("Prix :"))
quantite = int(input("Quantité :"))
remise = float(input("remise en % :"))
Total = prix * quantite
montant_remise = Total*remise/100
apayer=Total - montant_remise
print(f"3 x {article}")
print(f"Total : {Total:.2f} DH")
print(f"Remise : {montant_remise:.2f} DH")
print(f"À payer : {apayer:.2f} DH")

