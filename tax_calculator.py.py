from pyDatalog import pyDatalog

pyDatalog.create_terms('Person, Income, Category, Rate, Tax,'
                       'person, tax_rate, income_category, calculate_tax, must_pay_tax'
)


#قائمة الحقائق
+person("john", 45000)
+person("mary", 60000)
+person("alex", 20000)
+persom("linda",75000)

#فئات الضرائب حسب الدخل
+tax_rate("low_income",0.1)
+tax_rate("medium_income",0.2)
+tax_rate("high_income",0.3)

#قواعد تصنيف الدخل
income_category(Income, "low_income") <= (Income < 30000)
income_category(Income, "medium_income") <= (Income >= 30000) & (Income <= 60000)
income_category(Income, "high_income") <= (Income > 60000)

#قاعدة حساب الضريبة
calculate_tax(Person, Tax) <= (
    person(Person, Income)
    & income_category(Income, Category)
    & tax_rate(Category, Rate)
    & (Tax == Income * Rate)
)
