import csv
from datetime import datetime
import statistics


def read_sales_data(filename):
    data = []
    try:
        with open(filename, "rt") as csv_file:
            reader = csv.reader(csv_file)
            next(reader)
            for row in reader:

                liters = int(row[1].replace(",", ""))
                pump_price = float(row[2])
                cost_price = float(row[3])

                record = [row[0], liters, pump_price, cost_price]
                data.append(record)

    except FileNotFoundError:
        print(f"Error: File {filename} not found.")
    return data


def calculate_daily_profit(record):

    liters_sold = record[1]
    pump_price = record[2]
    cost_price = record[3]
    daily_profit = liters_sold * (pump_price - cost_price)
    return daily_profit


def calculate_summary(data):
  
    total_liters = 0
    total_revenue = 0
    total_cost = 0
    total_profit = 0
    daily_profits = []

    for record in data:
        liters = record[1]
        pump_price = record[2]
        cost_price = record[3]

        revenue = liters * pump_price
        cost = liters * cost_price
        profit = calculate_daily_profit(record)

        total_liters += liters
        total_revenue += revenue
        total_cost += cost
        total_profit += profit
        daily_profits.append((record[0], profit))

    for items in daily_profits:
        average_profit = statistics.mean([items[1]])

    
    best_day = daily_profits[0]
    worst_day = daily_profits[0]

    for item in daily_profits:
        date = item[0]
        profit = item[1]

        if profit > best_day[1]:
            best_day = item
        
        if profit < worst_day[1]:
            worst_day = item

    summary = {
        "total_liters": total_liters,
        "total_revenue": total_revenue,
        "total_cost": total_cost,
        "total_profit": total_profit,
        "average_profit": average_profit,
        "best_day": best_day,
        "worst_day": worst_day
    }

    return summary


def display_report(summary):
    print("----- Fuel Station Sales Report -----")
    print("Date & Time:", datetime.now().strftime("%Y-%m-%d %H:%M"))
    print(f"Total Liters Sold: {summary['total_liters']}")
    print(f"Total Revenue: {summary['total_revenue']:.2f}")
    print(f"Total Cost: {summary['total_cost']:.2f}")
    print(f"Total Profit: {summary['total_profit']:.2f}")
    print(f"Average Daily Profit: {summary['average_profit']:.2f}")
    print(f"Best Day: {summary['best_day'][0]} (₦{summary['best_day'][1]:,.2f})")
    print(f"Worst Day: {summary['worst_day'][0]} (₦{summary['worst_day'][1]:,.2f})")
    print("Bye!")


def main():
    filename = "sales_data.csv"
    data = read_sales_data(filename)

    if not data:
        return

    summary = calculate_summary(data)
    display_report(summary)


if __name__ == "__main__":
    main()
