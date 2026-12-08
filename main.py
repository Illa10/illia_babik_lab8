print("SolarPy v0.1і")from energy import electricity_cost, energy_kwh

print("SolarPy v0.2")
boiler_kwh = energy_kwh(2000, 1.5)
boiler_cost = electricity_cost(boiler_kwh)
print(f"Бойлер: {boiler_kwh:.2f} кВт·год, {boiler_cost:.2f} грн")