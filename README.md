# Interactive Dashboard Development — Sales Analysis

## Project features
- 4 KPI cards: total sales, total profit, unique orders and unique customers.
- 4 charts: monthly sales/profit trend, sales by state, profit by state and top 10 cities by sales.
- 2 interactive filters: order date range and state/region multi-select.
- All KPIs, charts and the table respond to both filters.
- CSV download for the filtered records.

## Run on Windows (VS Code)
1. Extract `Interactive_Dashboard_Development_Project.zip`.
2. Open the extracted folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:

   ```bash
   py -m pip install -r requirements.txt
   py -m streamlit run app.py
   ```

5. Open the local address printed in the terminal (usually http://localhost:8501).

If `py` is not recognised, try replacing `py` with `python`.

## Dataset columns
`Order_ID`, `Order_Date`, `State`, `City`, `Customer_ID`, `Sales`, `Profit`, `Quantity`, `Latitude`, `Longitude`.

## Submission
Take screenshots of the running dashboard and include them with your report. If your instructor requires a Power BI `.pbix` file or a public Looker Studio/Tableau link, this Streamlit project is a working alternative dashboard, not a `.pbix` file or hosted public dashboard.

## Data limitation
The included dataset is synthetic demo data. It is useful for demonstrating dashboard functionality only and must not be presented as actual company sales or used for real business decisions.
