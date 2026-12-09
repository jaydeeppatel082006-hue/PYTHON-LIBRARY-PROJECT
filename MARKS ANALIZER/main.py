# Student Marks Analyzer
# Very Easy
# Create an array of student marks and calculate:
# - Average marks
# - Highest and lowest marks
# - Total marks
# - Students scoring above average
# NumPy: mean(), max(), min(), sum()



import numpy as np

marks = np.array([44,55,47,87,78])

print("STUDENTS MARKS")
print("-------------------")
print(marks)

print("STUDENTS FINAL REPORT ")
print("---------------------------")

print("THE SUM OF MARKS IS : ",marks.sum())
print("THE AVRAGE MARKS IS : ",marks.mean())
print("THE HIGHEAT MARKS IS : ",marks.max())
print("THE LOWEST MARKS IS : ",marks.min())

perc = marks.sum()

finalper = ( perc /  500)*100
print("THE PERCENTAGE IS :",finalper)

if finalper >= 28:
    print("THE STUDENT IS PASS")
elif finalper <28 :
    print("THE STUDENT IS FAIL")
else:
    print("error")