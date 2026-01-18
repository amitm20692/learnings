import pandas as pd

FILE_PATH = "Metrics.xlsx"   # put the file in the same folder or use full path
SHEET_NAME = 0                   # first sheet

# >>> Set these to estimate spend (optional) <<<
AVG_TOKENS_PER_REQUEST = 800     # example avg prompt+completion tokens per request
PRICE_PER_1K_TOKENS = 2.00       # $ per 1,000 tokens (update to your model/region)
DAILY_COST_LIMIT = 5.00          # alert threshold ($), optional

def main():
    df = pd.read_excel(FILE_PATH, sheet_name=SHEET_NAME)

    # Expect two columns like:
    #   "Chart Title: "  and  "Sum Azure OpenAI Requests for <resource>"
    # We’ll auto-detect them and clean non-data rows.
    cols = df.columns.tolist()
    if len(cols) < 2:
        raise ValueError("Expected at least two columns in Metrics export.")

    time_col = cols[0]
    series_col = cols[1]

    # Parse timestamps; drop rows where time isn't a timestamp or value isn't numeric
    df["timestamp"] = pd.to_datetime(df[time_col], errors="coerce")
    df["requests"] = pd.to_numeric(df[series_col], errors="coerce")

    # Keep only valid data points
    df = df.dropna(subset=["timestamp", "requests"]).copy()

    # Basic summaries
    total_requests = int(df["requests"].sum())
    first_ts = df["timestamp"].min()
    last_ts = df["timestamp"].max()

    print(f"Time window: {first_ts} → {last_ts}")
    print(f"Total requests: {total_requests}")

    # Group by day for a quick daily view
    daily = df.set_index("timestamp")["requests"].resample("D").sum().astype(int)
    print("\nDaily requests:")
    for day, count in daily.items():
        print(f"{day.date()} : {count}")

    # Optional spend estimate (only if you set the variables above)
    if AVG_TOKENS_PER_REQUEST and PRICE_PER_1K_TOKENS:
        price_per_token = PRICE_PER_1K_TOKENS / 1000.0
        est_total_tokens = total_requests * AVG_TOKENS_PER_REQUEST
        est_total_cost = est_total_tokens * price_per_token
        print(f"\nEstimated total tokens: {est_total_tokens:,}")
        print(f"Estimated total cost: ${est_total_cost:,.2f}")

        # Daily estimated costs (use same averages)
        daily_cost = daily * AVG_TOKENS_PER_REQUEST * price_per_token
        print("\nEstimated daily cost:")
        for day, cost in daily_cost.items():
            print(f"{day.date()} : ${cost:,.2f}")

        if DAILY_COST_LIMIT and daily_cost.max() > DAILY_COST_LIMIT:
            worst_day = daily_cost.idxmax().date()
            print(f"\nALERT: Estimated daily cost exceeded ${DAILY_COST_LIMIT:.2f} on {worst_day} "
                  f"(~${daily_cost.max():.2f}).")

if __name__ == "__main__":
    main()