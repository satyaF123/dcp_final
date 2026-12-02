import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import tkinter as tk
from datetime import datetime
#starting a connection to the database , because write() is called initially
conn  = sqlite3.connect("purchases.db")
df = pd.read_csv('dcp26_a00047588.csv')


#this function is for saving the data entered from option1
def save():
    #store all entries in variables , removing all blank spaces
    item_name = entry1.get().strip().upper()
    category = entry2.get().strip()
    category = category[0].upper() + category[1:]
    date = str(entry3.get()).strip()
    #validate date
    if not valid_date(date):
        #print error and close option 1 window if date is entered incorrectly
        print("invalid date")
        window.destroy()
        return False
    amount = float(entry4.get())
    need = int(entry5.get())
    if need == 1:
        need = "Yes"
    else:
        need = "No"
    quantity = float(entry6.get())
    unit = str(entry7.get()).strip()
    #keeping format consistent , made the habit of storing unit and other columns with the first letter as capital
    unit = unit[0].upper() + unit[1:]
    unit_price = amount/quantity
    store = str(entry8.get()).strip()
    store = store[0].upper() + store[1:]
    discount = int(entry9.get())
    if discount == 1:
        discount = "Yes"
    else:
        discount = "No"
    #creating a new row at the end of the dataframe and storing the variables in the row
    df.loc[len(df)] = [item_name,category,date,"€ "+str(amount),need,quantity,unit,"€ "+str(round(unit_price,4)),store,discount]
    #converting the dataframe into a csv , therefore updating the csv
    df.to_csv('dcp26_a00047588.csv', index=False)
    #writing this into a SQL table within the purchases database
    write(df)
    #destroying the window once all data has been entered and button is pressed
    window.destroy()

#this is the function for the scatter plot of prices of all rows in the data set , colored by their store
def price_scatter():
    conn = sqlite3.connect("purchases.db")
    #sql query is ran selecting the row number , amount and store and is copied into a local dataframe
    df = pd.read_sql_query("SELECT rowid AS row_number, amount, store FROM purchases", conn)
    conn.close()
    #looping through each group(stores) and plotting the individual prices of each row in that group. coloring the datapoint based on the group
    for store, group in df.groupby("store"):
        plt.scatter(group["row_number"], group["amount"], label=store)
    #the scatterplot is row number on the x axis and amount spent on the y axis
    plt.title("Price of every purchase, by store")
    plt.xlabel("Row number")
    plt.ylabel("Amount (€)")
    plt.legend(title="Store")
    plt.tight_layout()
    plt.show()
    



#this is the function for amount spent for items that were needed/not needed
def need_want():
    conn  = sqlite3.connect("purchases.db")
    #an sql query is ran to select the total amount spent , grouped by needed (yes/no) and is ordered by the sum , the reulting table is stored in a local dataframe
    df = pd.read_sql_query("""
    SELECT needed, SUM(amount) AS total
    FROM purchases
    GROUP BY needed
    ORDER BY total
    """, conn)
    conn.close()
    #a bar chart of needed on the y axis and total on the x axis is created
    plt.barh(df["needed"], df["total"])
    plt.title("needed?")
    plt.xlabel("Total spent (€)")
    plt.tight_layout()
    plt.show()

#this is the function for amount spent on each store
def store_spend():
    conn  = sqlite3.connect("purchases.db")
    #an sql query for selecting the total amount spent grouped by store and ordered by total is run and the resulting table is copied to a local dataframe
    df = pd.read_sql_query("""
    SELECT store, SUM(amount) AS total
    FROM purchases
    GROUP BY store
    ORDER BY total
    """, conn)
    conn.close()
    #a bar chart of total on the x axis and store on the y axis is created
    plt.barh(df["store"], df["total"])
    plt.title("Spending by store")
    plt.xlabel("Total spent (€)")
    plt.tight_layout()
    plt.show()

#this is the function for amount spent by each category
def category_spend():
    conn  = sqlite3.connect("purchases.db")
    #an sql query that selects amount sum spent per store group and ordered by total , resulting table is copied to a dataframe
    df = pd.read_sql_query("""
    SELECT Category, SUM(amount) AS total
    FROM purchases
    GROUP BY Category
    ORDER BY total
    """, conn)
    conn.close()
    #a bar chart is created using the dataframe , total on the x axis and category on the y axis
    plt.barh(df["Category"], df["total"])
    plt.title("Spending by category")
    plt.xlabel("Total spent (€)")
    plt.tight_layout()
    plt.show()


def valid_date(text):
    try:
        #compares stripped entered date value with the day-month-year format and checks validity
        datetime.strptime(text.strip(), "%d/%m/%Y")
        return True
    except ValueError:
        return False

#this function is used to load the csv into a sql table
def write(df):
    #create a copy of the dataframe/csv
    db_df = df.copy()
    #formatting amount and unit price as numeric values as they are stored as strings in the csv
    for col in ["amount", "Unit price"]:
        db_df[col] = pd.to_numeric(db_df[col].str.replace("€", "", regex=False).str.strip())
    #formatting date column in the sql table , converting the d-m-y value that i entered into a y=m-d sql standard
    db_df["Date purchased"] = pd.to_datetime(db_df["Date purchased"], dayfirst=True, format="mixed").dt.strftime("%Y-%m-%d")
    #after the new dataframe is created and formatted , it is loaded into the purchases table
    db_df.to_sql("purchases", conn, index=False, if_exists="replace")

#calling write(df) so that an sql table is initialized if we need it later
write(df)

