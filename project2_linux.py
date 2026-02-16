#1220184 1221124
import datetime
import re
import csv
from typing import Any, Dict
from datetime import datetime, timedelta

medicalRecordFile = "C:/Users/Asus/OneDrive/Documents/folder_python/medicalRecordFile"
patient = {}    

def mainMenu():
    print("welcome to our medical system manegmant :) ")
    print("1. Add new medical test")
    print("2. Add a new medical test record")
    print("3. Update patient records including all fields")
    print("4. Update medical tests in the medicalTest file")
    print("5. Filter medical tests")
    print("6. Generate textual summary reports")
    print("7. Export medical records to a comma separated file")
    print("8. Import medical records from a comma separated file.")
    print("9. exit")
    
def addNewMedicalRecord():
    while True:
        patientId = input("Enter patient Id (7 digits):")
        if patientId.isdigit() and len(patientId) == 7:
            break
        else:
            print("Invalid patientID, patient Id must be a 7-digit number")
    while True:
        testName = input("Enter test name:")
        if len(testName) > 10:
            print("Invalid Test Name")
        else:
            break
    while True:
        testDate = input("Enter test date and time in this format (YYYY-MM-DD HH:MM):")
        if re.match(r'^[0-9]{4}-(0[1-9]|1[0-2])-[0-3][0-9] [0-2][0-9]:[0-5][0-9]$', testDate):
            break
        else:
            print("invalid date format, it must be (YYYY-MM-DD HH:MM):")
    while True:
        testResult = input("Enter test result (Numeric result value Results unit):")
        num_part = re.match(r'^[0-9]+(\.[0-9]+)?', testResult)
        unit_part = re.search(r'[a-zA-Z/]+$', testResult)
        if num_part and unit_part and len(unit_part.group(0)) <= 5:
            break
        else:
            print("Invalid test result, please enter the test result again")
    while True:
        testStatus = input("Enter status (Pending, Completed, Reviewed): ")
        if testStatus.lower() not in ['pending','completed','reviewed']:
            print("status must be one of those: (Pending, Completed, Reviewed):")
        else:
            break
    resultDate = None
    if testStatus.lower() == "completed":
        while True:
            resultDate = input("Enter results date and time (YYYY-MM-DD HH:MM):")
            if re.match(r'^[0-9]{4}-(0[1-9]|1[0-2])-[0-3][0-9] [0-2][0-9]:[0-5][0-9]$', resultDate):
                break
            else:
                print("invalid date format, it must be (YYYY-MM-DD HH:MM):")
    record = [testName, testDate, num_part.group(0), unit_part.group(0), testStatus.lower()]
    if resultDate:
        record.append(resultDate)
    
    with open(medicalRecordFile, 'a') as file:
        file.write(f"{patientId}: " + ", ".join(record) + "\n")
    
    patient[patientId] = record
    print("The new medical record was added successfully.")

