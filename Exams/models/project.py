class Project:
    def __init__(self,project_id,project_name,emplyee_id,project_cost):
        self.project_id =project_id
        self.project_name = project_name
        self.emplyee_id = emplyee_id
        self.project_cost = project_cost
    def display(self):
        print(f"""{self.project_id } {self.project_name} {self.emplyee_id} {self.project_cost}""")