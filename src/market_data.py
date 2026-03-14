import yfinance as yf
import pandas as pd


def fetch_market_caps(tickers):
    data_list = []

    for symbol in tickers:
        stock = yf.Ticker(symbol)

        info = stock.info

        data_list.append({
            "Ticker": symbol,
            "Full Name": info.get("longName"),
            "Price": info.get("currentPrice"),
            "Market Cap": info.get("marketCap"),
            "PE Ratio": info.get("trailingPE")
        })

    df = pd.DataFrame(data_list)
    return df


if __name__ == "__main__":
    companies = ["AAPL", "MSFT", "GOOGL", "NVDA"]
    results = fetch_market_caps(companies)

    print(results.to_string(index=False))
