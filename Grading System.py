# Function defined once at the top, so it isn't redefined on every loop
def grade(results1, results2):
    # Convert both inputs to numbers and work out the module average
    module_results = (int(results1) + int(results2)) / 2

    # Store the average so it can be used for the overall grade later
    overall_results.append(module_results)

    return module_results


print("Welcome to your grading system")

print("Please enter your name.")

# Starting values
name = ""
results1 = 0
results2 = 0

overall_results = []  # Holds the average for each module
overall_grade = 0

online = True  # Keeps the main loop running

count = 0  # Number of modules entered

# Keep asking until a name is entered
while name == "":
    print("Please enter your name")
    name = input()
    if name == "":
        print("Invalid name")

    else:
        break

print("Hello", name)

# Main loop: enter results for each module
while online:

    print("Enter first result")

    results1 = input()

    print("Enter second result")

    results2 = input()

    # Call the function and show the module average
    print("You got", grade(results1, results2), "in this module")

    count += 1
    print("Press 1 to enter another module or any other key to exit")
    user = input()

    # Anything other than 1 ends the loop
    if user != "1":
        online = False

print("Here is your list of module results:")
print(overall_results)

# Add up every module average
i = 0
for results in range(count):

    overall_grade += overall_results[i]
    i += 1

# Divide by the number of modules to get the overall average
overall_grade /= count

# Work out the degree classification from the overall grade
if overall_grade >= 70:
    print("You have achieved a 1st class grade in this course with an overall grade of:", round(overall_grade, 2))
elif overall_grade < 70 and overall_grade >= 60:
    print("You have achieved a 2:1 grade in this course with an overall grade of:", round(overall_grade, 2))
elif overall_grade < 60 and overall_grade >= 50:
    print("You have achieved a 2:2 grade in this course with an overall grade of:", round(overall_grade, 2))
elif overall_grade < 50 and overall_grade >= 40:
    print("You have achieved a 3rd grade in this course with an overall grade of:", round(overall_grade, 2))
else:
    print("You have failed this course with an overall grade of:", round(overall_grade, 2))