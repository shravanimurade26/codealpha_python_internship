import csv
from pathlib import Path

STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 170.0,
    "MSFT": 420.0,
    "NVDA": 135.0,
}


def run_portfolio_tracker() -> None:
    portfolio: list[tuple[str, int, float, float]] = []
    total_value = 0.0

    print("=== Stock Portfolio Tracker ===")
    print("Available stocks:", ", ".join(f"{k} (${v:.2f})" for k, v in STOCK_PRICES.items()))
    print("Type 'done' as the stock name to finish.\n")

    while True:
        symbol = input("Enter stock symbol (or 'done'): ").strip().upper()
        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print("Stock not found in price list. Try again.\n")
            continue

        try:
            quantity = int(input(f"Enter quantity for {symbol}: ").strip())
            if quantity <= 0:
                print("Quantity must be greater than 0.\n")
                continue
        except ValueError:
            print("Please enter a valid integer quantity.\n")
            continue

        price = STOCK_PRICES[symbol]
        value = price * quantity
        total_value += value
        portfolio.append((symbol, quantity, price, value))
        print(f"Added {quantity} x {symbol} = ${value:.2f}\n")

    if not portfolio:
        print("No stocks entered.")
        return

    print("\n--- Portfolio Summary ---")
    for symbol, quantity, price, value in portfolio:
        print(f"{symbol}: {quantity} shares @ ${price:.2f} = ${value:.2f}")
    print(f"Total Investment Value: ${total_value:.2f}")

    save_choice = input("\nSave summary to file? (txt / csv / no): ").strip().lower()
    if save_choice == "txt":
        out_path = Path("portfolio_summary.txt")
        with out_path.open("w", encoding="utf-8") as f:
            f.write("Stock Portfolio Summary\n")
            for symbol, quantity, price, value in portfolio:
                f.write(f"{symbol}: {quantity} x ${price:.2f} = ${value:.2f}\n")
            f.write(f"Total Investment Value: ${total_value:.2f}\n")
        print(f"Saved to {out_path.resolve()}")
    elif save_choice == "csv":
        out_path = Path("portfolio_summary.csv")
        with out_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price", "Value"])
            writer.writerows(portfolio)
            writer.writerow(["TOTAL", "", "", f"{total_value:.2f}"])
        print(f"Saved to {out_path.resolve()}")


if __name__ == "__main__":
    run_portfolio_tracker()