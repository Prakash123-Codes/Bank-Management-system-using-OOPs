
import streamlit as st
from main import Bank

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="wide"
)

# ---------------- SIDEBAR ----------------

st.sidebar.title("My Bank")
st.sidebar.write("Bank Management System")

menu = st.sidebar.radio(
    "Select an Option",
    [
        "Dashboard",
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Account Details",
        "Update Details",
        "Delete Account"
    ]
)

user = Bank()

# ---------------- DASHBOARD ----------------

if menu == "Dashboard":

    st.title("🏦 Bank Dashboard")
    st.write("Welcome to your Bank Management System")

    total_accounts = len(Bank.data)
    total_balance = sum(
        account["Balance"] for account in Bank.data
    )

    col1, col2 = st.columns(2)

    col1.metric("Total Accounts", total_accounts)
    col2.metric("Total Balance", f"Rs. {total_balance:,.2f}")

    st.divider()

    st.subheader("Account Holders")

    if Bank.data:
        st.dataframe(
            [
                {
                    "Name": account["name"],
                    "Account Number": account["AccountNumber"],
                    "Balance": account["Balance"]
                }
                for account in Bank.data
            ],
            use_container_width=True
        )
    else:
        st.info("No accounts found.")


# ---------------- CREATE ACCOUNT ----------------

elif menu == "Create Account":

    st.title("📝 Create New Account")

    with st.form("create_account"):

        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=1, max_value=120)
        email = st.text_input("Email")
        pin = st.text_input("4 Digit PIN", type="password")

        submit = st.form_submit_button("Create Account")

        if submit:

            if not name or not email:
                st.error("Please fill all fields.")

            elif age < 18:
                st.error("Age must be 18 or above.")

            elif not pin.isdigit() or len(pin) != 4:
                st.error("PIN must contain exactly 4 digits.")

            else:
                info = {
                    "name": name,
                    "age": int(age),
                    "Email": email,
                    "Pin": int(pin),
                    "AccountNumber": Bank._Bank__accountgenerate(),
                    "Balance": 0
                }

                Bank.data.append(info)
                Bank._Bank__update()

                st.success("Account Created Successfully!")

                st.code(info["AccountNumber"])
                st.warning("Save your account number!")


# ---------------- DEPOSIT MONEY ----------------

elif menu == "Deposit Money":

    st.title("💰 Deposit Money")

    with st.form("deposit"):

        accnumber = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password")
        amount = st.number_input("Amount", min_value=0, step=100)

        submit = st.form_submit_button("Deposit")

        if submit:

            userdata = [
                i for i in Bank.data
                if i["AccountNumber"] == accnumber
                and str(i["Pin"]) == pin
            ]

            if not userdata:
                st.error("Invalid Account Number or PIN.")

            elif amount <= 0 or amount > 10000:
                st.error("Deposit amount must be between 1 and 10000.")

            else:
                userdata[0]["Balance"] += amount
                Bank._Bank__update()

                st.success("Money Deposited Successfully!")
                st.metric(
                    "Updated Balance",
                    f"Rs. {userdata[0]['Balance']:,}"
                )


# ---------------- WITHDRAW MONEY ----------------

elif menu == "Withdraw Money":

    st.title("💸 Withdraw Money")

    with st.form("withdraw"):

        accnumber = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password")
        amount = st.number_input("Amount", min_value=0, step=100)

        submit = st.form_submit_button("Withdraw")

        if submit:

            userdata = [
                i for i in Bank.data
                if i["AccountNumber"] == accnumber
                and str(i["Pin"]) == pin
            ]

            if not userdata:
                st.error("Invalid Account Number or PIN.")

            elif amount <= 0 or amount > 10000:
                st.error("Withdrawal must be between 1 and 10000.")

            elif userdata[0]["Balance"] < amount:
                st.error("Insufficient Balance.")

            else:
                userdata[0]["Balance"] -= amount
                Bank._Bank__update()

                st.success("Withdrawal Successful!")
                st.metric(
                    "Remaining Balance",
                    f"Rs. {userdata[0]['Balance']:,}"
                )


# ---------------- ACCOUNT DETAILS ----------------

elif menu == "Account Details":

    st.title("👤 Account Details")

    with st.form("details"):

        accnumber = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password")

        submit = st.form_submit_button("View Details")

        if submit:

            userdata = [
                i for i in Bank.data
                if i["AccountNumber"] == accnumber
                and str(i["Pin"]) == pin
            ]

            if not userdata:
                st.error("Account Not Found.")

            else:
                account = userdata[0]

                st.success("Account Found!")

                st.write("**Name:**", account["name"])
                st.write("**Age:**", account["age"])
                st.write("**Email:**", account["Email"])
                st.write("**Account Number:**", account["AccountNumber"])
                st.metric("Balance", f"Rs. {account['Balance']:,}")


# ---------------- UPDATE DETAILS ----------------

elif menu == "Update Details":

    st.title("✏️ Update Account Details")

    with st.form("update"):

        accnumber = st.text_input("Account Number")
        pin = st.text_input("Current PIN", type="password")

        new_name = st.text_input("New Name (optional)")
        new_email = st.text_input("New Email (optional)")
        new_pin = st.text_input("New PIN (optional)", type="password")

        submit = st.form_submit_button("Update Details")

        if submit:

            userdata = [
                i for i in Bank.data
                if i["AccountNumber"] == accnumber
                and str(i["Pin"]) == pin
            ]

            if not userdata:
                st.error("Account Not Found.")

            elif new_pin and (
                not new_pin.isdigit() or len(new_pin) != 4
            ):
                st.error("New PIN must contain exactly 4 digits.")

            else:
                account = userdata[0]

                if new_name.strip():
                    account["name"] = new_name

                if new_email.strip():
                    account["Email"] = new_email

                if new_pin:
                    account["Pin"] = int(new_pin)

                Bank._Bank__update()

                st.success("Details Updated Successfully!")


# ---------------- DELETE ACCOUNT ----------------

elif menu == "Delete Account":

    st.title("🗑️ Delete Account")

    with st.form("delete"):

        accnumber = st.text_input("Account Number")
        pin = st.text_input("PIN", type="password")

        confirm = st.checkbox("I want to permanently delete my account.")

        submit = st.form_submit_button("Delete Account")

        if submit:

            userdata = [
                i for i in Bank.data
                if i["AccountNumber"] == accnumber
                and str(i["Pin"]) == pin
            ]

            if not userdata:
                st.error("Account Not Found.")

            elif not confirm:
                st.warning("Please confirm account deletion.")

            else:
                Bank.data.remove(userdata[0])
                Bank._Bank__update()

                st.success("Account Deleted Successfully!")
