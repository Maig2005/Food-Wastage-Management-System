
# 🍽️ Food Wastage Management System

A simple system using **Streamlit + SQLite** to connect food providers and receivers, reducing food wastage.

## Features
- User roles: **Admin**, **Provider**, **Receiver**
- Providers: Add food listings with expiry dates
- Receivers: Claim available food
- Admin: View stats, charts, monitor usage
- SQLite database backend

## Demo Logins
- Admin → `admin` / `admin123`
- Provider → `prov1` / `prov123` (also `prov2`)
- Receiver → `recv1` / `recv123` (also `recv2`)

## Run Locally
```bash
pip install -r requirements.txt
streamlit run food_wastage_app.py
```
