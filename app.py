import streamlit as st
import pandas as pd

st.title("Madrid vs US Lifestyle Comparison 🌍")

st.header("Cost of Living Example")

data = {
    "Category": ["Coffee", "Lunch", "Monthly Transit Pass", "Rent (Student Housing)"],
    "Madrid (€)": [2, 12, 22, 800],
    "US ($)": [5, 18, 100, 1800]
}
df = pd.DataFrame(data)

st.dataframe(df)
st.header("Study Abroad Insights")

st.write("""
During my semester in Madrid, I observed that public transportation was significantly
more affordable and widely used than in many U.S. cities. Daily expenses such as coffee,
lunch, and transportation were generally lower, contributing to a different lifestyle
and spending pattern.
""")
st.dataframe(df)
st.header("Study Abroad Insights")

st.write("""
During my semester abroad in Madrid, I observed significant differences in daily
expenses, transportation habits, and consumer behavior compared to the United States.

Madrid's extensive public transportation network and walkable city design reduce
transportation costs, while lower food and beverage prices contribute to a different
lifestyle and spending pattern.
""")
st.header("Cost Comparison")

st.bar_chart(
    df.set_index("Category")[["Madrid (€)", "US ($)"]]
)
