import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel('Updated_fraud_detection_results.xlsx')

st.title('Fraud Detection Dashboard')

# Summary metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Transactions", len(df))
col2.metric("Fraudulent Transactions", df['Fraud'].sum())
col3.metric("Fraud Rate (%)", f"{100 * df['Fraud'].mean():.2f}")

st.write("Raw Data:")
st.dataframe(df)

# Tabs for visualizations
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11 = st.tabs([
    "Anomaly Flag", "Transaction Amount", "Fraudulent Txns", "Txn Type Dist",
    "Txn by Location", "Txn by Device", "Txn by Network", "User Type Count",
    "User Type Pie", "Amount by Type", "Anomaly Pie"
])

with tab1:
    st.header("Anomaly Flag Distribution")
    fig, ax = plt.subplots()
    sns.countplot(data=df, x='anomaly_flag', order=df['anomaly_flag'].value_counts().index, ax=ax)
    plt.title('Distribution of Anomaly Flag')
    plt.xlabel('Anomaly Flag')
    plt.ylabel('Count')
    st.pyplot(fig)

with tab2:
    st.header("Transaction Amount Distribution")
    fig, ax = plt.subplots()
    sns.histplot(data=df, x='Amount', kde=True, ax=ax)
    plt.title('Distribution of Transaction Amounts')
    plt.xlabel('Amount')
    plt.ylabel('Frequency')
    st.pyplot(fig)

with tab3:
    st.header("Fraudulent Transactions")
    fraudulent_df = df[df['Fraud'] == 1]
    st.write("Details of Fraudulent Transactions:")
    st.dataframe(fraudulent_df)

with tab4:
    st.header("Distribution of Transaction Types")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.countplot(data=df, y='Transaction_type', order=df['Transaction_type'].value_counts().index, ax=ax)
    ax.set_title('Distribution of Transaction Types')
    ax.set_xlabel('Count')
    ax.set_ylabel('Transaction Type')
    st.pyplot(fig)

with tab5:
    st.header("Transaction Count by Location")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.countplot(data=df, y='Location', order=df['Location'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by Location')
    ax.set_xlabel('Count')
    ax.set_ylabel('Location')
    st.pyplot(fig)

with tab6:
    st.header("Transaction Count by Device Type")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.countplot(data=df, y='device_type', order=df['device_type'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by Device Type')
    ax.set_xlabel('Count')
    ax.set_ylabel('Device Type')
    st.pyplot(fig)

with tab7:
    st.header("Transaction Count by Network Provider")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.countplot(data=df, y='network_provider', order=df['network_provider'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by Network Provider')
    ax.set_xlabel('Count')
    ax.set_ylabel('Network Provider')
    st.pyplot(fig)

with tab8:
    st.header("Transaction Count by User Type")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.countplot(data=df, y='user_type', order=df['user_type'].value_counts().index, ax=ax)
    ax.set_title('Transaction Count by User Type')
    ax.set_xlabel('Count')
    ax.set_ylabel('User Type')
    st.pyplot(fig)

with tab9:
    st.header("Distribution of Transaction by User Type (Pie)")
    user_type_counts = df['user_type'].value_counts()
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(user_type_counts, labels=user_type_counts.index, autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
    ax.set_title('Distribution of Transaction by User Type')
    ax.axis('equal')
    st.pyplot(fig)

with tab10:
    st.header("Transaction Amount by Transaction Type")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(data=df, x='Amount', y='Transaction_type', ax=ax)
    plt.title('Transaction Amount by Transaction Type')
    plt.xlabel('Amount')
    plt.ylabel('Transaction Type')
    st.pyplot(fig)

with tab11:
    st.header("Anomaly Flag Pie Chart")
    anomaly_flag_counts = df['anomaly_flag'].value_counts()
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.pie(anomaly_flag_counts, labels=anomaly_flag_counts.index, autopct='%1.1f%%', startangle=90, colors=sns.color_palette('pastel'))
    ax.set_title('Distribution of Anomaly Flag')
    ax.axis('equal')
    st.pyplot(fig)

st.header("Anomaly Flag Distribution")
fig, ax = plt.subplots()
sns.countplot(data=df, x='anomaly_flag', order=df['anomaly_flag'].value_counts().index, ax=ax)
plt.title('Distribution of Anomaly Flag')
plt.xlabel('Anomaly Flag')
plt.ylabel('Count')
st.pyplot(fig)

st.header("Transaction Amount Distribution")
fig, ax = plt.subplots()
sns.histplot(data=df, x='Amount', kde=True, ax=ax)
plt.title('Distribution of Transaction Amounts')
plt.xlabel('Amount')
plt.ylabel('Frequency')
st.pyplot(fig)

st.header("Fraudulent Transactions")
fraudulent_df = df[df['Fraud'] == 1]
st.write("Details of Fraudulent Transactions:")
st.dataframe(fraudulent_df)

st.sidebar.header("Filter Options")
selected_locations = st.sidebar.multiselect('Select Location(s)', df['Location'].unique())
selected_transaction_types = st.sidebar.multiselect('Select Transaction Type(s)', df['Transaction_type'].unique())

filtered_df = df.copy()
if selected_locations:
    filtered_df = filtered_df[filtered_df['Location'].isin(selected_locations)]
if selected_transaction_types:
    filtered_df = filtered_df[filtered_df['Transaction_type'].isin(selected_transaction_types)]

st.header("Filtered Transactions")
st.dataframe(filtered_df)

st.header("Transaction Amount by Transaction Type")
fig, ax = plt.subplots(figsize=(12, 6))
sns.boxplot(data=df, x='Amount', y='Transaction_type', ax=ax)
plt.title('Transaction Amount by Transaction Type')
plt.xlabel('Amount')
plt.ylabel('Transaction Type')
st.pyplot(fig)