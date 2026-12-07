from production import Production
from employee3 import employee1, employee2, employee3, employee4, employee5
from machine import machine1, machine2, machine3, machine4, machine5


production1 = Production(employee1, machine1, "A")
production2 = Production(employee2, machine2, "B")
production3 = Production(employee3, machine3, "C")
production4 = Production(employee4, machine4, "D")
production5 = Production(employee5, machine5, "A")

production1.display_info()
production2.display_info()
production3.display_info()
production4.display_info()
production5.display_info()

print(production1.check_target(220, 7))
print(production2.check_target(220,7))
print(production3.check_target(220,7))
print(production4.check_target(220,7))
print(production5.check_target(220,7))


