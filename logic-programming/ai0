from pyDatalog import pyDatalog
# الشروط
pyDatalog.create_terms('salary , tax_level , tax , profit ,remain_tax ,salaryaft, X , Y , Z,S,A,R,B,O ')
#الرواتب
+salary('abd', 500)
+salary('ahmed', 800)
+salary('noor', 400)
#مستوى الضريبة
+tax_level('low',0.05)
+tax_level('mid',0.10)
+tax_level('high',0.15)
# قواعد تصنيف مستوى الضريبة (الطريقة الصحيحة)
tax(X, 'low')  <= salary(X, S) & (S >= 400) & (S < 500)
tax(X, 'mid')  <= salary(X, S) & (S >= 500) & (S < 800)
tax(X, 'high') <= salary(X, S) & (S >= 800)

#قاعدة حساب الضريبة
remain_tax(X,Y) <= salary(X,B) & tax(X,S) & tax_level(S,R) & (Y == R * B)


#قاعدة حساب الراتب النهائي
salaryaft(X,Y) <= tax_level(A,S) & tax(X,A) & salary(X,O) & (Y == O - (O*S))
#استعلام
print(salaryaft('abd',Y))
print("=" * 30)
print(remain_tax('abd',Y))
