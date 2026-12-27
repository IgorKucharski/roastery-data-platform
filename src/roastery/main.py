import math

def calculate_batch_cost(
    green_coffee_cost: float,
    batch_weight: float,
    packaging_cost: float
) -> float:

    input_vals = {
        "green_coffee_cost": green_coffee_cost,
        "batch_weight": batch_weight,
        "packaging_cost": packaging_cost,
    }

    for name, val in input_vals.items():
        if type(val) is bool:
            raise TypeError (
            f"Type error for variable: {name}: type is bool expected: finite number"
            ) from None
        try:
            input_vals[name] = float(val)
        except (TypeError):
            raise TypeError (
                f"Type error for variable: {name}: is '{val}' expected: number"
            ) from None
        if not math.isfinite(input_vals[name]):
            raise ValueError (
            f"Type error for variable: {name}: is '{val}' expected: number"
            ) from None
        if name == "batch_weight" and input_vals[name] == 0.0:
            raise ValueError(
            f"Variable batch_weight cannot be 0."
            ) from None
        if input_vals[name] < 0:
            raise ValueError(
            f"Value error for variable: '{name}':"
            f"is '{val}'"
            f"expected: cannot be lower than 0."
            ) from None

    total_cost = input_vals["green_coffee_cost"] + input_vals["packaging_cost"]
    cost_per_kg = total_cost / input_vals["batch_weight"]

    return cost_per_kg

