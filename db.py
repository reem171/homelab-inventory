
import os
import mysql.connector as sql
from dotenv import load_dotenv

load_dotenv()

#Making connection to the database 
def get_connection():
    connection = sql.connect(
        host= os.getenv('DB_HOST'),
        user= os.getenv('DB_USER'),
        password= os.getenv('DB_PASSWORD'),
        database= os.getenv('DB_NAME')
    )
    return connection


#Generic Queries
def select_query(query, values=None):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(query, values)
    except sql.Error as e:
        print(e)
        raise
    else:
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

def insert_query(query, values):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(query, values)
    except sql.Error as e:
        print(e)
        raise
    else:
        connection.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        connection.close()

def update_query(query, values):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(query, values)
    except sql.Error as e:
        print(e)
        raise
    else:
        connection.commit()
        return cursor.rowcount
    finally:
        cursor.close()
        connection.close()

def delete_query(query, values):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(query, values)
    except sql.Error as e:
        print(e)
        raise
    else:
        connection.commit()
        return cursor.rowcount
    finally:
        cursor.close()
        connection.close()

#Category Queries
def get_categories():
    query = """
SELECT *
FROM CATEGORY;
"""
    return select_query(query)

def get_category_by_id(id):
    query = """
SELECT *
FROM CATEGORY
WHERE ID = %s
"""
    result = select_query(query, (id,))
    if len(result) > 0:
        return result[0]
    else:
        return None

def add_category(name):
    query = '''
INSERT INTO CATEGORY (NAME)
VALUES
(%s);
'''
    return insert_query(query, (name,))

def update_category(name, id):
    query = """
UPDATE CATEGORY
SET NAME = %s
WHERE ID = %s;
"""
    return update_query(query, (name,id))

def delete_category(id):
    query = """
DELETE FROM CATEGORY
WHERE ID = %s;
"""
    return delete_query(query, (id,))

#Item Queries
def get_items():
    query = """
    SELECT * FROM ITEM;
    """
    return select_query(query)

def get_item_by_id(id):
    query = """
    SELECT * FROM ITEM
    WHERE ID = %s;
    """
    result = select_query(query, (id,))
    if len(result) > 0:
        return result[0]
    else:
        return None 
def add_item(
        category_id,
        quantity,
        condition,
        name=None,
        manu=None,
        model=None,
        price=None,
        notes=None
        ):
    query = """
    INSERT INTO ITEM
    (CATEGORY_ID, NAME, MANU, MODEL, QUANTITY, PURCHASE_PRICE, `CONDITION`, NOTES)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
    """
    values = (category_id, name, manu, model, quantity, price, condition, notes)
    return insert_query(query, values)

def update_item(
        item_id,
        category_id,
        quantity,
        condition,
        name=None,
        manu=None,
        model=None,
        price=None,
        notes=None
        ):
    query = """
UPDATE ITEM
SET
CATEGORY_ID = %s,
NAME = %s,
MANU = %s,
MODEL = %s,
QUANTITY = %s,
PURCHASE_PRICE = %s,
`CONDITION` = %s,
NOTES = %s
WHERE ID = %s;
"""
    values = (category_id, name, manu, model, quantity, price, condition, notes, item_id)
    return update_query(query, values)

def delete_item(id):
    query = '''
DELETE FROM ITEM
WHERE ID = %s;
'''
    return delete_query(query, (id, ))