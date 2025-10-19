def detect_ma_crossover(df):
    df['Signal'] = 0
    df.loc[(df['MA50'] > df['MA200']) & (df['MA50'].shift(1) <= df['MA200'].shift(1)), 'Signal'] = 1
    df.loc[(df['MA50'] < df['MA200']) & (df['MA50'].shift(1) >= df['MA200'].shift(1)), 'Signal'] = -1
    return df

def detect_rsi_dips(df, threshold=30):
    df['RSI_Signal'] = 0
    df.loc[df['RSI'] < threshold, 'RSI_Signal'] = 1
    return df
