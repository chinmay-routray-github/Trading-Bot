import pandas as pd
import numpy as np

def main():
    df = pd.read_csv("test_data.csv")
    df = df.drop([0, 1])
    target_cols = df.columns[1: 6]
    df[target_cols] = df[target_cols].apply(pd.to_numeric, errors='coerce')
    df = df[(df[target_cols] > 0).all(axis= 1)]
    df[target_cols] = np.log(df[target_cols].astype(float))
    df.columns = ["Time", "Log_close", "Log_high", "Log_low", "Log_open", "Log_volume"]
    df["returns_pct"] = (df["Log_close"]/df["Log_open"] - 1) * 100
    df["EMA-48"] = np.zeros(df.shape[0])
    df["close_diff"] = np.zeros(df.shape[0])
    df["RSI"] = np.zeros(df.shape[0])
    


    # This region is used to calculate the initial reference points for various technical indicators
    # 48-period EMA calculation
    ema_init = df.iloc[0: 49, 1].mean()
    ema_prev = ema_init

    for row_idx in range(49, df.shape[0]):
        ema_prev = calculate_ema(ema_prev, 48, df.iloc[row_idx, 1])
        df.iloc[row_idx, 7] = ema_prev

    # 14-period RSI calculation
    for row_idx in range(1, df.shape[0]):
        df.iloc[row_idx, 8] = df.iloc[row_idx, 1] - df.iloc[row_idx-1, 1]

    initial_gain = 0
    initial_loss = 0

    for row_idx in range(1, 15):
        initial_gain += max(0, df.iloc[row_idx, 8])
        initial_loss += np.abs(min(0, df.iloc[row_idx, 8]))

    initial_average_gain = initial_gain/14
    initial_average_loss = initial_loss/14
    
    avg_gain_prev = initial_average_gain
    avg_loss_prev = initial_average_loss

    for row_idx in range(15, df.shape[0]):
        
        gain_curr = max(0, df.iloc[row_idx, 8])
        loss_curr = np.abs(min(0, df.iloc[row_idx, 8]))

        df.iloc[row_idx, 9], avg_gain_prev, avg_loss_prev = calculate_rsi_14(avg_gain_prev, avg_loss_prev, gain_curr, loss_curr)
    
    print(df.tail(25))

def calculate_ema(ema_prev: float = 0, period: int = 48, close_curr: float = 0):
    ema_multiplier = 2/(period + 1)
    return  close_curr* ema_multiplier + ema_prev*(1 - ema_multiplier)

def calculate_rsi_14(average_gain_prev: float, average_loss_prev: float, gain_curr: float, loss_curr: float):
    avg_gain_curr = (average_gain_prev*13 + gain_curr)/14
    avg_loss_curr = (average_loss_prev*13 + loss_curr)/14

    rs = avg_gain_curr/ avg_loss_curr

    return (100 - 100/(1 + rs), avg_gain_curr, avg_loss_curr)

main()