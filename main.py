from energy import electricity_cost, energy_kwh

print("SolarPy v0.2")
kwh = energy_kwh(2000, 1.5)
cost = electricity_cost(kwh)
print(f"Бойлер: {kwh:.2f} кВт·год, {cost:.2f} грн")