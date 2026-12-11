high_income = True
good_credit = False
senior_citizen = False

# If one of them is false in and condition, it stops evaulating further
if high_income and good_credit and not senior_citizen:
    print("Eligilbe")


# If one of them is true in or condition, it stops evaulating further
if high_income or good_credit or not senior_citizen:
    print("Eligilbe")
