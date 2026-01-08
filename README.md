# 💱 Money Conversion App

A feature-rich currency conversion application built with Python and Streamlit. Convert amounts between different currencies, manage custom currencies, and track your conversion history.

## Features

### Core Features
- **Currency Conversion**: Convert amounts between different currencies with real-time rates
- **Manage Currencies**: Add, edit, and remove currencies with custom symbols
- **Manage Rates**: Set and update conversion rates between any currency pair
- **Conversion History**: Track all conversions with timestamps (last 50 entries)
- **Currency Swap**: Quickly swap source and target currencies
- **Data Persistence**: All data is saved locally in `currency_data.json`

### UI Features
- **Organized Sections**: Separate tabs for Converter, Currency Management, Rate Management, and History
- **Session State**: Uses Streamlit's session state to maintain data during the session
- **Input Validation**: 
  - Unique currency codes
  - Positive conversion rates
  - Positive amounts
  - Required fields validation
- **Clear Feedback**: Success and error messages for all operations
- **Data Visualization**: Tables for currencies and rates display

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. **Clone or download the project** to your local machine:
   ```bash
   cd /path/to/employdata3
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**:
   ```bash
   streamlit run app.py
   ```

   The app will open in your default browser at `http://localhost:8501`

## Usage

### 🔄 Converter Tab
1. Select a **source currency** from the first dropdown
2. Select a **target currency** from the second dropdown
3. Enter the **amount** to convert
4. Click the **"Convert"** button to see the result
5. Use the **"Swap"** button to quickly exchange source and target currencies
6. The conversion will be saved to history automatically

### 💰 Manage Currencies Tab
**View Current Currencies**:
- See all available currencies in a table

**Add New Currency**:
1. Enter the **Currency Code** (max 3 characters, e.g., CHF)
2. Enter the **Currency Name** (e.g., Swiss Franc)
3. Optionally enter a **Symbol** (e.g., CHF)
4. Click **"Add Currency"**

**Edit Existing Currency**:
1. Select a currency from the dropdown
2. Update the code, name, or symbol
3. Click **"Update Currency"**

**Remove Currency**:
1. Select a currency to remove
2. Click **"Remove Currency"**
3. Note: All associated conversion rates will also be removed

### 📊 Manage Rates Tab
**View Current Rates**:
- See all conversion rates in a table format (e.g., 1 USD = X EUR)

**Set/Update Rate**:
1. Select the **"From Currency"**
2. Select the **"To Currency"**
3. Enter the **Conversion Rate** (the amount of target currency per 1 unit of source)
4. Click **"Set Rate"**

Example: To set that 1 USD = 0.92 EUR, enter "From: USD", "To: EUR", "Rate: 0.92"

### 📜 History Tab
- **View all conversions** performed during the session and previous sessions
- **Clear history** with the "Clear History" button (this action cannot be undone)
- History displays the time, amounts, and rate used for each conversion

## Default Currencies & Rates

The app comes with 5 pre-configured currencies:

| Code | Name | Symbol |
|------|------|--------|
| USD | US Dollar | $ |
| EUR | Euro | € |
| GBP | British Pound | £ |
| JPY | Japanese Yen | ¥ |
| CAD | Canadian Dollar | $ |

Sample conversion rates between these currencies are included (not real-time rates).

## Data Persistence

All data is automatically saved to `currency_data.json` file in the project directory:
- Currencies and their symbols
- Conversion rates between all currency pairs
- Conversion history (last 50 entries)

When you restart the app, all your previously entered data will be loaded automatically.

## Technical Details

### Architecture
- **Frontend**: Streamlit (UI framework)
- **State Management**: `st.session_state` for session data
- **Storage**: JSON file (`currency_data.json`)
- **Language**: Python 3

### Key Components

**Functions**:
- `load_data()`: Load data from JSON file
- `save_data()`: Save data to JSON file
- `add_currency()`: Add new currency with validation
- `edit_currency()`: Edit existing currency
- `remove_currency()`: Remove currency
- `set_rate()`: Set conversion rate with validation
- `convert_currency()`: Perform currency conversion
- `add_to_history()`: Track conversions
- `format_currency()`: Format output with symbols

**Validation**:
- Currency codes must be unique and max 3 characters
- Conversion rates must be positive numbers
- Amounts must be positive
- All required fields must be filled

## Limitations & Notes

- **No External APIs**: Uses manually configured exchange rates (suitable for custom exchanges or educational purposes)
- **Local Storage**: Rates are stored locally; consider updating rates manually for real-world usage
- **Session-based**: Multiple browser tabs will share the same Streamlit session
- **History Limit**: Only the last 50 conversions are kept to manage file size

## Future Enhancements

Potential features for future versions:
- Real-time exchange rate API integration
- Export history to CSV
- Currency symbols configuration per session
- Bulk rate updates
- Currency favorites
- Offline support

## Troubleshooting

**App won't start:**
- Ensure Python 3.7+ is installed: `python --version`
- Ensure Streamlit is installed: `pip install streamlit`
- Try running: `streamlit run app.py --logger.level=debug`

**Data not persisting:**
- Check that the app directory is writable
- Ensure `currency_data.json` doesn't have permission issues
- Try deleting `currency_data.json` and restarting the app

**Conversion rates not updating:**
- Verify you're setting the rate correctly (1 source currency = X target currency)
- Check the "Manage Rates" tab to see current rates
- Ensure all currencies exist before setting rates

## License

This project is provided as-is for educational and personal use.

## Support

For issues or questions, please check the code comments in `app.py` for implementation details.