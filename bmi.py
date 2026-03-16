print(        "Welcome To BMI Calculator")
name = input("hey, enter your name?: \n")
weight = float(input(f"hey {name} what's your current weight?: \n"))
heigth = float(input(f"and what's your hieght in meter?: \n"))
age = int(input(f"and how old are you {name}?: \n"))
real_height = heigth * heigth
results = weight / real_height
Underweight = 18.5
Normal_weight = 24.9
obesity = 30
Overweight = 25
if results <= Underweight:
 print(f"hey {name} your BMI is '{results}' which is ranking in 'under weight, don't be mad or upset about it, you're more than your weight, just focus on bodybuilding and surplus calories and you'll be him soon!. ")
elif results > Underweight <= Normal_weight:
 print(f"hey {name} you BMI is '{results}'which is ranking in 'Normal weight you have healty body keep it up and keep improving!. ")
elif results > Normal_weight <= Overweight:
 print(f"hey {name} you BMI is soo high you're in '{results}' area, which is ranking in 'obesity', don't be mad or sad, you're more than your weight, just some dificit calories and sport will change your life!. ")
elif results >= obesity:
 print(f"hey {name} you BMI is soo high you're in '{results}' area, which is ranking in 'obesity', don't be mad or sad, you're more than your weight, just some dificit calories and sport will change your life!. ")

if age <= 12:
    print("You're still a child — it's easier to improve your health with good habits now!")
elif 13 <= age <= 17:
    print( "You're a teenager — great time to build strong, healthy habits!")
elif 18 <= age <= 59:
    print( "As an adult, consistent healthy habits bring big results over time.")
else:
     print("At your age, staying active and balanced is key to maintaining good health.")