def updatePatientRecords():
    patientRecords = []
    while True:
        patientId = input("Enter patient Id (7 digits):")
        if patientId.isdigit() and len(patientId) == 7:
            break
        else:
            print("Invalid patientID, patient Id must be a 7-digit number")
    with open(medicalRecordFile,'r') as file:
        for line in file:
            if line.startswith(patientId):
                patientRecords.append(line.strip())
        
        if not patientRecords:
            print(f"there is no patient test for this patient ID {patientId}. please try again!")
        else:
            while True:
                testName = input("Enter test name:")
                if len(testName) <= 10:
                    validTestName = [record for record in patientRecords if testName in record]
                    if not validTestName:
                        print("the test name not found")
                    else:
                        while True:
                            testDate = input("Enter the exact test date and time in this format (YYYY-MM-DD HH:MM):")
                            if re.match(r'^[0-9]{4}-(0[1-9]|1[0-2])-[0-3][0-9] [0-2][0-9]:[0-5][0-9]$', testDate):
                                validTestDate = [record for record in patientRecords if testDate in record]
                                if not validTestDate:
                                    print("the test date is wrong")
                                else:
                                    while True:
                                        testResult = input("Enter test result (Numeric result value Results unit):")
                                        num_part = re.match(r'^[0-9]+(\.[0-9]+)?', testResult)
                                        unit_part = re.search(r'[a-zA-Z/]+$', testResult)
                                        if num_part and unit_part and len(unit_part.group(0)) <= 5:
                                            while True:
                                                testStatus = input("Enter status (Pending, Completed, Reviewed): ")
                                                if testStatus.lower() in ['pending','completed','reviewed']:
                                                    resultDate = None
                                                    if testStatus.lower() == "completed":
                                                        while True:
                                                            resultDate = input("Enter results date and time (YYYY-MM-DD HH:MM):")
                                                            if re.match(r'^[0-9]{4}-(0[1-9]|1[0-2])-[0-3][0-9] [0-2][0-9]:[0-5][0-9]$', resultDate):
                                                                break
                                                            else:
                                                                print("invalid date format, it must be (YYYY-MM-DD HH:MM):")
                                                    updateRecord = f"{patientId}: {testName}, {testDate}, {num_part.group(0)}, {unit_part.group(0)}, {testStatus}"
                                                    if resultDate:
                                                        updateRecord += f", {resultDate}"
                                                    with open(medicalRecordFile,'w') as file:
                                                        for record in patientRecords:
                                                            if record.startswith(f"{patientId}: {testName},"):
                                                                continue
                                                            file.write(record)
                                                        file.write("\n" + updateRecord)
                                                    patient[patientId] = updateRecord.split(", ")
                                                    print("the update operation was successful :) ")
                                                    return
                                                else:
                                                    print("invalid status, please enter one of: Pending, Completed, Reviewed: ")
                                        else:
                                            print("invalid test result, please enter the test result again:")
                            else:
                                print("invalid date format, it must be (YYYY-MM-DD HH:MM):")
                else:
                    print("Invalid test name, please enter the test name again (10 characters or less):")

# function to chech if the range enterd by the user is valid by checking the format to be exactly like the file
def validRange(testRange):
    ranges = testRange.split(',')
    if len(ranges) != 2:
        return False
    for part in ranges:
        if not re.match(r'^[<>]\s*\d+(\.\d+)?$', part.strip()):
            return False
    return True


def get_turnaround_time(test_name):
    turnaround_times = []
    with open("medicalTests.txt", "r") as file:
        for line in file:
            parts = line.strip().split(', ')
            #Patient ID, Test name , Test date and time ,Numeric result value , Results unit , Status ,Results date and time only if the status is Completed
            if len(parts) >= 6:
                record_id, record_test_name = parts[0].split(': ')
                if record_test_name == test_name:
                    status = parts[4].lower()
                    if status == 'completed' and len(parts) == 6:
                        start_time = datetime.strptime(parts[1],
                                                       '%Y-%m-%d %H:%M')
                        end_time = datetime.strptime(parts[5],
                                                     '%Y-%m-%d %H:%M')
                        duration = end_time - start_time
                        turnaround_times.append(duration)

    if turnaround_times:
        avg_duration = sum(turnaround_times,
                           timedelta()) / len(turnaround_times)
        days, seconds = avg_duration.days, avg_duration.seconds
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{days:02d}-{hours:02d}-{minutes:02d}"
    else:
        return "00-00-00"  # Default if no completed tests found


def add_medical_test():
    test_name = input(
        "Please Enter the name of the medical test you want to add: ")

    while True:
        range = input(
            "Please Enter the normal range of your test in this format  (e.g., '> 13.8, < 17.2'): "
        )
        if validRange(range):
            break
        else:
            print("Invalid range format. Please try again.")

    while True:
        unit = input("Please Enter the unit of the test: ")
        Testunit = unit.lower()
        if (re.match(r'^[a-zA-Z/%]+$', Testunit)):
            break
        print("Invalid unit format. Please try again.")

    while True:
        turnaround_time = input(
            "Please Enter the turnaround time in this format (DD-HH-MM) ")

        if re.match(r'^\d{2}-\d{2}-\d{2}$', turnaround_time):
            break
        print("Invalid turnaround time format. Please try again.")

    new_test = f"{test_name}; {range}; {unit}, {turnaround_time}\n"

    with open("medicalTests.txt", "a") as file:
        file.write("\n" + new_test)

    print("New medical test added successfully!")

