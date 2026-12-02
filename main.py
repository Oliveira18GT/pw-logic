celsius = float(input("Temperatura em Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}ºC = {fahrenheit:.1f}ºF")

fahrenheit = float(input("Temperatura em Fahrenheit: "))
celsius = (fahrenheit - 32) / 1.8
print(f"{fahrenheit}ºF = {celsius:.1f}ºC")