import csv

filename = "appointments.csv"

# Ask how many appointments to record
n = int(input("How many appointments do you want to add? "))

# Open file once for all entries
with open(filename, "a", newline='') as f:
    writer = csv.writer(f)

    # Optional: write header if file is empty
    f.seek(0, 2)
    if f.tell() == 0:
        writer.writerow(["Patient Name", "Age", "Phone", "Doctor", "Date", "Time"])

    # Loop through appointment entries
    for i in range(n):
        print(f"\n=== Enter details for appointment {i+1} ===")
        name = input("Enter Patient Name: ").strip()
        age = input("Enter Age: ").strip()
        phone = input("Enter Phone: ").strip()
        doctor = input("Enter Doctor Name: ").strip()
        date = input("Enter Date (DD-MM-YYYY): ").strip()
        time = input("Enter Time (HH:MM): ").strip()

        # Write one row per appointment
        writer.writerow([name, age, phone, doctor, date, time])

        print(f"Appointment {i+1} saved successfully!")

print("\nAll appointments have been recorded in 'appointments.csv'.")
