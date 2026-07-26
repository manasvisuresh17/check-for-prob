def a_and_b(a, b):
    if a == 1 and b == 1:
        return True
    elif a == 2 and b == 1:
        return True
    else:
        return False

def calculate_probability(a, b):
    if a_and_b(a, b):
        prob_student = 0.3
        if b == 1:
            prob_dining = 0.75
        else:
            prob_dining = 0.25
    print('Probability of a given b :', prob_dining)
    if a==2:
        prob_student = 0.7
        if b==1:
            prob_dining = 0.6
        else:
            prob_dining = 0.4
    print('Probability of a given b :', prob_dining)
    prob_a_and_b = prob_student*prob_dining
    return round(prob_a_and_b, 3)
print("check the probaility of any event occuring . first enter your choice.")
print("id the student a freshman ? \n 1. yes \n 2. no")
a = int(input("enter your choice (1/2): "))
print("is the student dining in the cafeteria ? \n 1. yes \n 2. no")
b=int(input("enter your choice (1/2):"))
print("here is the probability o fboth th eveents occuring :", calculate_probability(a, b))
