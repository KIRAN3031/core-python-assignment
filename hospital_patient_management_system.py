class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease

def search_patients_by_disease(patients, disease):
    filtered = [patient["Name"] for patient in patients if patient["Disease"].lower() == disease.lower()]
    return filtered

def input_patients():
    patients = []
    print("Enter patient details as Name, Age, Disease (type 'done' to finish):")
    while True:
        entry = input("Patient data: ")
        if entry.lower() == 'done':
            break
        parts = entry.split(',')
        if len(parts) != 3:
            print("Please enter data in format: Name, Age, Disease")
            continue
        name, age_str, disease = [x.strip() for x in parts]
        try:
            age = int(age_str)
        except ValueError:
            print("Please enter a valid integer for age.")
            continue
        patients.append({"Name": name, "Age": age, "Disease": disease})
    return patients

patients = input_patients()
search_disease = input("Enter disease to search for: ")
result = search_patients_by_disease(patients, search_disease)

print(f"Patients with {search_disease}:", result)
if not result:
    print("No patients found with the specified disease.")