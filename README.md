# Medical Records Management System

Menu-driven medical system to store, manage, and retrieve medical test data for patients. Uses text files for records and test definitions, with CSV export/import and filtering (by patient ID, test name, abnormal results, date range, status, turnaround time, and combined criteria).

## Overview

The system maintains:

- **Medical test records** — Stored in `medicalRecordFile` (no extension). Each line: `patientID: testName, testDate, resultValue, unit, status [, resultDate]`. Patient ID is 7 digits; test name ≤ 10 characters; date format `YYYY-MM-DD HH:MM`; status: Pending, Completed, Reviewed.
- **Test definitions** — Stored in `medicalTests.txt`. Each line: `testName; normalRange; unit, turnaroundTime` (e.g. `> 15, < 20`, `DD-HH-MM`).

**Features:** Add/update medical tests and patient records; filter by patient ID, test name, abnormal tests, date range, status, or turnaround time; advanced filter (combine criteria); export to `medical_Records.csv` and import from CSV. Input validation for IDs, dates, result format, and status.

---

## Project structure

```
.
├── README.md
├── python_project_1220184_1221124.pdf   # Project report
├── project2_linux.py                     # Main application (menu, CRUD, filters, CSV I/O)
├── patients.py                            # Patients class (minimal)
├── medicalRecordFile                      # Patient medical records (text, one record per line)
├── medicalTests.txt                       # Medical test definitions (name, range, unit, turnaround)
└── medical_Records.csv                    # Exported/imported records (CSV)
```

---

## Requirements

- **Python 3.x** (no extra packages; uses only `datetime`, `re`, `csv`, `typing`).
- **File paths:** `project2_linux.py` sets `medicalRecordFile` to a full path (e.g. `C:/Users/.../medicalRecordFile`). Adjust this variable if your data file lives elsewhere. `medicalTests.txt` and `medical_Records.csv` are read/written in the current working directory unless you change the code.

---

## Usage

Run the main script:

```bash
python project2_linux.py
```

**Main menu:**

| Option | Action |
|--------|--------|
| **1** | Add new medical test (name, normal range, unit, turnaround time) to `medicalTests.txt`. |
| **2** | Add new medical test record (patient ID, test name, date, result, status, optional result date) to `medicalRecordFile`. |
| **3** | Update existing patient record (by patient ID, test name, and test date; then enter new result, status, etc.). |
| **4** | Update medical tests in `medicalTests.txt` (list tests by number, then edit range/unit/turnaround). |
| **5** | Filter medical tests — by Patient ID, Test Name, Abnormal tests, Date range, Status, Turnaround time, or Advanced (combine multiple filters). |
| **7** | Export all records from `medicalRecordFile` to `medical_Records.csv`. |
| **8** | Import records from `medical_Records.csv` and display them (no merge into `medicalRecordFile` in current code). |
| **9** | Exit. |

**Notes:** Load or add records (option 2) before filtering or exporting. Option 6 (Generate textual summary reports) appears in the menu but has no handler in the main loop; only 1–5, 7, 8, 9 are wired. For filtering by abnormal tests or ranges, ensure the test name in records exists in `medicalTests.txt` with a valid range (e.g. `> 15, < 20` or `< 100`).

---

## Data formats

**medicalRecordFile (one line per record):**

```
patientID: testName, YYYY-MM-DD HH:MM, resultValue, unit, status [, resultDate]
```

**medicalTests.txt:**

```
testName; normalRange; unit, DD-HH-MM
```

Example: `Hemoglobin (Hgb); > 15, < 20; mg/dl, 00-03-05`

**medical_Records.csv:** Headers `patientID`, `testname`, `date`, `testRange`, `testunit`, `status`, `turnaroundtime`. Exported from `medicalRecordFile`; import reads and displays rows.

---

## Report

Project description, design, and testing:  
**`python_project_1220184_1221124.pdf`**
