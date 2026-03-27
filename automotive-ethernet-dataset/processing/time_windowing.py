import pandas as pd

def time_windowing(csv_file, output_file, window_size=1.0):
    df = pd.read_csv(csv_file)
    df["time"] = pd.to_numeric(df["time"], errors="coerce")
    
    df["window"] = (df["time"] // window_size).astype(int)
    grouped = df.groupby("window").size().reset_index(name="packet_count")
    
    grouped.to_csv(output_file, index=False)
    print(f"Time windowing applied. Saved {output_file}")

if __name__ == "__main__":
    time_windowing("capture.csv", "time_windows.csv")
