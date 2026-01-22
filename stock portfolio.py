# Simulated stock price retrieval function
def get_stock_price(symbol):
    # Simulating some prices for example purposes
    stock_prices = {
        'AAPL': 175.50,  # Apple Inc.
        'GOOGL': 2800.60,  # Alphabet Inc.
        'TSLA': 750.75,  # Tesla Inc.
        'AMZN': 3450.20,  # Amazon Inc.
        'MSFT': 295.30  # Microsoft Corporation
    }
    return stock_prices.get(symbol.upper(), None)

# Stock Portfolio Tracker function
def stock_portfolio_tracker(portfolio):
    total_portfolio_value = 0
    print(f"{'Stock':<10}{'Shares':<10}{'Buy Price':<12}{'Current Price':<15}{'Value':<10}{'Gain/Loss':<15}")
    print("-" * 65)

    for stock in portfolio:
        symbol = stock['symbol']
        shares = stock['shares']
        buy_price = stock['buy_price']
        
        current_price = get_stock_price(symbol)
        if current_price is None:
            print(f"Stock {symbol} not found.")
            continue

        # Calculate the current value and gain/loss
        stock_value = shares * current_price
        gain_loss = (current_price - buy_price) * shares
        total_portfolio_value += stock_value

        print(f"{symbol:<10}{shares:<10}{buy_price:<12}{current_price:<15}{stock_value:<10.2f}{gain_loss:<15.2f}")
    
    print(f"\nTotal Portfolio Value: ${total_portfolio_value:.2f}")

# Sample stock portfolio
portfolio = [
    {'symbol': 'AAPL', 'shares': 10, 'buy_price': 150},
    {'symbol': 'GOOGL', 'shares': 5, 'buy_price': 2500},
    {'symbol': 'TSLA', 'shares': 8, 'buy_price': 600},
    {'symbol': 'AMZN', 'shares': 2, 'buy_price': 3300},
    {'symbol': 'MSFT', 'shares': 12, 'buy_price': 270}
]

# Run the tracker
stock_portfolio_tracker(portfolio)
