dure_seconds =int(input("Durée en secondes : "))
hour = dure_seconds // 3600
rest = dure_seconds % 3600
minites = rest // 60
sec = rest % 60
print(f"{hour} h {minites:02d} min {sec:02d} s")