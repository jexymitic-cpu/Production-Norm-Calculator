class Production:
    def __init__(self, employee, machine,shift):
        self.employee = employee
        self.machine = machine
        self.shift = shift

    def check_target(self, total_pieces, effective_hours):
        if total_pieces >= 30 * effective_hours:
            return True
        return False
    def display_info(self):
         print(f"Employee ID: {self.employee.id_number}")
         print(f"Machine ID: {self.machine.id_machine}")
    def get_employee_id(self):
        return self.employee.id_number
    
    
    def get_machine_id(self):
        return self.machine.id_machine
    
