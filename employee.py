class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
    def show(self):
        print(self.name)
    def get_id(self):
        return self.emp_id