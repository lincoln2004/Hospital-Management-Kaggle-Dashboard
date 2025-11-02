# ➕ Hospital Management Dashboard with Streamlit

This project was inspired by the following dataset: https://www.kaggle.com/datasets/jaderz/hospital-beds-management/

A data generator that reproduces the same tables and features, accompanied by an interactive Streamlit dashboard for visualization and analysis.

## Tables:

### Patients
| Column           | Description                                               |
|------------------|-----------------------------------------------------------|
| `patient_id`     | Unique identifier for each patient.                       |
| `name`           | Full name of the patient.                                 |
| `age`            | Patient's age in years.                                   |
| `arrival_date`   | Date when the patient was arrived.            |
| `departure_date` | Date when the patient was discharged or left.             |
| `service`        | Type of medical service or department attended.           |
| `satisfaction`   | Patient satisfaction level (0-100).    |

### Staffs

| Column       | Description                                  |
|---------------|----------------------------------------------|
| `staff_id`    | Unique identifier for each staff member.     |
| `staff_name`  | Full name of the staff member.               |
| `role`        | Position or job title of the staff member.   |
| `service`     | Department or service area they belong to.   |

### Weekly Services

| Column              | Description                                                                 |
|----------------------|------------------------------------------------------------------------------|
| `week`               | Week number in the year (1–52).                                       |
| `year`               | Year corresponding to the recorded data.                                   |
| `service`            | Department or medical service being monitored.                             |
| `available_beds`     | Number of hospital beds available during the week.                         |
| `patient_request`    | Number of patients requesting admission.                                   |
| `patient_admitted`   | Number of patients successfully admitted.                                  |
| `patient_refused`    | Number of patients refused due to lack of capacity or other reasons.        |
| `satisfaction`       | Overall patient satisfaction level or score for that service and week.|

### Staff Schedule

| Column        | Description                                                      |
|----------------|------------------------------------------------------------------|
| `week`         | Week number in the year (1–52).                            |
| `staff_name`   | Full name of the staff member assigned for the week.                                 |
| `service`      | Department or medical service where the staff member works.      |
| `present`      | Indicates if the staff member was present during the given week. |
| `year`         | Year corresponding to the recorded data.                         |
