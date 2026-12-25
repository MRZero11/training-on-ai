from pyDatalog import pyDatalog
pyDatalog.create_terms('emp,shared,name,X,Y,Z')
#لبموظفين وأسماءهم
+name('Ahmed')
+name('Noor')
+name('Myasser')
#مجموعة حقائق عن الموظفين
+emp('Ahmed','doctor')
+emp('Noor','engineer')
+emp('Myasser', 'doctor')
#قاعدة تخرج العمل المشترك
shared(X,Y) <= emp(X,Z) & emp(Y,Z) & (X!=Y)
#الإستعلامات
print("employee with same job: ")
print(shared(X,Y))
print("="*40)
print("one emplyer job: ")
print(emp('Myasser',Y))
print("="*40)
print("the Engineer: ")
print(emp(X,'engineer'))
