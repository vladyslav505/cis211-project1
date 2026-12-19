"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Vlad's Learning Portfolio")
    st.caption("CIS 211 | Student portfolio")
    st.write("Welcome to my learning portfolio. I use Vlad as a public alias, and my coursework explores how technology can support everyday business decisions. This portfolio is intended for classmates and visitors who are learning basic Python and Streamlit. The coursework page introduces two class exercises that use structured data and interactive calculations. The event planner demonstrates a simple way to compare event costs with a budget, using fictional prices and clearly displayed results.")

    st.subheader("Skills")
    # A list keeps all skill names together for easy updates.
    skills = ["Python basics", "Lists and dictionaries", "Streamlit widgets", "Testing calculations", "Data visualization"]
    for skill in skills:
        st.write(f"- {skill}")

    st.subheader("Profile")
    # Each dictionary key identifies the corresponding profile detail.
    profile = {"Course": "CIS 211", "Area of study": "Business", "Focus": "Practical Python applications"}
    for label, value in profile.items():
        st.write(f"**{label}:** {value}")


def coursework_page():
    st.title("Coursework Showcase")

    st.subheader("Lab 4: Campus Rescue Station")
    st.write("Campus Rescue Station was a basic Streamlit page for a fictional campus service. It used lists and dictionaries to organize information and display it in a web interface. One useful concept is that a loop can display list items without a separate display command for each item.")

    st.subheader("Lab 5: Bright Bakery Interactive Order Calculator")
    st.write("Bright Bakery was an interactive order calculator for a fictional bakery. It used input controls for the product, quantity and fulfillment method. The app displayed the quote, menu prices and a sample sales chart. A useful takeaway is that changing a widget can update the calculation using the new value.")


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")
    attendees = st.number_input("Attendees", min_value=1, max_value=200, value=20, step=1)
    package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room", list(ROOM_FEES.keys()))
    budget = st.number_input("Budget ($)", min_value=0.0, max_value=2000.0, value=100.0, step=0.01, format="%.2f")
    show_chart = st.checkbox("Show cost chart", value=True)
    result = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, result["total"])
    left, right = st.columns(2)
    with left:
        st.write(f"Refreshment subtotal: ${result['subtotal']:.2f}")
        st.write(f"Refreshment discount: ${result['discount']:.2f}")
        st.write(f"Room fee: ${result['room_fee']:.2f}")
    with right:
        st.metric("Total estimate", f"${result['total']:.2f}")
        # Display negative balances with the minus sign before the dollar sign.
        balance_display = f"-${abs(remaining):.2f}" if remaining < 0 else f"${remaining:.2f}"
        st.metric("Remaining budget", balance_display)
    # Equality means exactly enough budget, so it belongs in the nonnegative case.
    if remaining >= 0:
        st.success("Within budget")
        if remaining == 0:
            st.caption("Your budget exactly covers the estimate.")
        else:
            st.caption(f"You have ${remaining:.2f} left in your budget.")
    else:
        st.warning("Over budget")
        st.caption(f"You need ${abs(remaining):.2f} more to cover this estimate.")
    components = {"Component": ["Refreshments after discount", "Room"],
                  "Cost ($)": [round(result["subtotal"] - result["discount"], 2), result["room_fee"]]}
    st.subheader("Cost components")
    st.dataframe(components, hide_index=True)
    # The total is not a third component; adding it would count the costs twice.
    if show_chart:
        st.bar_chart(components, x="Component", y="Cost ($)")
    with st.expander("How the estimate works"):
        st.write("At 50 or more attendees, refreshments receive a 10% discount. The room fee is added "
                 "after that discount. Rates are fictional; there is no tax, booking, or payment.")


# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
