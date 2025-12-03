m1=int(input("Enter marks of math: "))
m2=int(input("Enter marks of physics: "))
m3=int(input("Enter marks of biology: "))
m4=int(input("Enter marks of chemistry: "))
total=m1+m2+m3+m4
percentage = (total / 400) * 100 
if percentage > 70:
    grade = "Distinction"
elif percentage > 60:
    grade = "First Division"
elif percentage > 40:
    grade = "Pass"
else:
    grade = "Fail"
print("Total Marks:", total)
print("Percentage:", percentage, "%")
print("Grade:", grade)