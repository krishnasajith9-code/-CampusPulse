import mysql.connector
from mysql.connector import Error

def create_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='sms_db',
            user='root',python 
            password='Krishna@2003'
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def create_student(conn):
    cursor = conn.cursor()
    name = input("Enter Name: ")
    reg_no = input("Enter Register Number: ")
    dept = input("Enter Department: ")
    email = input("Enter Email: ")
    course = input("Enter Course: ")
    batch = input("Enter Batch: ")
    query = "INSERT INTO students_student (name, register_number, department, email, course, batch, status, created_at) VALUES (%s, %s, %s, %s, %s, %s, 'Active', NOW())"
    val = (name, reg_no, dept, email, course, batch)
    try:
        cursor.execute(query, val)
        conn.commit()
        print("Student added successfully!")
    except Error as e:
        print(f"Error: {e}")

def read_students(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, register_number, department, course FROM students_student")
    results = cursor.fetchall()
    print("\n--- Student List ---")
    for row in results:
        print(f"ID: {row[0]} | Name: {row[1]} | Reg No: {row[2]} | Dept: {row[3]} | Course: {row[4]}")
    print("--------------------")

def update_student(conn):
    cursor = conn.cursor()
    s_id = input("Enter Student ID to update: ")
    new_name = input("Enter New Name: ")
    query = "UPDATE students_student SET name = %s WHERE id = %s"
    try:
        cursor.execute(query, (new_name, s_id))
        conn.commit()
        print("Student updated successfully!")
    except Error as e:
        print(f"Error: {e}")

def delete_student(conn):
    cursor = conn.cursor()
    s_id = input("Enter Student ID to delete: ")
    query = "DELETE FROM students_student WHERE id = %s"
    try:
        cursor.execute(query, (s_id,))
        conn.commit()
        print("Student deleted successfully!")
    except Error as e:
        print(f"Error: {e}")

def filter_students_by_dept(conn):
    cursor = conn.cursor()
    dept = input("Enter Department to filter by: ")
    query = "SELECT name, register_number FROM students_student WHERE department = %s"
    cursor.execute(query, (dept,))
    results = cursor.fetchall()
    print(f"\n--- Students in {dept} ---")
    for row in results:
        print(f"Name: {row[0]}, Reg No: {row[1]}")
    print("---------------------------")

def show_aggregates(conn):
    cursor = conn.cursor()
    print("\n--- Summary Statistics ---")
    
    # Aggregate 1: Count students per department
    cursor.execute("SELECT department, COUNT(*) FROM students_student GROUP BY department")
    print("Students per Department:")
    for row in cursor.fetchall():
        print(f"  {row[0]}: {row[1]}")
    
    # Aggregate 2: Count achievements per status
    cursor.execute("SELECT status, COUNT(*) FROM students_achievement GROUP BY status")
    print("\nAchievement Status Count:")
    for row in cursor.fetchall():
        print(f"  {row[0]}: {row[1]}")
    print("---------------------------")

def main():
    conn = create_connection()
    if not conn:
        return

    while True:
        print("\n--- CampusPulse SQL CRUD Menu ---")
        print("1. Add Student")
        print("2. List All Students")
        print("3. Update Student Name")
        print("4. Delete Student")
        print("5. Filter Students by Department")
        print("6. Show Aggregate Reports")
        print("7. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            create_student(conn)
        elif choice == '2':
            read_students(conn)
        elif choice == '3':
            update_student(conn)
        elif choice == '4':
            delete_student(conn)
        elif choice == '5':
            filter_students_by_dept(conn)
        elif choice == '6':
            show_aggregates(conn)
        elif choice == '7':
            break
        else:
            print("Invalid choice.")

    conn.close()

if __name__ == '__main__':
    main()
