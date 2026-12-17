# Custom Python Module

def calculate_efficiency(input_material, production_quantity):

    if input_material <= 0:
        return 0

    efficiency = (production_quantity / input_material) * 100

    return efficiency


def production_status(efficiency):

    if efficiency >= 90:
        return "GOOD"
    else:
        return "NEEDS IMPROVEMENT"

