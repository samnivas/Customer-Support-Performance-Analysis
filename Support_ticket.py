import os
import pandas as pd
from sqlalchemy import create_engine


df = pd.read_csv("C:\\Users\\mpted\\Downloads\\support_tickets.csv")
# print(df.head()) # to check whether there is data
# print(df.info()) # to check the details of the data, data type, memory usage
# print(df.isnull().sum()) # to handle missing data

    # change the format of date according to python format
df['Submission_Date'] = pd.to_datetime(df['Submission_Date'])
df = df.drop_duplicates() # if any duplicates will drop

    # status bar : if time is below 24 hours it's marked as Met
df["SLA_Status"] = df["Resolution_Time_Hours"].apply(lambda x: 'Met' if x<= 24 else 'Breached')
    # Extract month name from submission date
df['Month'] = df["Submission_Date"].dt.month_name()
    # save cleaned data
df.to_csv("Cleaned_support_tickets.csv",index = False)

    # to get info where it saves
print(os.getcwd())
    # upload to MySQL
engine = create_engine("mysql+pymysql://root:@localhost:3306/support_db")
df.to_sql("support_tickets",engine,index=False, if_exists="replace")
print("Data uploaded successfully")

