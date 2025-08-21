def check_voting_eligibility(age):
    if age >= 18:
        return "You are eligible to vote."
    else:
        return "You are not eligible to vote."
age = int(input("Enter your age: "))
eligibility_message = check_voting_eligibility(age)
print(eligibility_message)