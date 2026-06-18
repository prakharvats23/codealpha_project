import csv
num_stocks = int(input("Enter the number of stocks: "))
total_investment = 0
with open("stock_protfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Stock Name", "Price Per Share", "Quantity", "Investment"])
    for i in range(num_stocks):
        print(f"\nStock {i + 1}")
        stock_name = input("Enter stock name: ")
        price = float(input("Enter stock price per share: "))
        quantity = int(input("Enter quantity owned: "))
        investment = price * quantity
        total_investment += investment
        writer.writerow([stock_name, price, quantity, investment])
        print(f"Investment in {stock_name}: {investment:.2f}")
print("\n------------------------")
print(f"Total Investment Value: {total_investment:.2f}")
print("\nStock records have been saved to 'stock_protfolio.csv'")