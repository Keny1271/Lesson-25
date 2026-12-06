class Employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructor called, Employee deleted.")
def Createobj():
        print('Creating Object...')
        obj = Employee()
        print('function end...')
        return obj
print('Calling Createobj() function...')
obj = Createobj()
print('Object created.')