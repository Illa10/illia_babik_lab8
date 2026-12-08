from energy import battery_soc


def remaining_runtime_hours(charge_kwh: float, load_w: float) -> float:
    if load_w <= 0:
        return 0.0
    load_kw = load_w / 1000
    return charge_kwh / load_kw


if __name__ == "main":
    capacity_kwh = 10
    charge_kwh = 6.5
    load_w = 500.0

    soc = battery_soc(charge_kwh, capacity_kwh)
    runtime_h = remaining_runtime_hours(charge_kwh, load_w)

    print(f"SoC: {soc:.1f}%")
    print(f"Runtime: {runtime_h:.2f} h")
