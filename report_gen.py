# Report Generation Module with Styling
from fpdf import FPDF
import datetime
import os
import json

class PDF(FPDF):
    def header(self):
        logo_path = r"C:\Users\dheer\OneDrive\Desktop\krishna_program\pbl_python\image.png"
        self.set_fill_color(40, 123, 177)
        self.set_text_color(255, 255, 255)
        self.set_font('Helvetica', 'B', 16)
        self.cell(0, 15, 'MEDICAL REPORT', ln=1, align='C', fill=True)
        self.image(logo_path, 10, 10, 15)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()} | Confidential Medical Report', align='C')

def section_title(pdf, title):
    pdf.set_fill_color(230, 230, 230)
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('Helvetica', 'B', 13)
    pdf.cell(0, 10, title, ln=1, fill=True)
    pdf.ln(2)

def generate_medical_report(patient_name, age, gender, symptoms, diagnosis, doctor_name):
    pdf = PDF()
    pdf.add_page()

    # Patient Details
    section_title(pdf, "Patient Details")
    pdf.set_font('Helvetica', '', 12)
    pdf.cell(95, 8, f'Name: {patient_name}', ln=0)
    pdf.cell(95, 8, f'Age: {age}', ln=1)
    pdf.cell(95, 8, f'Gender: {gender}', ln=0)
    pdf.cell(95, 8, f'Date: {datetime.datetime.now().strftime("%Y-%m-%d")}', ln=1)
    pdf.ln(5)

    # Symptoms Section
    section_title(pdf, "Symptoms")
    pdf.set_font('Helvetica', '', 12)
    for symptom in symptoms:
        pdf.cell(0, 8, f'- {symptom}', ln=1)
    pdf.ln(5)

    # Diagnosis Section
    section_title(pdf, "Diagnosis")
    pdf.set_font('Helvetica', '', 12)
    pdf.multi_cell(0, 8, diagnosis)
    pdf.ln(10)

    # Doctor Section
    section_title(pdf, "Doctor")
    pdf.set_font('Helvetica', '', 12)
    pdf.cell(0, 10, f'Doctor: {doctor_name}', ln=1)
    pdf.ln(10)

    # Signature Line
    pdf.set_font('Helvetica', 'I', 11)
    pdf.cell(0, 10, "Signature: _______________________________", ln=1)
    pdf.ln(5)

    # Save the PDF
    current_folder = os.path.dirname(os.path.abspath(__file__))
    report_file = os.path.join(current_folder, f'{patient_name.replace(" ", "_")}_Medical_Report.pdf')
    pdf.output(report_file)

    print(f"Medical report generated: {report_file}")


if __name__ == "__main__":
    current_folder = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_folder, 'report_data.json')

    with open(file_path, 'r') as f:
        data = json.load(f)

    patient_id = input("Enter Patient ID to generate report: ")
    matches = [record for record in data if record["Patient ID"] == patient_id]

    if not matches:
        print("No record found for the given Patient ID.")
    else:
        record = matches[0]
        patient_name = record['Name']
        age = record['Age']
        gender = record['Gender']
        symptoms = record.get('Symptoms', ["Fever", "Cough"])
        diagnosis = record.get(
            'Diagnosis',
            "The patient is diagnosed with a mild condition. Rest and hydration recommended."
        )
        doctor_name = record.get('Doctor', "Dr. Amit Sharma")

        generate_medical_report(patient_name, age, gender, symptoms, diagnosis, doctor_name)
