from pyscript import display, document

def general_weighted_average(e):

    document.getElementById("student_info").innerText = ""
    document.getElementById("summary").innerText = ""
    document.getElementById("output").innerText = ""

    first_name = document.getElementById('first_name').value or "N/A"
    last_name = document.getElementById('last_name').value or "N/A"

    # Convert inputs to float, default to 0 if empty
    science = float(document.getElementById('science').value or 0)
    math = float(document.getElementById('math').value or 0)
    english = float(document.getElementById('english').value or 0)
    filipino = float(document.getElementById('filipino').value or 0)
    ict = float(document.getElementById('ict').value or 0)
    pe = float(document.getElementById('pe').value or 0)
    ss = float(document.getElementById('ss').value or 0)
    tle = float(document.getElementById('tle').value or 0)

    units_subject = (5, 5, 5, 3, 2, 1, 1, 2)  # weights
    subjects = ['science', 'math', 'english', 'filipino', 'ict', 'pe', 'ss', 'tle']

    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 +
                    ict * 2 + pe * 1 + ss * 1 + tle * 2)
    total_units = sum(units_subject)
    gwa = weighted_sum / total_units

    summary = f"""
    {subjects[0]}: {science:.0f}
    {subjects[1]}: {math:.0f}
    {subjects[2]}: {english:.0f}
    {subjects[3]}: {filipino:.0f}
    {subjects[4]}: {ict:.0f}
    {subjects[5]}: {pe:.0f}
    {subjects[6]}: {ss:.0f}
    {subjects[7]}: {tle:.0f}
    """

    display(f"Name: {first_name} {last_name}", target="student_info")
    display(summary, target="summary")
    display(f"Your General Weighted Average is: {gwa:.2f}", target="output")
