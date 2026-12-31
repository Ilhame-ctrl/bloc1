Duree = int(input("Durée en secondes :"))
heures = Duree // 3600 
minutes = (Duree % 3600) // 60
secondes = Duree % 60
print(f"{heures} h {minutes} min {secondes} s")