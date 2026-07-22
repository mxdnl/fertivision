import sqlite3, os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_file = os.path.join(BASE_DIR, 'logs.sqlite')

CREATE_EJECTION_TABLE = """
    CREATE TABLE IF NOT EXISTS Ejection_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        time TEXT
    )
"""

CREATE_DISCOLORATION_TABLE = """
    CREATE TABLE IF NOT EXISTS Discoloration_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        time TEXT
    )
"""

insert_into_ejection = 'INSERT INTO Ejection_log (time, date) VALUES (?, ?)'
insert_into_discoloration = 'INSERT INTO Discoloration_log (time, date) VALUES (?, ?)'

def connect(db_file):
    connection = None 

    try:
        connection = sqlite3.connect(db_file)
        return connection
    except sqlite3.Error as e:
        print('SQLite error')
        return e
    except Exception as e:
        print('Unexpected error')

        return e

def create_table(connection, table):
    try:
        cursor = connection.cursor()
        
        if table == 'ejection':
            cursor.execute(insert_into_ejection)
        elif table == 'discoloration':
            cursor.execute(insert_into_discoloration)
        else:
            raise Exception('Table must be ejection or discoloration')

        connection.commit()
    except Exception as e:
        print("Error creating the table") 
        return e

def init(table):
    connected = connect(db_file)

    if connected:
        create_table(connected, table)
        connected.close()

def insert(time, date, type):
    connected = connect(db_file)

    if connected:
        try: 
            cursor = connected.cursor()
            cursor.execute(insert_into_ejection if type == 'ejection' else insert_into_discoloration, (time, date))
            connected.commit()

            return 'success'
        except Exception as e:
            print('Insertion error: ', e)
            return e
        finally:
            connected.close()
    else:
        print('Could not connect to database: ', db_file)
        return 'Could not connect to database: ', db_file