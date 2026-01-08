import streamlit as st
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from i18n import t


# Configuration
DATA_FILE = "currency_data.json"


def load_data() -> Dict:
    """Load currencies and rates from JSON file."""
    if Path(DATA_FILE).exists():
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return get_default_data()
    return get_default_data()


def get_default_data() -> Dict:
    """Get default currencies and rates."""
    return {
        "currencies": {
            "USD": {"name": "US Dollar", "symbol": "$"},
            "EUR": {"name": "Euro", "symbol": "€"},
            "GBP": {"name": "British Pound", "symbol": "£"},
            "JPY": {"name": "Japanese Yen", "symbol": "¥"},
            "CAD": {"name": "Canadian Dollar", "symbol": "$"},
        },
        "rates": {
            "USD_USD": 1.0,
            "USD_EUR": 0.92,
            "USD_GBP": 0.79,
            "USD_JPY": 149.50,
            "USD_CAD": 1.33,
            "EUR_USD": 1.09,
            "EUR_EUR": 1.0,
            "EUR_GBP": 0.86,
            "EUR_JPY": 162.50,
            "EUR_CAD": 1.45,
            "GBP_USD": 1.27,
            "GBP_EUR": 1.16,
            "GBP_GBP": 1.0,
            "GBP_JPY": 189.37,
            "GBP_CAD": 1.69,
            "JPY_USD": 0.0067,
            "JPY_EUR": 0.0062,
            "JPY_GBP": 0.0053,
            "JPY_JPY": 1.0,
            "JPY_CAD": 0.0089,
            "CAD_USD": 0.75,
            "CAD_EUR": 0.69,
            "CAD_GBP": 0.59,
            "CAD_JPY": 112.41,
            "CAD_CAD": 1.0,
        },
        "history": []
    }


