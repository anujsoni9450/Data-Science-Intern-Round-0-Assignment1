# Data Science Assignment: Trader Performance vs Market Sentiment
**Candidate:** Anuj Soni (IIIT Bhagalpur)

## Project Overview
This project analyzes how Bitcoin market sentiment (Fear/Greed) affects trader behavior on Hyperliquid. Key findings show that while traders are more active during "Fear" periods, their profitability and win rates are higher during "Greed" periods.

## Key Insights
1. **Risk Behavior:** Traders increase position sizes by ~50% during Fear days, indicating risky "dip-buying" or revenge trading.
2. **Profitability:** Win rates are ~2% higher during Greed days ($42\%$) compared to Fear ($40\%$).
3. **Activity:** High-frequency traders remain active in all sentiments, but casual traders see a significant drop in win rate during market panic.

## Proposed Strategies (Part C)
- **Rule 1:** Implement a 40% position size reduction during "Extreme Fear" days to preserve capital.
- **Rule 2:** Prioritize "Long" scalping strategies when the Fear & Greed Index is above 60.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the analysis: Open `notebooks/analysis.ipynb`
3. Launch Dashboard: `streamlit run app.py`