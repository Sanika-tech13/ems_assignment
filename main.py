emp_id = {
    101: {"name": "Satya Nadella", "age": 55, "designation": "Project Manager", "salary": 3000000},
    102: {"name": "Shravani Kulkarni", "age": 50, "designation": "Project Manager", "salary": 2500000},
    103: {"name": "Anuj Sharma", "age": 45, "designation": "Developer", "salary": 3000000},
    104: {"name": "Rohit Kumar", "age": 40, "designation": "Tester", "salary": 700000},
    105: {"name": "Priya Singh", "age": 35, "designation": "HR", "salary": 1000000},
    106: {"name": "Amit Verma", "age": 20, "designation": "Intern", "salary": 250000},
    107: {"name": "Neha Gupta", "age": 21, "designation": "Intern", "salary": 200000},
    108: {"name": "Vikram Patel", "age": 32, "designation": "Data Analyst", "salary": 2000000},
    109: {"name": "Riya Sharma", "age": 27, "designation": "Business Analyst", "salary": 2500000},
    110: {"name": "Karan Singh", "age": 29, "designation": "Product Manager", "salary": 3500000}
}


def add_employee():
   emp_id_input = int(input("Enter Employee ID: "))
   if emp_id_input in emp_id:
       print("Employee ID already exists. Please try again.")
       return
   print("-" * 20)
   name = input("Enter Employee Name: ")
   age = int(input("Enter Employee Age: "))
   designation = input("Enter Employee Designation: ")
   salary = int(input("Enter Employee Salary: "))
   emp_id[emp_id_input] = {"name": name, "age": age, "designation": designation, "salary": salary}
   print("Employee added successfully.") 
   print("-" * 20) 

def view_employee():
    if not emp_id:
        print("No employees found.")
    else:
        for emp_id_key, emp_details in emp_id.items():
            print("-" * 20)
            print(f"Employee ID: {emp_id_key}")
            print(f"Name: {emp_details['name']}")
            print(f"Age: {emp_details['age']}")
            print(f"Designation: {emp_details['designation']}")
            print(f"Salary: {emp_details['salary']}")
            print("-" * 20)
def update_employee():
    new_emp_id = int(input("Enter Employee ID to update: "))
    if new_emp_id in emp_id:
        print("-" * 20)
        name = input("Enter new Employee Name:")
        age = int(input("Enter new employee age:"))
        designation = input("Enter New designation:")
        salary = int(input("Enter new employee salary:"))
        emp_id[new_emp_id] = {"name": name, "age": age, "designation": designation, "salary": salary}
        print("Employee details updated successfully."  )
        print("-" * 20)
    else:
        print("Employee ID not found. Please try again.")  
def delete_employee():
    del_emp_id =int(input("Enter Employee ID to delete:"))
    if del_emp_id in emp_id:
        del emp_id[del_emp_id]
        print("-" * 20)
        print("Employee deleted successfully.")
        print("-" * 20)
    else: 
        print("-" * 20)
        print("Employee ID not found. Please try again.")
        print("-" * 20)
def search_employee():
    search_emp_id = int(input("Enter the Employee ID TO search:"))
    if search_emp_id in emp_id:
        print("-" * 20)
        emp_details = emp_id[search_emp_id]
        print(f"Employee ID:{search_emp_id}")
        print(f"Name: {emp_details['name']}")   
        print(f"Age: {emp_details['age']}")
        print(f"Designation: {emp_details['designation']}")
        print(f"Salary: {emp_details['salary']}")
        print("-" * 20)
    else:
        print("-" * 20)
        print("Employee not found")
        print("-" * 20)

def main_menu():
    while True:
        print("-" * 20)
        print("Welcome to the Employee Management System")
        print("1. Add New Employee ")
        print("2. View Employee Details")
        print("3. Update Employee Details")
        print("4. Delete Employee")
        print("5. Search for Employee")
        print("6. Exit")
        print("-" * 20)
        try:
            choice = int(input("enter your choice:"))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if choice == 1 :
            add_employee()
        elif choice == 2 :
            view_employee()
        elif choice == 3:
            update_employee()
        elif choice == 4:
            delete_employee()
        elif choice == 5:
            search_employee()
        elif choice == 6:
            print("Exiting the Employee Management System.")
            break
        else:
            print("Invalid choice.")
main_menu()

        

            
  