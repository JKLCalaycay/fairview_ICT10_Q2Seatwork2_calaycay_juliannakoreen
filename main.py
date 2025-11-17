from pyscript import document, display

def general_weighted_average (e): #this is for the computations

    document.getElementById("student_info").innerHTML = ""
    document.getElementById("summary").innerHTML = ""
    document.getElementById("output").innerHTML = ""

    firstname = document.getElementById("first_name").value
    lastname = document.getElementById("last_name").value

    science = float(document.getElementById("sci").value)
    math = float(document.getElementById("math").value)  #these are the floats
    english = float(document.getElementById("eng").value)
    ICT = float(document.getElementById("ict").value)
    filipino = float(document.getElementById("fil").value)
    PE = float(document.getElementById("pe").value)

    subjects = ["Science", "Math", "English", "ICT", "Filipino", "PE"]

    units = (5, 5, 5, 3, 2, 1)

    grades = (science, math, english, ICT, filipino, PE)

    weighted_sum = 0
    for grade, weight in zip(grades, units):
        weighted_sum += grade * weight

    total_units = sum(units)
    gwa = weighted_sum / total_units

    #Hi maam im not sure to explain this part because I wasnt in the discussion but i think these are some crucial codes for the code!

    summary = f"""
{subjects[0]}: {science:.0f}
{subjects[1]}: {math:.0f}
{subjects[2]}: {english:.0f}
{subjects[3]}: {ICT:.0f}
{subjects[4]}: {filipino:.0f}
{subjects[5]}: {PE:.0f}
"""

    # Display outputs
    display(f"Name: {firstname} {lastname}", target="student_info")
    display(summary, target="summary")
    display(f"Your general weighted average is {gwa:.2f}", target="output")