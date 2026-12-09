# Project 2 — NumPy Calculator
# Beginner Project
# Project overview
# This calculator will perform mathematical operations on NumPy arrays.



import numpy as np

arr1 = np.array([1,2,3,4,5])
arr2= np.array([2,4,6,8,10])
sumarr1 = np.sum(arr1)
print("THE SUM OF ARR1 : ",sumarr1)
sumarr2 = np.sum(arr2)
print("THE SUM OF ARR2 : ",sumarr2)

print("--------------------FINAL CALCULATIONS REPORT  --------------------")

# addition 
su = np.sum([arr1,arr2])
print("SUM  : ",su)


# subtraction
 
sub = np.subtract(sumarr1,sumarr2)
print("SUBTRACTION : ",sub)


# multiplication

mul = np.multiply(sumarr1,sumarr2)
print("MULTIPLICATION : ",mul)

# divide

div =  np.divide(sumarr1,sumarr2)
print("DIVIDE : ",div)

#square

sq = np.sqrt(sumarr1)
print("SQUARE ROOT OF 1 : ",sq)
sq2 = np.sqrt(sumarr2)
print("SQUARE ROOT OF 2 : ",sq2)


# square

sq3 = np.square(sumarr1)
print("SQUARE OF  1 : ",sq3)
sq4 = np.square(sumarr2)
print("SQUARE OF  2 : ",sq4)