#creating a flag so the user is looping through a menu
flag = True
while flag == True:
    #entering the user choice
    choice = int(input("enter your choice\n"
    "1:new row\n"
    "2:append row\n"
    "3:delete row\n"
    "4:quit\n"
    "5:analytics\n"))
    if choice == 1:
        #creating a window interface for entering a new row , a label above each entry saying what the entry is for
        window = tk.Tk()
        window.geometry("500x500")
        label = tk.Label(window, text="item name")
        label.pack()
        entry1 = tk.Entry(window)
        entry1.pack()
        label = tk.Label(window, text="Category")
        label.pack()
        entry2 = tk.Entry(window)
        entry2.pack()
        label = tk.Label(window, text="Date Purchased")
        label.pack()
        entry3 = tk.Entry(window)
        entry3.pack()
        label = tk.Label(window, text="amount")
        label.pack()
        entry4 = tk.Entry(window)
        entry4.pack()
        label = tk.Label(window, text="needed? 1 for yes , 0 for no")
        label.pack()
        entry5 = tk.Entry(window)
        entry5.pack()
        label = tk.Label(window, text="quantity")
        label.pack()
        entry6 = tk.Entry(window)
        entry6.pack()
        label = tk.Label(window, text="unit")
        label.pack()
        entry7 = tk.Entry(window)
        entry7.pack()
        label = tk.Label(window, text="store")
        label.pack()
        entry8 = tk.Entry(window)
        entry8.pack()
        label = tk.Label(window, text="Discount?1 for yes , 0 for no")
        label.pack()
        entry9 = tk.Entry(window)
        entry9.pack()
        #creating a button which calls save() when clicked , which saves all the entries into the sql table and csv
        button = tk.Button(window, text="save to database",command=save)
        button.pack()
        #close the window once button is pressed
        window.mainloop()

    elif choice == 2:
        #similar to option 1 , looping through a menu displaying which column the user wishes to append
        flag1 = True
        #first the user is asked which row to append , and storing the number
        row = int(input("row number to append: "))
        #validate if row exists or not
        if row >= len(df):
            print("row does not exist")
            flag1 = False
        else:
            #if the row exists , the row details are printed in the terminal
            print(df.iloc[row])
        while flag1 == True:
            column = int(input("which column to append?: \n" \
            "1:item name\n" \
            "2:category\n" \
            "3:date\n" \
            "4:amount\n" \
            "5:needed\n" \
            "6:quantity\n" \
            "7:unit\n" \
            "8:store\n" \
            "9:discount\n"
            "10:done\n"))
            #user is asked to enter the new value for whichever column they choose
            if column == 1:
                item_name = str(input("enter the new value")).strip().upper()
                df.loc[row, "Item name"] = item_name
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 2:
                cat = str(input("enter the new value")).strip()
                cat = cat[0].upper() + cat[1:]
                df.loc[row, "Category"] = cat
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 3:
                dat = str(input("enter the new value"))
                if not valid_date(dat):
                    print("invalid date")
                    continue
                df.loc[row, "Date purchased"] = dat
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 4:
                amount = float(input("enter the new value"))
                df.loc[row, "amount"] = "€ " + str(amount)
                #if amount changes , unit price will change , so we must pull quantity and calculate the new value of unit price
                qty = df.loc[row, "Quantity"]
                df.loc[row, "Unit price"] = "€ " + str(round(amount / qty, 4))
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 5:
                need = int(input("needed?:1 for yes , 0 for no"))
                if need == 1:
                    df.loc[row, "needed"] = "Yes"
                else:
                    df.loc[row, "needed"] = "No"
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 6:
                quantity = float(input("enter the new value"))
                df.loc[row, "Quantity"] = quantity
                #if quantity changes , unit price will change , so we must pull amount and calculate the new value of unit price
                amt = float(df.loc[row, "amount"].replace("€", "").strip())
                df.loc[row, "Unit price"] = "€ " + str(round(amt / quantity, 4))
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 7:
                unit = str(input("enter the new value")).strip()
                unit = unit[0].upper() + unit[1:]
                df.loc[row, "Unit"] = unit
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 8:
                store = str(input("enter the new value")).strip()
                store = store[0].upper() + store[1:]
                df.loc[row, "store"] = store
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 9:
                discount = int(input("discount?:1 for yes , 0 for no "))
                if discount == 1:
                    df.loc[row, "Discount"] = "Yes"
                else:
                    df.loc[row, "Discount"] = "No"
                df.to_csv('dcp26_a00047588.csv', index=False)
                write(df)
            elif column == 10:
                flag1 = False
    elif choice == 3:
        #user is asked which row to delete
        row = int(input("row number to delete: "))
        #details of row is printed before being dropped
        print(df.iloc[row])
        df = df.drop(row).reset_index(drop=True)
        #csv is updated after row is dropped
        df.to_csv('dcp26_a00047588.csv', index=False)
        write(df)
    elif choice == 4:
        #when user quits , flag becomes false and the user exits the while loop
        flag = False
    elif choice == 5:
        #window for the analytics option is created , with labels above right above each button , displaying the choice of charts
        window = tk.Tk()
        window.geometry("500x400")
        label = tk.Label(window, text="Hello! , welcome to the analytics window")
        label.pack()
        button = tk.Button(window, text="View money spent on each category?",command = category_spend)
        button.pack()
        button2 = tk.Button(window, text="View money spent on each store?",command = store_spend)
        button2.pack()
        button3 = tk.Button(window, text="View money spent on needed/wanted items",command = need_want)
        button3.pack()
        button4 = tk.Button(window, text="view spending scatterplot",command = price_scatter)
        button4.pack()
        window.mainloop()

#connection to database is closed
conn.close()




            
        