def updateMedicalTests():
    with open("medicalTests.txt", "r") as file:
        medical_tests = file.readlines()

    for i, test in enumerate(medical_tests):
        print(f"{i+1}. {test.strip()}")

    while True:
        test_index = input("Enter the number of the test you want to update (or 'q' to quit): ")
        if test_index.lower() == 'q':
            break
        elif test_index.isdigit() and 1 <= int(test_index) <= len(medical_tests):
            test_to_update = medical_tests[int(test_index) - 1]
            parts = test_to_update.split('; ')
            test_name = parts[0]

            while True:
                new_test_range = input(f"Enter the new normal range for {test_name} (e.g., '> 13.8, < 17.2'): ")
                if validRange(new_test_range):
                    break
                else:
                    print("Invalid range format. Please try again.")

            new_test_unit = input(f"Enter the new unit for {test_name}: ")
            if not re.match(r'^[a-zA-Z/%]+$', new_test_unit):
                print("Invalid unit format. Please try again.")
                continue

            while True:
                new_test_turnaround = input(f"Enter the new turnaround time for {test_name} in this format (DD-HH-MM): ")
                if re.match(r'^\d{2}-\d{2}-\d{2}$', new_test_turnaround):
                    break
                else:
                    print("Invalid turnaround time format. Please try again.")

            updated_test = f"{test_name}; {new_test_range}; {new_test_unit}, {new_test_turnaround}\n"
            medical_tests[int(test_index) - 1] = updated_test

            with open("medicalTests.txt", "w") as file:
                file.writelines(medical_tests)

            print("Medical test updated successfully!")
        else:
            print("Invalid input. Please try again.")


def filterByPatientID():
    while True:
        patient_id = input("Enter patient ID (7 digits): ")
        if patient_id.isdigit() and len(patient_id) == 7:
            break
        else:
            print("Invalid patient ID, must be a 7-digit number.")

    filtered_records = []
    with open(medicalRecordFile, 'r') as file:
        for line in file:
            if line.startswith(patient_id):
                filtered_records.append(line.strip())

    if not filtered_records:
        print(f"No records found for patient ID {patient_id}.")
    else:
        print("Filtered records:")
        for record in filtered_records:
            print(record)


def filterByTestName():
    test_name = input("Enter the test name (up to 10 characters): ")
    if len(test_name) > 10:
        print("Test name must be 10 characters or less.")
        return

    filtered_records = []
    with open(medicalRecordFile, 'r') as file:
        for line in file:
            if test_name in line:
                filtered_records.append(line.strip())

    if not filtered_records:
        print(f"No records found for test name '{test_name}'.")
    else:
        print("Filtered records:")
        for record in filtered_records:
            print(record)


def getTestRange(test_name):
    with open("medicalTests.txt", 'r') as file:
        for line in file:
            parts = line.strip().split('; ')
            if parts[0] == test_name:
                return parts[1]
    return None

def filterByAbnormalTests():
    abnormal_tests = []
    with open(medicalRecordFile, 'r') as file:
        for line in file:
            parts = line.strip().split(', ')
            if len(parts) <= 6:
                result_value = float(parts[2])
                test_name = parts[0]
                test_range = getTestRange(test_name)
                if test_range:
                    range_parts = test_range.split(', ')
                    if range_parts[0].startswith('>'):
                        if result_value <= float(range_parts[0].split()[1]):
                            abnormal_tests.append(line.strip())
                    elif range_parts[0].startswith('<'):
                        if result_value >= float(range_parts[0].split()[1]):
                            abnormal_tests.append(line.strip())

    if not abnormal_tests:
        print("No abnormal tests found.")
    else:
        print("Abnormal tests:")
        for test in abnormal_tests:
            print(test)



