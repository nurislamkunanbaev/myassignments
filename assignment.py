stock = {"tomato": 10, "cucumber": 8, "melon": 12, "eggplant": 6}


def read_amount(text):
    cleaned = text.strip()
    if not cleaned.isdigit():
        raise ValueError("amount must be a whole number")

    amount = int(cleaned)
    if amount < 1 or amount > 15:
        raise ValueError("amount must be from 1 to 15")

    return amount


def sell(stock, plant, amount):
    available = stock[plant]
    if amount > available:
        raise ValueError(f"only {available} left")

    stock[plant] = available - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'plant: amount'")

    raw_plant, raw_amount = line.split(":")
    plant = raw_plant.strip().lower()
    amount = read_amount(raw_amount)
    sell(stock, plant, amount)

    sale_record = (plant, amount)
    return sale_record


current_stock = stock.copy()
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(current_stock, sale)
        plant, amount = sale_record
        sold[plant] = sold.get(plant, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown plant {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for plant_name, count in sold.items():
        print(f"  {plant_name}: {count}")

    best_plant = max(sold, key=sold.get)
    print(f"Best seller: {best_plant} ({sold[best_plant]} seedlings)")

out_of_stock = [plant_name for plant_name, count in current_stock.items() if count == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")