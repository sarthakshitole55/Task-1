import numpy as np

def backtest_ma_crossover(df, hold_days=10):
    signals = df[df['Signal'] == 1]
    returns = []
    for date in signals.index:
        buy_price = df.loc[date]['Close']
        sell_index = df.index.get_loc(date) + hold_days
        if sell_index < len(df):
            sell_price = df.iloc[sell_index]['Close']
            ret = (sell_price - buy_price) / buy_price
            returns.append(ret)
    return np.mean(returns), np.std(returns)