def save_data(data: Dict) -> None:
    """Save currencies and rates to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def initialize_session_state() -> None:
    """Initialize session state with currencies and rates."""
    if "data" not in st.session_state:
        st.session_state.data = load_data()
    if "message" not in st.session_state:
        st.session_state.message = {"type": None, "text": ""}


def add_currency(code: str, name: str, symbol: str = "") -> Tuple[bool, str]:
    """Add a new currency with validation."""
    code = code.upper().strip()
    name = name.strip()
    symbol = symbol.strip()
    
    # Validation
    if not code or not name:
        return False, "Currency code and name are required."
    
    if len(code) > 3:
        return False, "Currency code must be 3 characters or less."
    
    if code in st.session_state.data["currencies"]:
        return False, f"Currency code '{code}' already exists."
    
    # Add currency
    st.session_state.data["currencies"][code] = {
        "name": name,
        "symbol": symbol
    }
    
    # Initialize rates for this currency
    for existing_code in st.session_state.data["currencies"]:
        if existing_code != code:
            st.session_state.data["rates"][f"{code}_{existing_code}"] = 1.0
            st.session_state.data["rates"][f"{existing_code}_{code}"] = 1.0
    st.session_state.data["rates"][f"{code}_{code}"] = 1.0
    
    save_data(st.session_state.data)
    return True, f"Currency '{code}' added successfully."


def edit_currency(old_code: str, new_code: str, name: str, symbol: str = "") -> Tuple[bool, str]:
    """Edit an existing currency."""
    old_code = old_code.upper().strip()
    new_code = new_code.upper().strip()
    name = name.strip()
    symbol = symbol.strip()
    
    # Validation
    if old_code not in st.session_state.data["currencies"]:
        return False, "Currency not found."
    
    if not name:
        return False, "Currency name is required."
    
    # If code is changing, check for duplicates
    if new_code != old_code:
        if new_code in st.session_state.data["currencies"]:
            return False, f"Currency code '{new_code}' already exists."
        if len(new_code) > 3:
            return False, "Currency code must be 3 characters or less."
        
        # Update rates with new code
        old_rates = {k: v for k, v in st.session_state.data["rates"].items()}
        for key, value in old_rates.items():
            if old_code in key:
                new_key = key.replace(old_code, new_code)
                del st.session_state.data["rates"][key]
                st.session_state.data["rates"][new_key] = value
    
    # Update currency
    st.session_state.data["currencies"][new_code if new_code != old_code else old_code] = {
        "name": name,
        "symbol": symbol
    }
    
    # Remove old code if it changed
    if new_code != old_code:
        del st.session_state.data["currencies"][old_code]
    
    save_data(st.session_state.data)
    return True, f"Currency updated successfully."


def remove_currency(code: str) -> Tuple[bool, str]:
    """Remove a currency."""
    code = code.upper().strip()
    
    if code not in st.session_state.data["currencies"]:
        return False, "Currency not found."
    
    # Remove currency
    del st.session_state.data["currencies"][code]
    
    # Remove all rates for this currency
    keys_to_remove = [k for k in st.session_state.data["rates"] if code in k]
    for key in keys_to_remove:
        del st.session_state.data["rates"][key]
    
    save_data(st.session_state.data)
    return True, f"Currency '{code}' removed successfully."


def set_rate(from_code: str, to_code: str, rate: float) -> Tuple[bool, str]:
    """Set conversion rate with validation."""
    from_code = from_code.upper().strip()
    to_code = to_code.upper().strip()
    
    # Validation
    if from_code not in st.session_state.data["currencies"]:
        return False, f"Currency '{from_code}' not found."
    
    if to_code not in st.session_state.data["currencies"]:
        return False, f"Currency '{to_code}' not found."
    
    if rate <= 0:
        return False, "Conversion rate must be positive."
    
    # Set rate
    st.session_state.data["rates"][f"{from_code}_{to_code}"] = float(rate)
    save_data(st.session_state.data)
    return True, f"Rate {from_code} → {to_code} set to {rate:.6f}."


def convert_currency(amount: float, from_code: str, to_code: str) -> Tuple[Optional[float], str]:
    """Convert currency with validation."""
    from_code = from_code.upper().strip()
    to_code = to_code.upper().strip()
    
    # Validation
    if amount <= 0:
        return None, "Amount must be positive."
    
    if from_code not in st.session_state.data["currencies"]:
        return None, f"Source currency '{from_code}' not found."
    
    if to_code not in st.session_state.data["currencies"]:
        return None, f"Target currency '{to_code}' not found."
    
    rate_key = f"{from_code}_{to_code}"
    if rate_key not in st.session_state.data["rates"]:
        return None, f"No conversion rate found for {from_code} → {to_code}."
    
    rate = st.session_state.data["rates"][rate_key]
    converted = amount * rate
    
    return converted, rate


def add_to_history(from_code: str, to_code: str, amount: float, converted: float, rate: float) -> None:
    """Add conversion to history."""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "from": from_code,
        "to": to_code,
        "amount": amount,
        "converted": round(converted, 2),
        "rate": rate
    }
    st.session_state.data["history"].append(entry)
    
    # Keep only last 50 entries
    if len(st.session_state.data["history"]) > 50:
        st.session_state.data["history"] = st.session_state.data["history"][-50:]
    
    save_data(st.session_state.data)


def format_currency(amount: float, code: str) -> str:
    """Format amount with currency symbol."""
    currency = st.session_state.data["currencies"].get(code, {})
    symbol = currency.get("symbol", "")
    if symbol:
        return f"{symbol}{amount:,.2f}"
    return f"{amount:,.2f} {code}"


def main():
    st.set_page_config(
        page_title=t("app_title"),
        page_icon="💱",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Title and description
    st.title(t("app_title"))
    st.markdown(t("app_subtitle"))
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4 = st.tabs([
        t("tab_converter"),
        t("tab_currencies"),
        t("tab_rates"),
        t("tab_history")
    ])
    
    # ============= TAB 1: CONVERTER =============
    with tab1:
        st.subheader(t("converter_title"))
        
        col1, col2, col3 = st.columns([2, 2, 1])
        
        with col1:
            source_code = st.selectbox(
                t("from_currency"),
                options=sorted(st.session_state.data["currencies"].keys()),
                key="converter_source"
            )
        
        with col3:
            if st.button(t("swap_button"), width='stretch'):
                st.session_state.converter_source, st.session_state.converter_target = (
                    st.session_state.get("converter_target", list(st.session_state.data["currencies"].keys())[1]),
                    st.session_state.converter_source
                )
                st.rerun()
        
        with col2:
            target_code = st.selectbox(
                t("to_currency"),
                options=sorted(st.session_state.data["currencies"].keys()),
                key="converter_target"
            )
        
        amount = st.number_input(
            t("amount"),
            min_value=0.01,
            value=1.0,
            step=0.01,
            format="%.2f"
        )
        
        # Perform conversion
        if st.button(t("convert_button"), type="primary", width='stretch'):
            converted, rate = convert_currency(amount, source_code, target_code)
            
            if converted is not None:
                st.success(t("conversion_success"))
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric(t("from_currency"), format_currency(amount, source_code))
                with col2:
                    st.metric(t("conversion_rate"), f"1 {source_code} = {rate:.6f} {target_code}")
                with col3:
                    st.metric(t("to_currency"), format_currency(converted, target_code))
                with col4:
                    st.metric(t("converted_amount"), f"{converted:.2f}")
                
                # Add to history
                add_to_history(source_code, target_code, amount, converted, rate)
                st.balloons()
            else:
                st.error(f"❌ {rate}")
    
    # ============= TAB 2: MANAGE CURRENCIES =============
    with tab2:
        st.subheader(t("currencies_title"))
        
        # Display current currencies
        st.write(t("current_currencies"))
        currencies_data = []
        for code, info in sorted(st.session_state.data["currencies"].items()):
            currencies_data.append({
                t("table_code"): code,
                t("table_name"): info["name"],
                t("table_symbol"): info.get("symbol", "—")
            })
        
        st.dataframe(currencies_data, width='stretch', hide_index=True)
        
        # Add new currency
        st.markdown("---")
        st.write(t("add_currency_section"))
        
        col1, col2, col3 = st.columns(3)
        with col1:
            new_code = st.text_input(f"{t('currency_code')} ({t('currency_code_example')})", max_chars=3)
        with col2:
            new_name = st.text_input(f"{t('currency_name')} ({t('currency_name_example')})")
        with col3:
            new_symbol = st.text_input(f"{t('currency_symbol')} ({t('symbol_example')})", max_chars=3)
        
        if st.button(t("add_currency_button"), type="primary"):
            success, message = add_currency(new_code, new_name, new_symbol)
            if success:
                st.success(f"✅ {message}")
                st.rerun()
            else:
                st.error(f"❌ {message}")
        
        # Edit currency
        st.markdown("---")
        st.write(t("edit_currency_section"))
        
        edit_code = st.selectbox(
            t("select_currency_edit"),
            options=sorted(st.session_state.data["currencies"].keys()),
            key="edit_select"
        )
        
        current = st.session_state.data["currencies"][edit_code]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            edited_code = st.text_input(t("new_currency_code"), value=edit_code, max_chars=3, key="edit_code")
        with col2:
            edited_name = st.text_input(t("new_currency_name"), value=current["name"], key="edit_name")
        with col3:
            edited_symbol = st.text_input(t("new_symbol"), value=current.get("symbol", ""), max_chars=3, key="edit_symbol")
        
        if st.button(t("update_currency_button"), type="primary"):
            success, message = edit_currency(edit_code, edited_code, edited_name, edited_symbol)
            if success:
                st.success(f"✅ {message}")
                st.rerun()
            else:
                st.error(f"❌ {message}")
        
        # Remove currency
        st.markdown("---")
        st.write(t("remove_currency_section"))
        
        remove_code = st.selectbox(
            t("select_currency_remove"),
            options=sorted(st.session_state.data["currencies"].keys()),
            key="remove_select"
        )
        
        if st.button(t("remove_currency_button"), type="secondary"):
            success, message = remove_currency(remove_code)
            if success:
                st.success(f"✅ {message}")
                st.rerun()
            else:
                st.error(f"❌ {message}")
    
    # ============= TAB 3: MANAGE RATES =============
    with tab3:
        st.subheader(t("rates_title"))
        
        # Display current rates
        st.write(t("current_rates"))
        
        rates_data = []
        for key, rate in sorted(st.session_state.data["rates"].items()):
            from_code, to_code = key.split("_")
            rates_data.append({
                t("table_from"): from_code,
                t("table_to"): to_code,
                t("table_rate"): f"{rate:.6f}"
            })
        
        st.dataframe(rates_data, width='stretch', hide_index=True)
        
        # Set new rate
        st.markdown("---")
        st.write(t("set_rate_section"))
        
        col1, col2, col3 = st.columns(3)
        with col1:
            rate_from = st.selectbox(
                t("from_currency_rate"),
                options=sorted(st.session_state.data["currencies"].keys()),
                key="rate_from"
            )
        with col2:
            rate_to = st.selectbox(
                t("to_currency_rate"),
                options=sorted(st.session_state.data["currencies"].keys()),
                key="rate_to"
            )
        with col3:
            rate_value = st.number_input(
                t("conversion_rate_input"),
                min_value=0.0001,
                value=1.0,
                step=0.0001,
                format="%.6f"
            )
        
        if st.button(t("set_rate_button"), type="primary"):
            success, message = set_rate(rate_from, rate_to, rate_value)
            if success:
                st.success(f"✅ {message}")
                st.rerun()
            else:
                st.error(f"❌ {message}")
    
    # ============= TAB 4: HISTORY =============
    with tab4:
        st.subheader(t("history_title"))
        
        if st.session_state.data["history"]:
            history_data = []
            for entry in reversed(st.session_state.data["history"]):
                history_data.append({
                    t("history_time"): entry["timestamp"].split("T")[1][:8],
                    t("history_from"): f"{entry['amount']} {entry['from']}",
                    t("history_to"): f"{entry['converted']} {entry['to']}",
                    t("history_rate"): f"{entry['rate']:.6f}"
                })
            
            st.dataframe(history_data, width='stretch', hide_index=True)
            
            if st.button(t("clear_history_button"), type="secondary"):
                st.session_state.data["history"] = []
                save_data(st.session_state.data)
                st.rerun()
        else:
            st.info(t("no_history"))


if __name__ == "__main__":
    main()
