import json
import os
from Loginmod import add_patient_record  # your function to add a patient

# Paths
path = os.path.abspath(os.path.dirname(__file__))
patients_file = r"C:\Users\dheer\OneDrive\Desktop\krishna_program\pbl_python\report_data.json"
booking_file = r"C:\Users\dheer\OneDrive\Desktop\krishna_program\pbl_python\booking.json"

# Load and Save functions
def load_json(file_path):
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []
def save_json(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)

def add_patient_to_booking():
    patients_data = load_json(patients_file)
    booking_data = load_json(booking_file)
    pid = (input("Enter Patient ID: "))
    if any(p["Patient ID"] == pid for p in booking_data):
        print("Patient already in booking queue.")
        return

    matches = [p for p in patients_data if p["Patient ID"] == pid]
    if matches:
        patient = matches[0]
        print(f"Patient found: {patient['Name']}, Age: {patient['Age']}, Disease: {patient['Disease']}")
    else:
        print("Patient not found. Adding new patient record...")
        add_patient_record() 
        patients_data = load_json(patients_file) 
        matches = [p for p in patients_data if p["Patient ID"] == pid]
        if matches:
            patient = matches[0]
        else:
            print("Error: Could not add patient.")
            return

    booking_data.append(patient)
    save_json(booking_file, booking_data)
    print(f"Patient {patient['Name']} added to booking queue.")

def serve_next_patient():
    booking_data = load_json(booking_file)
    if not booking_data:
        print("No patients in booking queue.")
        return

    patient = booking_data.pop(0)
    save_json(booking_file, booking_data)
    print(f"\nNow serving patient: {patient['Name']} (ID: {patient['Patient ID']}, Disease: {patient['Disease']})")

def display_booking_queue():
    booking_data = load_json(booking_file)
    if not booking_data:
        print("No patients in booking queue.")
        return
    print("\n--- Booking Queue ---")
    for idx, patient in enumerate(booking_data, 1):
        print(f"{idx}. {patient['Name']} (ID: {patient['Patient ID']}, Age: {patient['Age']}, Disease: {patient['Disease']})")

def main():
    while True:
        print("\n===== HOSPITAL BOOKING SYSTEM =====")
        print("1. Add Patient to Booking")
        print("2. Serve Next Patient")
        print("3. Show Booking Queue")
        print("4. Exit")

        choice = input("Enter your choice: ")
        if choice == '1':
            add_patient_to_booking()
        elif choice == '2':
            serve_next_patient()
        elif choice == '3':
            display_booking_queue()
        elif choice == '4':
            print("Exiting system...")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
