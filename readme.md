# Data Centric Programming Assignment 2026

# Questions
1.What category do i spend most on?  
2.which store do i spend the most on?  
3.do i spend more on items that are not needed?  
4.do i make more purchases in one store compared to another?  

# Data Dictionary
|Column name|Column description|
|---------|--------------------|
|Item name|This column is for the title of the produce and takes string values|
|Category|This column is for type of product , it takes string values|
|Date Purchased|The date the Item was purchased , Takes DATE format value|
|Amount|This column is for the price of the quantity of the item that I bought , takes in Currency values in Euro|
|Needed|This column is a binary yes/no column for whether the item is a necessity or not|
|Quantity|This column is for the quantity of the item that was bought it takes in floating values|
|Unit|This column is to help understand the quantity column , it is the unit of the quantity purchased and takes string values|
|Unit Price|This column is for Calculating the unit price using amount/quantity and takes in floating currency values|
|Store|The store the product was purchased from , takes in string values|
|Discount|Whether the product purchased was discounted or not , takes in binary yes no values|

The data provided in this csv file is all available to me from receipts , I have a habit of keeping grocery store receipts with me every time I go for a grocery run , there will be more rows of data being added when i make the next grocery run.

# Description of the project
welcome to my grocery spending project , in this repo you will see the menu I have created that I used to enter purchase information into a csv file and also gather visual analysis from the data set for interesting understandings.

[me entering rows from receipts](images/receipt.jpg) |

After every grocery run I take , I would keep the receipts with me and since I do not have family in dublin , I do all the spending for groceries and therefore the dataset is quite sizeable.
# Instructions for use
run menu.py in VS code or a suitable IDE , the menu will be displayed in the terminal , simply choose from there

the options will be as followed
1.add a new row  
2.append a row  
3.delete a row  
4.quit from selection  
5.analytics  

# How it works:
this project uses pandas to store the frequently changing dataframe which has to be converted into the new csv file everytime a change has been made , such as a data entry , I also used sqlite and matplotlib to create a database and table to query and visualizations to get key insights of the dataset and finally it uses tkinter to create a neat interface for analytics and entering a new row rather than a terminal.

# Findings
Q1 What category do i spend most on?
![Spending by category](images/category.png)
from the chart , we can see that produce , which are vegetables are what i spent most on
<br>
Q2 which store do i spend the most on? 
![Spending by category](images/store.png)
from the chart , we can see that aldi is the store in which i spent the most in
<br>
Q3 do i spend more on items that are not needed?
![Spending by category](images/needed.png)
no , from the chart we can see that i spend alot more on items that are needed
<br>
Q4 4.do i make more purchases in one store compared to another?  
![Spending by category](images/scatter.png)
Yes , according to the chart there is an overwhelmingly larger portion of purchases in aldi compared to the rest



# List of files in the project

| Files | Source |
|-----------|-----------|
|menu.py | Self written |
| purchases.db | created within menu.py |
| dcp26_a00047588.csv | the data set |
| category.png | [source](images/category.png) |
| needed.png | [source](images/needed.png) |
| scatter.png | [source](images/scatter.png) |
| store.png | [source](images/store.png) |
| receipt.jpg| [source](images/receipt.jpg) |

# References
* [Item 1](https://www.w3schools.com/python/python_tkinter_button.asp)
* [Item 2](https://www.w3schools.com/python/matplotlib_pyplot.asp)

# What I am most proud of in the assignment

I am proud about how this project turned out because i have wanted to make something similar for my own use and to see what my spending habits are like , i found it fulfilling to use what i learned in the dcp labs in creating this project

# What I learned

I learned various technologies such as , tkinter , pandas , how data frames work , sqlite3, matplotlib and how to stay consistent with a project.
