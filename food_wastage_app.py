import streamlit as st
import sqlite3
from datetime import date

# ---------------- DB Functions ---------------- #
def create_usertable():
    c.execute('CREATE TABLE IF NOT EXISTS users(username TEXT, password TEXT, role TEXT)')

def add_userdata(username, password, role):
    c.execute('INSERT INTO users(username,password,role) VALUES (?,?,?)', (username, password, role))
    conn.commit()

def login_user(username, password):
    c.execute('SELECT * FROM users WHERE username =? AND password = ?', (username, password))
    return c.fetchall()

def create_donation_table():
    c.execute('''CREATE TABLE IF NOT EXISTS donations(
                    donor TEXT,
                    food_item TEXT,
                    quantity INTEGER,
                    expiry TEXT,
                    location TEXT,
                    status TEXT)''')

def add_donation(donor, food_item, quantity, expiry, location):
    c.execute('INSERT INTO donations(donor, food_item, quantity, expiry, location, status) VALUES (?,?,?,?,?,?)',
              (donor, food_item, quantity, expiry, location, "Pending"))
    conn.commit()

def get_donations_by_donor(donor):
    c.execute('SELECT food_item, quantity, expiry, location, status FROM donations WHERE donor=?', (donor,))
    return c.fetchall()

def get_all_donations():
    c.execute('SELECT donor, food_item, quantity, expiry, location, status FROM donations')
    return c.fetchall()

# ---------------- Streamlit App ---------------- #
st.set_page_config(page_title="Food Wastage Management", layout="wide")

conn = sqlite3.connect('foodwaste.db')
c = conn.cursor()

create_usertable()
create_donation_table()

menu = ["Home", "Login", "SignUp"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Home":
    st.title("🍽 Food Wastage Management System")
    st.write("Connecting Donors with NGOs to reduce food waste.")

elif choice == "SignUp":
    st.subheader("Create New Account")
    new_user = st.text_input("Username")
    new_password = st.text_input("Password", type='password')
    role = st.selectbox("Role", ["Donor", "NGO"])

    if st.button("Signup"):
        add_userdata(new_user, new_password, role)
        st.success("Account created successfully!")
        st.info("Go to Login Menu to login")

elif choice == "Login":
    st.subheader("Login Section")

    username = st.text_input("Username")
    password = st.text_input("Password", type='password')
    if st.button("Login"):
        result = login_user(username, password)
        if result:
            role = result[0][2]
            st.success(f"Logged in as {username} ({role})")

            # ------------- Donor Dashboard ------------- #
            if role == "Donor":
                st.subheader("Donor Dashboard")
                with st.form("donation_form"):
                    food_item = st.text_input("🍲 Food Item Name")
                    quantity = st.number_input("📦 Quantity (kg/packets)", min_value=1)
                    expiry_date = st.date_input("📅 Expiry Date", min_value=date.today())
                    location = st.text_input("📍 Pickup Location")
                    submit = st.form_submit_button("Add Donation")

                    if submit:
                        add_donation(username, food_item, quantity, str(expiry_date), location)
                        st.success("✅ Donation added successfully!")

                st.subheader("📋 Your Donations")
                donations = get_donations_by_donor(username)
                if donations:
                    st.table(donations)
                else:
                    st.info("No donations yet.")

            # ------------- NGO Dashboard ------------- #
            elif role == "NGO":
                st.subheader("NGO Dashboard - Available Donations")
                donations = get_all_donations()
                if donations:
                    st.table(donations)
                else:
                    st.info("No donations available right now.")

        else:
            st.error("Incorrect Username/Password")
