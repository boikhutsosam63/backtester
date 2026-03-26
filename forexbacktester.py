
from time import time

import pandas as pd
column_names = ['date', 'time', 'open', 'high', 'low', 'Close', 'volume']
data = pd.read_csv('EURUSD_M1.csv', names = column_names) 
trades = []
position = None
trail_stop = None
pip_value = 0.0001

for i in range(1,len(data)):
    prev_close = data['Close'].iloc[i-1]
    current_close = data['Close'].iloc[i]
    current_date = data['date'].iloc[i]

    if position is None and current_close > prev_close:
        position = {'entry_date': current_date, 'entry_price': current_close}
        trail_stop = current_close - pip_value

    if position is not None:
        if current_close - pip_value > trail_stop:
            trail_stop = current_close - pip_value

        if current_close < trail_stop:
             position['exit_date'] = current_date
             position['exit_price'] = current_close
             position['profit'] = current_close - position['entry_price']
             trades.append(position) 
             position = None
             trail_stop = None
    
    trades_df = pd.DataFrame(trades)
    print(trades_df)

winners = trades_df[trades_df['profit'] > 0]
losers = trades_df[trades_df['profit'] <= 0]
total_gross_profit = winners['profit'].sum() * 10000
total_gross_loss = losers['profit'].sum() * 10000
net_pips = total_gross_profit + total_gross_loss
win_rate = len(winners) / len(trades_df) * 100
profit_factor = abs(total_gross_profit / total_gross_loss) if total_gross_loss != 0 else 0

print("\n" + "="*40)
print("    Backtesting Results:")
print("="*40)
print(f"Total Trades: {len(trades_df)}")
print(f"Win Rate: {win_rate:.2f}%")
print(f"profit Factor: {profit_factor:.2f}")
print("-"*40)
print(f"Gross Profit: {total_gross_profit:.1f} pips")
print(f"Gross Loss: {total_gross_loss:.1f} pips")
print(f"NET PROFIT: {net_pips:.1f} pips")
print("="*40)