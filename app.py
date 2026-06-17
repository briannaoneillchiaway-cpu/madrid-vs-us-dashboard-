import streamlit as st
import pandas as pd

st.title("Madrid vs U.S. Consumer Spending & Lifestyle Dashboard 🌍")

st.header("Cost of Living Example")

data = {
    "Category": [
        "Coffee",
        "Lunch",
        "Dinner",
        "Monthly Transit Pass",
        "Gym Membership",
        "Movie Ticket",
        "Phone Plan",
        "Groceries (Monthly)",
        "Rent (Student Housing)",
        "Weekend Trip"
    ],

    "Madrid (€)": [
        2,
        12,
        15,
        22,
        35,
        9,
        20,
        250,
        800,
        120
    ],

    "US ($)": [
        5,
        18,
        30,
        100,
        70,
        15,
        60,
        450,
        1800,
        250
    ]
}  
df = pd.DataFrame(data)



st.dataframe(df)
st.header("Cost Comparison Chart")

chart_df = df.set_index("Category")
st.bar_chart(chart_df)
housing_data = {
    "Category": [
        "Student Housing",
        "1-Bedroom Apartment",
        "Utilities",
        "Internet"
    ],
    "Madrid": [800, 1200, 120, 35],
    "US": [1800, 2500, 200, 80]
}

housing_df = pd.DataFrame(housing_data)

st.header("Housing Cost Comparison")
st.bar_chart(housing_df.set_index("Category"))

transport_data = {
    "Category": [
        "Monthly Pass",
        "Gasoline (1 Gallon)",
        "Taxi Ride"
    ],
    "Madrid": [22, 6, 8],
    "US": [100, 4, 15]
}

transport_df = pd.DataFrame(transport_data)

st.header("Transportation Cost Comparison")
st.bar_chart(transport_df.set_index("Category"))
st.header("Key Findings")

st.success("""
A student living in Madrid could spend substantially less on housing and transportation than a comparable student in many major U.S. cities.
""")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Monthly Rent Savings", "$1000")
col2.metric("Transit Savings", "$78")
col3.metric("Coffee Savings", "$3")
col4.metric("Grocery Savings", "$200")
city = st.selectbox(
    "Choose Comparison",
    [
        "Madrid vs US",
        "Madrid vs New York",
        "Madrid vs Miami",
        "Madrid vs Chicago",
        "Madrid vs Los Angeles"
    ]
)
st.write("""
This dashboard compares the cost of living and consumer spending patterns
between Madrid and the United States using housing, transportation, and food-related expenses.
""")

st.header("Methodology")

st.write("""
Values are illustrative estimates based on publicly available cost-of-living data.
This dashboard was created for educational and portfolio purposes.
""")
st.header("Consumer Behavior Insights")

st.write("""
Lower housing and transportation costs in Madrid may allow students
to allocate a greater portion of disposable income toward travel,
social activities, dining, and fashion purchases.

These spending differences may influence how international brands
position products and marketing campaigns across regions.
""")
st.header("Study Abroad Perspective")

st.write("""
Having studied abroad in Madrid, I observed major differences in
transportation usage, dining habits, and housing costs compared
to many U.S. cities.

This dashboard combines personal observations with illustrative
cost-of-living data to explore how location can influence
consumer spending and lifestyle choices.
""")


