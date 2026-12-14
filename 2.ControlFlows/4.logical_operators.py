# and
# or
# not

high_income = True
good_credit = False
senior_citizen = False

# if high_income and good_credit:
#     print("Eligible")
# elif not senior_citizen:
#     print("Eligible")
# else:
#     print("Not eligible")

if high_income and good_credit:
    print("Eligible: high income with good credit")

elif senior_citizen and high_income:
    print("Eligible: senior citizen with high income")

elif high_income or good_credit:
    print("Conditionally eligible: review manually")

else:
    print("Not eligible")