def filterByDateRange():
    while True:
        start_date = input("Enter the start date (YYYY-MM-DD): ")
        if re.match(r'^\d{4}-\d{2}-\d{2}$', start_date):
            break
        else:
            print("Invalid date format. Please try again.")

    while True:
        end_date = input("Enter the end date (YYYY-MM-DD): ")
        if re.match(r'^\d{4}-\d{2}-\d{2}$', end_date):
            break
        else:
            print("Invalid date format. Please try again.")

    filtered_records = []
    with open(medicalRecordFile, 'r') as file:
        for line in file:
            parts = line.strip().split(', ')
            if len(parts) >= 3:
                test_date = datetime.strptime(parts[1], '%Y-%m-%d %H:%M')
                if start_date <= test_date.strftime('%Y-%m-%d') <= end_date:
                    filtered_records.append(line.strip())

    if not filtered_records:
        print(f"No records found between {start_date} and {end_date}.")
    else:
        print("Filtered records:")
        for record in filtered_records:
            print(record)

def filterByStatus():
    while True:
        test_status = input("Enter the status to filter by (Pending, Completed, Reviewed): ")
        if test_status.lower() in ['pending', 'completed', 'reviewed']:
            break
        else:
            print("Invalid status, must be one of: Pending, Completed, Reviewed.")

    filtered_records = []
    with open(medicalRecordFile, 'r') as file:
        with open(medicalRecordFile, 'r') as file:
            for line in file:
                if test_status in line:
                    filtered_records.append(line.strip())


    if not filtered_records:
        print(f"No records found with status '{test_status}'.")
    else:
        print("Filtered records:")
        for record in filtered_records:
            print(record)


def advancedFilter():
    filtered_records = None
    criteria = []
    
    while True:
        print("\nAdvanced Filter Menu:")
        print("1. Add Patient ID filter")
        print("2. Add Test Name filter")
        print("3. Add Abnormal tests filter")
        print("4. Add Date Range filter")
        print("5. Add Status filter")
        print("6. Add Turnaround Time filter")
        print("7. Apply filters and show results")
        print("8. Return to main menu")
        
        choice = input("Enter your choice (1-8): ")
        
        if choice == '1':
            filtered_records = applyFilter(filterByPatientID, filtered_records)
            criteria.append("Patient ID")
        elif choice == '2':
            filtered_records = applyFilter(filterByTestName, filtered_records)
            criteria.append("Test Name")
        elif choice == '3':
            filtered_records = applyFilter(filterByAbnormalTests, filtered_records)
            criteria.append("Abnormal Tests")
        elif choice == '4':
            filtered_records = applyFilter(filterByDateRange, filtered_records)
            criteria.append("Date Range")
        elif choice == '5':
            filtered_records = applyFilter(filterByStatus, filtered_records)
            criteria.append("Status")
        elif choice == '6':
            filtered_records = applyFilter(filterByTurnaroundTime, filtered_records)
            criteria.append("Turnaround Time")
        elif choice == '7':
            if filtered_records is None:
                print("No filters applied. Please apply at least one filter.")
            else:
                print(f"\nApplying filters: {', '.join(criteria)}")
                displayResults(filtered_records)
        elif choice == '8':
            break
        else:
            print("Invalid choice. Please try again.")

def applyFilter(filter_function, current_records):
    new_records = filter_function()
    if current_records is None:
        return new_records
    else:
        return [record for record in current_records if record in new_records]

def displayResults(records):
    if not records:
        print("No records found matching all criteria.")
    else:
        print("Filtered records:")
        for record in records:
            print(record)



