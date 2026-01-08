# Quick Start Guide

## 1. Install Dependencies
```bash
pip install -r requirements.txt
```

## 2. Run the App
```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## 3. First Steps

### Try a Conversion
1. Go to the **"🔄 Converter"** tab
2. The app comes with 5 pre-loaded currencies (USD, EUR, GBP, JPY, CAD)
3. Select USD as source, EUR as target
4. Enter amount: 100
5. Click **Convert**
6. See the result!

### Add a Custom Currency
1. Go to **"💰 Manage Currencies"** tab
2. Under "Add New Currency" section:
   - Code: `CHF`
   - Name: `Swiss Franc`
   - Symbol: `₣`
3. Click **Add Currency**

### Set a Custom Rate
1. Go to **"📊 Manage Rates"** tab
2. Set From: USD, To: CHF, Rate: 0.88
3. Click **Set Rate**
4. Now try converting USD to CHF in the Converter!

### View History
1. Go to **"📜 History"** tab
2. See all your conversions
3. The last 50 conversions are saved

## Data Files

- **currency_data.json**: Automatically created with all your currencies, rates, and history
- Delete this file to reset to defaults

## Key Features

✅ **Add Currencies** - Create custom currencies with symbols
✅ **Set Rates** - Define conversion rates between any two currencies
✅ **Convert** - Fast conversion with saved rates
✅ **Swap** - Quick button to swap source/target
✅ **History** - Track all conversions
✅ **Persistence** - Data survives app restarts

## Common Tasks

**Update an exchange rate:**
1. Go to Manage Rates tab
2. Find the rate pair
3. Set the new rate

**Remove a currency:**
1. Go to Manage Currencies tab
2. Select currency in "Remove Currency" section
3. Click Remove

**Clear conversion history:**
1. Go to History tab
2. Click "Clear History" button

## Tips

- Currency codes are typically 3 letters (USD, EUR, GBP, JPY, etc.)
- Rates are always per 1 unit of source currency
- Example: 1 USD = 0.92 EUR means USD→EUR rate is 0.92
- Use the Swap button to quickly reverse conversions
- Symbols are optional but helpful ($ for USD, € for EUR, etc.)

## Troubleshooting

**Port already in use?**
```bash
streamlit run app.py --server.port 8502
```

**Want to reset everything?**
```bash
rm currency_data.json
streamlit run app.py
```

Enjoy your Money Conversion App! 💱
