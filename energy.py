def energy_kwh(power_w, hours):
    return power_w * hours / 1000


def electricity_cost(kwh, tariff_uah=4.32):
    return kwh * tariff_uah


def battery_soc(charge_kwh, capacity_kwh=10):
    return charge_kwh / capacity_kwh * 100
