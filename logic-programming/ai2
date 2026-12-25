from pyDatalog import pyDatalog
#مجموعة من الحقائق للهوايات
pyDatalog.create_terms('friendship, hobby , shared, X , Y , Z')
+hobby ('zaid' , 'swimming')
+hobby ('lana' , 'swimming')
+hobby ('john' , 'running')
#مجموعة من الحقائق للصداقة
+friendship('zaid' , 'lana')
+friendship('zaid' , 'john')
+friendship('john' , 'lana')
#قاعدة الهواية المشتركة
shared(X,Y) <= hobby(X,Z) & hobby(Y,Z) & friendship(X,Y)
#الاستعلام
print (shared(X,Y))
