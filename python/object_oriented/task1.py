class Employee:
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
        
    def show_details(self):
        print(f"Employee Name:{self.name}.")
        print(f"Employee Id:{self.emp_id}.")
        print(f"Employee Salary:{self.salary}.")
print("List of Employee::--")        
employee1=Employee("Bishal Regmi",101,40000)
employee1.show_details()
print('')
employee2=Employee("Susmita Regmi",102,50000)
employee2.show_details()