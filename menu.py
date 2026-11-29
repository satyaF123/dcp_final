import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import tkinter as tk
conn  = sqlite3.connect("purchases.db")
df = pd.read_csv('dcp26_a00047588.csv')

def need_want():
    conn  = sqlite3.connect("purchases.db")
    df = pd.read_sql_query("""
    SELECT needed, SUM(amount) AS total
    FROM purchases
    GROUP BY needed
    ORDER BY total
    """, conn)
    conn.close()
    plt.barh(df["needed"], df["total"])
    plt.title("needed?")
    plt.xlabel("Total spent (€)")
    plt.tight_layout()
    plt.show()

def store_spend():
    conn  = sqlite3.connect("purchases.db")
    df = pd.read_sql_query("""
    SELECT store, SUM(amount) AS total
    FROM purchases
    GROUP BY store
    ORDER BY total
    """, conn)
    conn.close()
    plt.barh(df["store"], df["total"])
    plt.title("Spending by store")
    plt.xlabel("Total spent (€)")
    plt.tight_layout()
    plt.show()


def category_spend():
    conn  = sqlite3.connect("purchases.db")
    df = pd.read_sql_query("""
    SELECT Category, SUM(amount) AS total
    FROM purchases
    GROUP BY Category
    ORDER BY total
    """, conn)
    conn.close()
    plt.barh(df["Category"], df["total"])
    plt.title("Spending by category")
    plt.xlabel("Total spent (€)")
    plt.tight_layout()
    plt.show()


def valid_date(text):
    try:
        pd.to_datetime(text, dayfirst=True, format="mixed")
        return True
    except ValueError:
        return False


def write(df):
    db_df = df.copy()
    for col in ["amount", "Unit price"]:
        db_df[col] = pd.to_numeric(db_df[col].str.replace("€", "", regex=False).str.strip())
    db_df["Date purchased"] = pd.to_datetime(db_df["Date purchased"], dayfirst=True, format="mixed").dt.strftime("%Y-%m-%d")
    db_df.to_sql("purchases", conn, index=False, if_exists="replace")

write(df)

flag = True
while flag == True:
    choice = int(input("enter your choice\n"
    "1:new row\n"
    "2:append row\n"
    "3:delete row\n"
    "4:quit\n"
    "5:analytics\n"))
    if choice == 1:
        item_name = str(input("enter the item name: ")).strip().upper()
        category = str(input("enter the item category: ")).strip()
        category = category[0].upper() + category[1:]
        date = str(input("enter purchase date: ")).strip()
        if not valid_date(date):
            print("invalid date")
            continue
        amount = float(input("enter amount spent: "))
        need = int(input("needed?:1 for yes , 0 for no"))
        if need == 1:
            need = "Yes"
        else:
            need = "No"
        quantity = float(input("enter the quantity: "))
        unit = str(input("enter the unit: ")).strip()
        unit = unit[0].upper() + unit[1:]
        unit_price = amount/quantity
        store = str(input("enter the store: ")).strip()
        store = store[0].upper() + store[1:]
        discount = int(input("discount?:1 for yes , 0 for no "))
        if discount == 1:
            discount = "Yes"
        else:
            discount = "No"
        df.loc[len(df)] = [item_name,category,date,"€ "+str(amount),need,quantity,unit,"€ "+str(round(unit_price,4)),store,discount]
        df.to_csv('dcp26_a00047588.csv', index=False)
        write(df)

    elif choice == 2:
        flag1 = True
        row = int(input("row number to append: "))
        if row >= len(df):
            print("row does not exist")
            flag1 = False
        else:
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
        row = int(input("row number to delete: "))
        print(df.iloc[row])
        df = df.drop(row).reset_index(drop=True)
        df.to_csv('dcp26_a00047588.csv', index=False)
        write(df)
    elif choice == 4:
        flag = False
    elif choice == 5:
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
        window.mainloop()


conn.close()




            
        



