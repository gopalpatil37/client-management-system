import mysql.connector as sql
import pandas as pd
from config import DB_CONFIG

# Show data
def show_data(mycursor):
    try:
        mycursor.execute("SELECT * FROM clients")
        rows = mycursor.fetchall()
        print("-"*33, "TABLE CLIENTS", '-'*32)
        df = pd.DataFrame(rows, columns=["Client Id", "Client Name", "Client Company", "Client Budget", "Client Service"])
        print(df)
    except Exception as e:
        print('Something went wrong:', e)

# Insert data
def add_data(mycursor, conn, cid, name, cname, budget, service):
    try:
        mycursor.execute("SELECT cid FROM clients WHERE cid = %s", (cid,))
        if mycursor.fetchone():
            print(f"Client {cid} Already Exists.")
        else:
            query = "INSERT INTO clients (cid, name, cname, budget, service) VALUES (%s, %s, %s, %s, %s)"
            mycursor.execute(query, (cid, name, cname, budget, service))
            conn.commit()
            print("Added Successfully")
    except Exception as e:
        print('Something went wrong:', e)

# Update data
def update_data(mycursor, conn, cid, name=None, cname=None, budget=None, service=None):
    try:
        mycursor.execute("SELECT cid FROM clients WHERE cid=%s", (cid,))
        if not mycursor.fetchone():
            print("Client does not exist.")
            return
        
        if name:
            mycursor.execute("UPDATE clients SET name=%s WHERE cid=%s", (name, cid))
            print("Name Updated")
        
        if cname:
            mycursor.execute("UPDATE clients SET cname=%s WHERE cid=%s", (cname, cid))
            print("Company Updated")
        
        if budget is not None:
            mycursor.execute("UPDATE clients SET budget=%s WHERE cid=%s", (budget, cid))
            print("Budget Updated")
        
        if service:
            mycursor.execute("UPDATE clients SET service=%s WHERE cid=%s", (service, cid))
            print("Service Updated")

        conn.commit()
    except Exception as e:
        print('Something went wrong:', e)

# Delete data
def delete_data(mycursor, conn, cid):
    try:
        mycursor.execute("SELECT cid FROM clients WHERE cid=%s", (cid,))
        if not mycursor.fetchone():
            print("Client Not Exists")
            return
        
        ask = input("Are you sure you want to delete? (Y/N): ").upper()
        if ask == 'Y':
            mycursor.execute("DELETE FROM clients WHERE cid=%s", (cid,))
            conn.commit()
            print("Deleted Successfully")
        else:
            print("Cancelled")
    except Exception as e:
        print("Something went wrong:", e)

# Search
def search_data(mycursor, cid):
    try:
        mycursor.execute("SELECT * FROM clients WHERE cid=%s", (cid,))
        row = mycursor.fetchone()
        if row:
            print("-"*33, "TABLE CLIENTS", '-'*32)
            df = pd.DataFrame([row], columns=["Client Id", "Client Name", "Client Company", "Client Budget", "Client Service"])
            print(df)
        else:
            print("Client Not Found")
    except Exception as e:
        print("Something went wrong:", e)


# MAIN PROGRAM
try:
    conn = sql.connect(**DB_CONFIG)
    mycursor = conn.cursor(buffered=True)
    
    while True:
        ch = int(input(
            "\nEnter choice:\n"
            "1. Show All Clients\n"
            "2. Add Client\n"
            "3. Update Client\n"
            "4. Delete Client\n"
            "5. Search Client\n"
            "6. Exit\n"
            "Choice: "
        ))

        if ch == 1:
            show_data(mycursor)

        elif ch == 2:
            cid = int(input("ID: "))
            name = input("Name: ").capitalize()
            cname = input("Company: ").capitalize()
            budget = float(input("Budget: "))
            service = input("Service: ")
            add_data(mycursor, conn, cid, name, cname, budget, service)

        elif ch == 3:
            cid = int(input("ID to Update: "))
            print("\n1.Name  2.Company  3.Budget  4.Service")
            opt = int(input("Select field: "))

            if opt == 1:
                update_data(mycursor, conn, cid, name=input("New Name: ").capitalize())
            elif opt == 2:
                update_data(mycursor, conn, cid, cname=input("New Company: ").capitalize())
            elif opt == 3:
                update_data(mycursor, conn, cid, budget=float(input("New Budget: ")))
            elif opt == 4:
                update_data(mycursor, conn, cid, service=input("New Service: "))
            else:
                print("Wrong Option")

        elif ch == 4:
            delete_data(mycursor, conn, int(input("Client ID to Delete: ")))

        elif ch == 5:
            search_data(mycursor, int(input("Client ID to Search: ")))

        elif ch == 6:
            print("Exiting...")
            break

        else:
            print("Invalid Choice")

finally:
    mycursor.close()
    conn.close()
