import mysql.connector

def connect_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password ="",
            database="start_system_db"
        )
        if connection.is_connected():
            print("Connection to the database succesful")
            return connection
    except mysql.connector.Error as err:
        print("Error: {err}")

if __name__=="__main__":
        connect_database()

