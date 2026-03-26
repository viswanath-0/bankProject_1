import streamlit as st

# ---------- Page Config ----------
st.set_page_config(page_title="Smart Bank", page_icon="🏦", layout="wide")

# ---------- Custom CSS (3D UI) ----------
st.markdown("""
<style>

/* Background Gradient */
.stApp {
    background: linear-gradient(135deg, #1f4037, #99f2c8);
    color: white;
}

/* Glass Card */
.card {
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    margin-bottom: 20px;
}

/* Title */
.title {
    font-size: 45px;
    font-weight: bold;
    text-align: center;
    color: white;
}

/* Welcome */
.welcome {
    font-size: 26px;
    margin-top: 10px;
    margin-bottom: 20px;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(45deg, #00c6ff, #0072ff);
    color: white;
    border-radius: 12px;
    padding: 10px 20px;
    border: none;
    transition: 0.3s;
}
.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 15px rgba(0,114,255,0.7);
}

/* Input fields */
input {
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)

# ---------- Business Logic ----------
class BankApp:
    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"✅ Withdrawn ₹{amount}"
        return "❌ Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"✅ Deposited ₹{amount}"

    def update_mobile(self, new_num):
        if new_num.isdigit() and len(new_num) >= 10:
            self.mobile_number = new_num
            return "✅ Mobile Updated"
        return "❌ Invalid Number"

# ---------- Session ----------
if "user" not in st.session_state:
    st.session_state.user = None

# ---------- Title ----------
st.markdown('<div class="title">🏦 Smart Bank</div>', unsafe_allow_html=True)

# ---------- Welcome Message ----------
if st.session_state.user:
    name = st.session_state.user.name
    st.markdown(f'<div class="welcome">👋 Hi {name}, Welcome back!</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="welcome">👋 Welcome! Please create your account</div>', unsafe_allow_html=True)

# ---------- Sidebar ----------
menu = st.sidebar.radio("📌 Navigation", [
    "Create Account", "Dashboard", "Deposit", "Withdraw", "Update Mobile"
])

# ---------- Create Account ----------
if menu == "Create Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🆕 Create Account")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Name")
        acc_no = st.text_input("Account Number")

    with col2:
        age = st.number_input("Age", min_value=1)
        mobile = st.text_input("Mobile Number")

    balance = st.number_input("Initial Balance", min_value=0)

    if st.button("🚀 Create Account"):
        st.session_state.user = BankApp(name, acc_no, age, mobile, balance)
        st.success("🎉 Account Created Successfully!")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- Dashboard ----------
elif menu == "Dashboard":
    if st.session_state.user:
        user = st.session_state.user

        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.markdown(f"### 👤 {user.name}")
        st.write(f"💳 Account Number: {user.account_number}")
        st.write(f"📱 Mobile: {user.mobile_number}")

        st.markdown(f"## 💰 Balance: ₹{user.balance}")

        # Progress bar for visual effect
        st.progress(min(user.balance / 100000, 1.0))

        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("⚠️ Create account first")

# ---------- Deposit ----------
elif menu == "Deposit":
    if st.session_state.user:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        amount = st.number_input("Enter Amount", min_value=0)

        if st.button("💰 Deposit"):
            msg = st.session_state.user.deposit(amount)
            st.success(msg)

        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("⚠️ Create account first")

# ---------- Withdraw ----------
elif menu == "Withdraw":
    if st.session_state.user:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        amount = st.number_input("Enter Amount", min_value=0)

        if st.button("🏧 Withdraw"):
            msg = st.session_state.user.withdraw(amount)
            st.info(msg)

        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("⚠️ Create account first")

# ---------- Update Mobile ----------
elif menu == "Update Mobile":
    if st.session_state.user:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        new_mobile = st.text_input("New Mobile Number")

        if st.button("📱 Update"):
            msg = st.session_state.user.update_mobile(new_mobile)
            st.success(msg)

        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.warning("⚠️ Create account first")