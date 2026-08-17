from collections import deque
import heapq

# Regular patient queue
regular_queue = deque()

# Emergency patient priority queue
emergency_queue = []

# Patient ID counter
patient_id = 1


def add_regular_patient():
    global patient_id

    print("\n--- Add Regular Patient ---")

    name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    problem = input("Enter patient problem: ")

    patient = {
        "id": patient_id,
        "name": name,
        "age": age,
        "problem": problem
    }

    regular_queue.append(patient)

    print("\nPatient added successfully!")
    print("Patient ID:", patient_id)

    patient_id += 1


def add_emergency_patient():
    global patient_id

    print("\n--- Add Emergency Patient ---")

    name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    problem = input("Enter patient problem: ")

    print("\nPriority:")
    print("1 - Critical")
    print("2 - Serious")
    print("3 - Normal Emergency")

    priority = int(input("Enter priority: "))

    patient = {
        "id": patient_id,
        "name": name,
        "age": age,
        "problem": problem
    }

    heapq.heappush(
        emergency_queue,
        (priority, patient_id, patient)
    )

    print("\nEmergency patient added successfully!")
    print("Patient ID:", patient_id)

    patient_id += 1


def serve_patient():

    if emergency_queue:

        priority, pid, patient = heapq.heappop(emergency_queue)

        print("\n--- Serving Emergency Patient ---")
        print("Patient ID:", patient["id"])
        print("Name:", patient["name"])
        print("Age:", patient["age"])
        print("Problem:", patient["problem"])
        print("Priority:", priority)

    elif regular_queue:

        patient = regular_queue.popleft()

        print("\n--- Serving Regular Patient ---")
        print("Patient ID:", patient["id"])
        print("Name:", patient["name"])
        print("Age:", patient["age"])
        print("Problem:", patient["problem"])

    else:
        print("\nNo patients waiting.")


def display_patients():

    print("\n========== EMERGENCY PATIENTS ==========")

    if emergency_queue:

        for priority, pid, patient in sorted(emergency_queue):

            print(
                f"ID: {patient['id']} | "
                f"Name: {patient['name']} | "
                f"Age: {patient['age']} | "
                f"Problem: {patient['problem']} | "
                f"Priority: {priority}"
            )

    else:
        print("No emergency patients.")

    print("\n========== REGULAR PATIENTS ==========")

    if regular_queue:

        for patient in regular_queue:

            print(
                f"ID: {patient['id']} | "
                f"Name: {patient['name']} | "
                f"Age: {patient['age']} | "
                f"Problem: {patient['problem']}"
            )

    else:
        print("No regular patients.")


def main():

    while True:

        print("\n========================================")
        print("   HOSPITAL PATIENT QUEUE MANAGEMENT")
        print("========================================")

        print("1. Add Regular Patient")
        print("2. Add Emergency Patient")
        print("3. Serve Patient")
        print("4. Display Waiting Patients")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_regular_patient()

        elif choice == "2":
            add_emergency_patient()

        elif choice == "3":
            serve_patient()

        elif choice == "4":
            display_patients()

        elif choice == "5":
            print("\nThank you for using the system!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()
