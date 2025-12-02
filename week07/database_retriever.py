import mysql.connector, mysql, csv, sys, re

database_config = {
        "user": input("Enter your MySQL user: "),
        "password": input("Enter your MySQL password: "),
        "host": input("Enter your MySQL host: "),
        "database": input("From what databse do you want to " \
            "retrieve data (type the name of the database): ")
    }


def main():

    while True:

        table = input("\nEnter the name of the table where " \
            "you want to retrieve data (tpye 'quit' to exit the program): ")
        if table.lower() in ["quit"]:
            print("Thanks for use my program!")
            break

        columns = input("Type the name of the columns you want to use: ")
        where = get_conditions()

        csv_filename = "query_result.csv"
        filename_input = input("\nName for this file (default: query_result.csv): ").strip().lower()
        if filename_input and not filename_input.endswith(".csv"):
            filename_input = filename_input + ".csv"

        if filename_input:
            csv_filename = filename_input
        try:

            result = retrieve_data(table, columns, where, filename=csv_filename)

            if result:
                print(f"Rows retrieved {len(result)}")

            else:
                print("\nNo Data retrieved or query failed.")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")

def connect_server(**user_data):
    
    """
     This function will conect the user to the server where he has 
     his database. The paramaters is a dictionary that contains the username,
     password, host and the database from where the user wants retrieve the data.
    """ 
    server = mysql.connector.connect(**user_data)

    return server

def select_clause(columns):
    
    """
    Takes the columns name for the SELECT clause, tne only parameter is
    columns name.
    """
    if isinstance(columns, str):
        columns = [col.strip() for col in columns.split(",")]

    safe_columns = []
    for col in columns:
        if not col.replace("_", "").isalnum():
            raise ValueError (f"Invalid characters in column name: {col}")
        safe_columns.append(f"`{col}`")

    column_string = ", ".join(safe_columns)

    return column_string

def where_clause(conditions):
    """
    Take the conditions the user wants to filter the query, and
    build the WHERE clause.
    """
    if not conditions:
        return "", ()

    where_clauses = []
    query_values = []

    ALL_OPERATORS = ["=", ">", "<", ">=", "<=", "!=", "LIKE"]

    for col, raw_value in conditions.items():
        if not col.replace("_", " ").isalnum():
            raise ValueError(f"Invalid characters in condition column: {col}")

        operator = "="
        value = raw_value.strip()

        match = re.match(r"^\s*([<>!]=?|LIKE)\s*(.*)$", raw_value.strip(), re.IGNORECASE)
        
        if match:
            parsed_op = match.group(1).upper()
            parsed_val = match.group(2).strip()

            if parsed_op in ALL_OPERATORS and parsed_val:
                operator = parsed_op
                value = parsed_val
        
        where_clauses.append(f"`{col}` {operator} %s")
        query_values.append(value)

    where_clause_string = " WHERE " + " AND ".join(where_clauses)

    return where_clause_string, tuple(query_values)

def get_conditions():
    """
    Builds and returns a dictionary of WHERE clause conditions
    """
    conditions = {}

    while True:
        col_name = input("\nFilter Column ('done' to finish): ").strip()
        if col_name in ["done", ""]:
            break

        match_value = input(f"Operator and Value to filter for '{col_name}' (> , <, !=, =, LIKE): ").strip()

        conditions[col_name] = match_value
    
    return conditions

def conect_execute(sql_query, query_values, filename="query_result.csv"):
    """
    Conects to the user database and execute the query
    """
    connection = None
    try:
        connection = connect_server(**database_config)
        cursor = connection.cursor()

        print(f"\nExecuting: {sql_query} with values: {query_values}")
        cursor.execute(sql_query, query_values)

        data = cursor.fetchall()

        headers =[i[0] for i in cursor.description]

        convert_into_csv(data, headers, filename)

        return data

    except mysql.connector.Error as err:
        print(f"Database Error during execution: {err}", file=sys.stderr)
        return []
    
    except Exception as e:
        print(F"An unexpected error ocurred: {e}", file=sys.stderr)
        return []
    
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def retrieve_data(table_name, columns, conditions=None, filename="query_result.csv"):
    """
    Combines SELECT and WHERE clauses and execute the final query. Returns the data
    """
    if not table_name.replace("_", " ").isalnum():
        raise ValueError("Invalid table name.")

    try:
        column_string = select_clause(columns)
        where_clause_string, query_values = where_clause(conditions)

        sql_query = (
            f"SELECT {column_string} FROM `{table_name}`"
            f"{where_clause_string}"
        )

        return conect_execute(sql_query, query_values, filename)

    except ValueError as val_err:
        print(f"Query Construction Error: {val_err}", file=sys.stderr)
        return[]

def convert_into_csv(data, headers, filename="query_result.csv"):
    """
    Writes query data into a CSV file.
    """
    if not data:
        print("There is no data to write.", file=sys.stderr)
        return False

    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            csv_writer = csv.writer(csvfile)
            csv_writer.writerow(headers)
            csv_writer.writerows(data)

        print(f"\nData successfully retrieved to '{filename}'.")
        return True
    
    except IOError as e:
        print(f"Export Error: Could not write to {filename}. {e}", file=sys.stderr)
        return False
    
    except Exception as e:
        print(f"An unexpected error ocurred ruing the export: {e}", file=sys.stderr)
        return False
    
if __name__ == "__main__":
    main()