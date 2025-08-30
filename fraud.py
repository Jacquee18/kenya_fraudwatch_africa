import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel('Updated_fraud_detection_results.xlsx')

st.title('Fraud Detection Dashboard')

# Sidebar filters
st.sidebar.header("Filter Options")
selected_locations = st.sidebar.multiselect('Select Location(s)', df['Location'].unique())
selected_transaction_types = st.sidebar.multiselect('Select Transaction Type(s)', df['Transaction_type'].unique())
selected_device_types = st.sidebar.multiselect('Select Device Type(s)', df['device_type'].unique())
selected_network_providers = st.sidebar.multiselect('Select Network Provider(s)', df['network_provider'].unique())
selected_user_types = st.sidebar.multiselect('Select User Type(s)', df['user_type'].unique())

filtered_df = df.copy()
if selected_locations:
    filtered_df = filtered_df[filtered_df['Location'].isin(selected_locations)]
if selected_transaction_types:
    filtered_df = filtered_df[filtered_df['Transaction_type'].isin(selected_transaction_types)]
if selected_device_types:
    filtered_df = filtered_df[filtered_df['device_type'].isin(selected_device_types)]
if selected_network_providers:
    filtered_df = filtered_df[filtered_df['network_provider'].isin(selected_network_providers)]
if selected_user_types:
    filtered_df = filtered_df[filtered_df['user_type'].isin(selected_user_types)]

# Download button
st.sidebar.download_button(
    "Download Filtered Data",
    filtered_df.to_csv(index=False),
    "filtered_data.csv"
)

# Feedback form
with st.sidebar.expander("Feedback"):
    feedback = st.text_area("Your feedback")
    if st.button("Submit Feedback"):
        st.success("Thank you for your feedback!")

# Summary metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Transactions", len(filtered_df))
col2.metric("Fraudulent Transactions", filtered_df['Fraud'].sum())
col3.metric("Fraud Rate (%)", f"{100 * filtered_df['Fraud'].mean():.2f}")

with st.expander("Raw Data:"):
     st.dataframe(filtered_df)

# Tabs for visualizations
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11 = st.tabs([
    "Anomaly Flag", "Transaction Amount", "Fraudulent Txns", "Txn Type Dist",
    "Txn by Location", "Txn by Device", "Txn by Network", "User Type Count",
    "User Type Pie", "Amount by Type", "Anomaly Pie"
])

with tab1:
    st.info("Shows the distribution of anomaly flags in the filtered data.")
    fig, ax = plt.subplots()
    sns.countplot(data=filtered_df, x='anomaly_flag', order=filtered_df['anomaly_flag'].value_counts().index, ax=ax)
    plt.title('Distribution of Anomaly Flag')
    plt.xlabel('Anomaly Flag')
    plt.ylabel('Count')
    st.pyplot(fig)

with tab2:
    st.info("Shows the distribution of transaction amounts.")
    fig, ax = plt.subplots()
    sns.histplot(data=filtered_df, x='Amount', kde=True, ax=ax)
    plt.title('Distribution of Transaction Amounts')
    plt.xlabel('Amount')
    plt.ylabel('Frequency')
    st.pyplot(fig)

with tab3:
    st.info("Details of fraudulent transactions in the filtered data.")
    fraudulent_df = filtered_df[filtered_df['Fraud'] == 1]
    st.dataframe(fraudulent_df)

with tab4:
    st.info("Distribution of transaction types.")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.countplot(data=filtered_df, y='Transaction_type', order=filtered_df['Transaction_type'].value_counts().index, ax=ax)
    ax.set_title('Distribution of Transaction Types')
    ax.set_xlabel('Count')
    ax.set_ylabel('Transaction Type')
    st.pyplot(fig)

with tab5:
    st.info("Transaction count by location.")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.countplot(data=filtered_df, y='Location', order=filtered_df['Location'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by Location')
    ax.set_xlabel('Count')
    ax.set_ylabel('Location')
    st.pyplot(fig)

with tab6:
    st.info("Transaction count by device type.")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.countplot(data=filtered_df, y='device_type', order=filtered_df['device_type'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by Device Type')
    ax.set_xlabel('Count')
    ax.set_ylabel('Device Type')
    st.pyplot(fig)

with tab7:
    st.info("Transaction count by network provider.")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.countplot(data=filtered_df, y='network_provider', order=filtered_df['network_provider'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by Network Provider')
    ax.set_xlabel('Count')
    ax.set_ylabel('Network Provider')
    st.pyplot(fig)

with tab8:
    st.info("Transaction count by user type.")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.countplot(data=filtered_df, y='user_type', order=filtered_df['user_type'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by User Type')
    ax.set_xlabel('Count')
    ax.set_ylabel('User Type')
    st.pyplot(fig)

with tab9:
    st.info("Pie chart of transaction distribution by user type.")
    user_type_counts = filtered_df['user_type'].value_counts()
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(user_type_counts, labels=user_type_counts.index, autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
    ax.set_title('Distribution of Transaction by User Type')
    ax.axis('equal')
    st.pyplot(fig)

with tab10:
    st.info("Boxplot of transaction amount by transaction type.")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(data=filtered_df, x='Amount', y='Transaction_type', ax=ax)
    plt.title('Transaction Amount by Transaction Type')
    plt.xlabel('Amount')
    plt.ylabel('Transaction Type')
    st.pyplot(fig)

with tab11:
    st.info("Pie chart of anomaly flag distribution.")
    anomaly_flag_counts = filtered_df['anomaly_flag'].value_counts()
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(anomaly_flag_counts, labels=anomaly_flag_counts.index, autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
    ax.set_title('Distribution of Anomaly Flag')
    ax.axis('equal')
    st.pyplot(fig)

# Optional: Fraud trend over time if you have a 'Date' column
if 'Date' in filtered_df.columns:
    st.header("Fraudulent Transactions Over Time")
    trend = filtered_df[filtered_df['Fraud'] == 1].groupby('Date').size()
    st.line_chart(trend)