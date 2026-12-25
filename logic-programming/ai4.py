from pyDatalog import pyDatalog
pyDatalog.create_terms('sums, sub , product , X , Y , Z , A , B')

sums(X,Y,Z) <= (Z == X + Y) & (Y != Z) or (X != Z)
sub(X,Y,Z) <= (Z == X - Y) & (Y != Z) or (X != Z)
product(X,Y,Z) <= (Z == X * Y) & (Y != Z) or (X != Z)

print(sums(1,2,Z))