def filterByTurnaroundTime():
    min_time = int(input("Enter minimum turnaround time in minutes: "))
    max_time = int(input("Enter maximum turnaround time in minutes: "))
    
    filtered_records = []
    with open(medicalRecordFile, 'r') as file:
        for line in file:
            parts = line.strip().split(', ')
            if len(parts) >= 7 and parts[4].lower() == 'completed':
                start_time = datetime.strptime(parts[1], '%Y-%m-%d %H:%M')
                end_time = datetime.strptime(parts[6], '%Y-%m-%d %H:%M')
                turnaround_time = (end_time - start_time).total_seconds() / 60
                if min_time <= turnaround_time <= max_time:
                    filtered_records.append(line.strip())
    
    return filtered_records


def filterMedicalTests():
    while True:
        print("\nFilter medical tests by:")
        print("1. Patient ID")
        print("2. Test Name")
        print("3. Abnormal tests")
        print("4. Test added to the system within a specific period")
        print("5. Test status")
        print("6. Test turnaround time within a period")
        print("7. Advanced filter (combine multiple criteria)")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == '1':
            displayResults(filterByPatientID())
        elif choice == '2':
            displayResults(filterByTestName())
        elif choice == '3':
            displayResults(filterByAbnormalTests())
        elif choice == '4':
            displayResults(filterByDateRange())
        elif choice == '5':
            displayResults(filterByStatus())
        elif choice == '6':
            displayResults(filterByTurnaroundTime())
        elif choice == '7':
            advancedFilter()
        elif choice == '8':
            break



def exportmedicalRecords():
    headers = ['patientID', 'testname', 'date', 'testRange', 'testunit', 'status', 'turnaroundtime']
    with open(medicalRecordFile, 'r') as file:
        patientrecords = file.readlines()

    # list to store the patient medical Records 
    patientMedicalRecords = []
    for record in patientrecords:
        # First, split by colon to separate patientID and the rest
        patientID, rest = record.strip().split(':', 1)
        
        # Now split the rest by comma
        fields = rest.strip().split(',')
        
        testname = fields[0].strip()
        date = fields[1].strip()
        testRange = fields[2].strip()
        testunit = fields[3].strip()
        status = fields[4].strip()
        
        turnaroundtime = fields[5].strip() if len(fields) > 5 else ''

        # dictionary for the current record data 
        patientRecord_dic = {
            'patientID': patientID,
            'testname': testname,
            'date': date,
            'testRange': testRange,
            'testunit': testunit,
            'status': status,
            'turnaroundtime': turnaroundtime,
        }
        # add the record to the list 
        patientMedicalRecords.append(patientRecord_dic)

    with open('medical_Records.csv', 'w', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()

        for rec in patientMedicalRecords:
            writer.writerow(rec)

    print("The patient medical records exported successfully to 'medical_Records.csv'.")

def importMedicalRecord():
    patientMedicalRecords2 = []
    
    with open('medical_Records.csv', 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            patientMedicalRecords2.append(row)

    for rec in patientMedicalRecords2:
        print(f"Patient ID: {rec['patientID']}")
        print(f"Test Name: {rec['testname']}")
        print(f"Date: {rec['date']}")
        print(f"Test Range: {rec['testRange']}")
        print(f"Test Unit: {rec['testunit']}")
        print(f"Status: {rec['status']}")
        if rec['status'].lower() == 'completed':
            print(f"Turnaround Time: {rec['turnaroundtime']}")
        print()


def main():
    while True:
        mainMenu()
        choice = input("enter your choice:")
        if choice == '1':
            add_medical_test()
        elif choice == '2':
            addNewMedicalRecord()
        elif choice == '3':
            updatePatientRecords()
        elif choice == '4':
            updateMedicalTests()
        elif choice == '5':
            filterMedicalTests()
        elif choice == '7':
            exportmedicalRecords()
        elif choice == '8':
            importMedicalRecord()
        elif choice == '9':
            print("Exiting")
            break
        else:
            print("invalid choice, please enter a valid choice again")        



if __name__ == "__main__":
    main()
