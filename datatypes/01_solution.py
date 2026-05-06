age = input("Enter your age: ")
age_in_int = int(age)
if age_in_int < 13:
    print("User is child")
elif age_in_int < 20:
    print("User is teen")
elif age_in_int < 60:
    print("User is adult")
else:
    print("User is senior")