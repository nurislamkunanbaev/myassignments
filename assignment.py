def read_amount(text):
    """Bu function menga str ni int ga ogirib beradi"""
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    num = int(text)
    if not (1 <= num and num <= 15):
        raise ValueError("amount must be from 1 to 15")
    return num



stock = {"tomato": 10, "cucumber": 8, "melon": 12, "eggplant": 6}


def sell(stock, plant, amount):
    seedling = stock[plant]
    if seedling < amount:
        raise ValueError(f"only {seedling} left")
    else:
        stock[plant] -= amount




def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'plant: amount'")
    arr = line.split(":")
    plant = arr[0].strip().lower()
    amt_str = arr[1]
    amount = read_amount(amt_str)
    sell(stock, plant, amount)
    sale_record = (plant, amount)
    return sale_record




# >>>>>>>>>>>>>> Main part <<<<<<<<<<<<<<
stock = {"tomato": 10, "cucumber": 8, "melon": 12, "eggplant": 6}
sold = {}
accepted, rejected = 0, 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        plant, amount = sale_record
        sold[plant] = sold.get(plant, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown plant {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    best_sel = ""
    num_sel = 0
    for sale, seedings in sold.items():
        if num_sel < seedings:
            num_sel = seedings
            best_sel = sale
        print(f"  {sale}: {seedings}")
    print(f"Best seller: {best_sel} ({num_sel} seedlings)")

out_of_stock = []
for plant, left in stock.items():
    if left == 0:
        out_of_stock.append(plant)

if len(out_of_stock) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")
