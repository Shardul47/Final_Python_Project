# Patient Record Module
import os
import json

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'report_data.json')

def add_patient_record():
    patient_id = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender (M/F/O): ")
    contact = input("Enter Contact Number: ")
    disease = input("Enter Disease / Problem: ")

    new_record = {
        "Patient ID": patient_id,
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Contact": contact,
        "Disease": disease
    }

    # Load existing records if file exists
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = []
    else:
        data = []

    data.append(new_record)

    # Save back to file
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)
    print("\nPatient record added successfully.")

def display_all_records():
    if not os.path.exists(file_path):
        print("\nNo records found.")
        return

    with open(file_path, 'r') as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            print("\nNo valid data found.")
            return

    if not data:
        print("\nNo records found.")
    else:
        print("\nAll Patient Records:\n")
        for record in data:
            print(f"Patient ID: {record['Patient ID']}")
            print(f"Name: {record['Name']}")
            print(f"Age: {record['Age']}")
            print(f"Gender: {record['Gender']}")
            print(f"Contact: {record['Contact']}")
            print(f"Disease: {record['Disease']}\n")

# Main Menu
if __name__ == "__main__":
    while True:
        print("\n--- Medicare ---")
        print("1. Add New Patient Record")
        print("2. Display All Records")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add_patient_record()
        elif choice == "2":
            display_all_records()
        elif choice == "3":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Please try again.")
