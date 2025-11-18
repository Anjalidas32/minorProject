import csv
import sqlite3

con = sqlite3.connect("assistant.db")
cursor = con.cursor()

#query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
#cursor.execute(query)

#query = "INSERT INTO sys_command VALUES (null,'wordpad','C:\\Program Files\\Windows NT\\Accessories\\wordpad.exe')"
#cursor.execute(query)
#con.commit()

#query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), url VARCHAR(1000))"
#cursor.execute(query)

#query = "INSERT INTO web_command VALUES (null,'canva','https://www.canva.com/en_in/')"
#cursor.execute(query)
#con.commit()




#cursor.execute('''CREATE TABLE IF NOT EXISTS contacts(id integer primary key, name VARCHAR(100), mobile_no VARCHAR(255), email VARCHAR(255) NULL)''')

# Specify the column indices you want to import (0-based index)
# Example: Importing the 1st and 3rd columns
#desired_columns_indices = [0, 32]

 # Read data from CSV and insert into SQLite table for the desired columns
#with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
     #csvreader = csv.reader(csvfile)
     #for row in csvreader:
         #selected_data = [row[i] for i in desired_columns_indices]
         #cursor.execute(''' INSERT INTO contacts (id, 'name', 'mobile_no') VALUES (null, ?, ?);''', tuple(selected_data))

 # Commit changes and close connection
#con.commit()
#con.close()

#query = "DELETE FROM contacts WHERE id = 247;"  # assuming the id of the row you want to delete is 1
#cursor.execute(query)
#con.commit()

query = "INSERT INTO contacts VALUES (null,'champa','9304831455','NULL')"
cursor.execute(query)
con.commit()