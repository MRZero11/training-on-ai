#سؤال عن شركة فيها موظفين وصلاحيات وصول للاانظمة
from pyDatalog import pyDatalog

pyDatalog.create_terms(
    'department, has_access, supervisor, indirect_supervisor, can_access, X, Y, Z, Dept'
)

+department('Ahmed', 'IT')
+department('Sara', 'IT')
+department('Khaled', 'HR')
+department('Layla', 'Finance')

+has_access('IT', 'Server_System')
+has_access('HR', 'Payroll_System')
+has_access('Finance', 'Accounting_System')

+supervisor('Ahmed', 'Sara')   # Ahmed supervises Sara
+supervisor('Sara', 'Khaled')  # Sara supervises Khaled
+supervisor('Khaled', 'Layla') # Khaled supervises Layla

indirect_supervisor(X, Y) <= supervisor(X, Z) & supervisor(Z, Y)
indirect_supervisor(X, Y) <= supervisor(X, Z) & indirect_supervisor(Z, Y) 

can_access(X, Y) <= department(X, Dept) & has_access(Dept, Y)

print('--- Indirect supervisors of Layla ---')
print(indirect_supervisor(X, 'Layla'))

print('--- Can Ahmed access Server_System? ---')
print (bool(can_access('Ahmed', 'Server_System')))

print('--- Can Layla access Server_System? ---')
print (bool(can_access('Layla', 'Server_System')))

print('--- All employees and systems they can access ---')
print(can_access(X, Y))

اريد اضافة هذا التمرين في مستودع , شو احط اسمه ومعلوماته بالمستودع
