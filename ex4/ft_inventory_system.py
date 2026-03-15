import sys


def parse_inventory(args: list) -> dict:
    inventory = dict()
    for arg in args:
        parts = arg.split(":")
        if len(parts) == 2:
            try:
                inventory.update({parts[0]: int(parts[1])})
                if int(parts[1]) < 0:
                    raise ValueError("invalid quantity")
            except ValueError:
                return {}
    return inventory


def get_total(inventory: dict) -> int:
    total = 0
    for qty in inventory.values():
        total += qty
    return total


def print_inventory(inventory: dict, total: int) -> None:
    remaining = dict()
    remaining.update(inventory)
    print("\n=== Current Inventory ===")
    while len(remaining) > 0:
        top = None
        for name in remaining.keys():
            if top is None or remaining.get(name) > remaining.get(top):
                top = name
        qty = remaining.get(top)
        unit_word = "unit" if qty == 1 else "units"
        if total == 0:
            print(f"{top}: {qty} {unit_word} ({qty * 100:.1f}%)")
        else:
            print(f"{top}: {qty} {unit_word} ({(qty / total) * 100:.1f}%)")
        next_remaining = dict()
        for name in remaining.keys():
            if name != top:
                next_remaining.update({name: remaining.get(name)})
        remaining = next_remaining


def print_statistics(inventory: dict) -> None:
    most = None
    least = None
    for name in inventory.keys():
        if most is None or inventory.get(name) > inventory.get(most):
            most = name
        if least is None or inventory.get(name) < inventory.get(least):
            least = name
    most_qty = inventory.get(most)
    least_qty = inventory.get(least)
    print("\n=== Inventory Statistics ===")
    print(f"Most abundant: {most} ({most_qty}"
          f"{'unit' if most_qty == 1 else 'units'})")
    print(f"Least abundant: {least} ({least_qty}"
          f"{'unit' if least_qty == 1 else 'units'})")


def print_categories(inventory: dict) -> None:
    categories = {
        "abundant": dict(),
        "moderate": dict(),
        "scarce": dict()
    }

    for name, qty in inventory.items():
        if qty >= 10:
            categories["abundant"].update({name: qty})
        if qty >= 5 and qty < 10:
            categories['moderate'].update({name: qty})
        else:
            categories['scarce'].update({name: qty})
    print("\n=== Item Categories ===")
    if len(categories['moderate']) > 0:
        print(f"Moderate: {categories['moderate']}")
    if len(categories['abundant']) > 0:
        print(f"Abundant: {categories['abundant']}")
    if len(categories['scarce']) > 0:
        print(f"Scarce: {categories['scarce']}")


def print_suggestions(inventory: dict) -> None:
    restock = ""
    for name, qty in inventory.items():
        if qty <= 1:
            if len(restock) == 0:
                restock = name
            else:
                restock = restock + ", " + name
    print("\n=== Management Suggestions ===")
    if len(restock) > 0:
        print(f"Restock needed: {restock}")
    else:
        print("All items sufficiently stocked")


def print_dict_demo(inventory: dict) -> None:
    keys_str = ""
    for name in inventory.keys():
        if len(keys_str) == 0:
            keys_str = name
        else:
            keys_str = keys_str + ", " + name
    values_str = ""
    for qty in inventory.values():
        if len(values_str) == 0:
            values_str = f"{qty}"
        else:
            values_str = f"{values_str}, {qty}"
    print("\n=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {keys_str}")
    print(f"Dictionary values: {values_str}")
    print(f"Sample lookup - 'sword' in inventory: {'sword' in inventory}")


def main() -> None:
    args = sys.argv[1:]
    if len(args) == 0:
        print("Usage: python3 ft_inventory_system.py item:qty [item:qty ...]")
        return
    inventory = parse_inventory(args)
    if len(inventory) == 0:
        print("Invalid args provided.")
        return
    total = get_total(inventory)
    print("=== Inventory System Analysis ===")
    print(f"Total items in inventory: {total}")
    print(f"Unique item types: {len(inventory.keys())}")
    print_inventory(inventory, total)
    print_statistics(inventory)
    print_categories(inventory)
    print_suggestions(inventory)
    print_dict_demo(inventory)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
