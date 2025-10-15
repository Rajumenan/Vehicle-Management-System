from db_connection import get_connection
from datetime import date

def register_vehicle(owner_name, vehicle_number, model):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        query = "INSERT INTO vehicles (owner_name, vehicle_number, model, registration_date) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (owner_name, vehicle_number, model, date.today()))
        conn.commit()
        return "Vehicle registered successfully!"
    except Exception as e:
        return f"Error: {e}"
    finally:
        cursor.close()
        conn.close()

def view_all_vehicles():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehicles")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

def search_vehicle(vehicle_number):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehicles WHERE vehicle_number = %s", (vehicle_number,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

def delete_vehicle(vehicle_number):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM vehicles WHERE vehicle_number = %s", (vehicle_number,))
    conn.commit()
    row_count = cursor.rowcount
    cursor.close()
    conn.close()
    return "Deleted successfully!" if row_count else "Vehicle not found."
