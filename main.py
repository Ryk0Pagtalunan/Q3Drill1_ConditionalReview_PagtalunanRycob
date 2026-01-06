from pyscript import display, document

def ave_numbers(e):
    num1 = float(document.getElementById("score1").value)
    num2 = float(document.getElementById("score2").value)
    average = (num1 + num2) / 2 #computes for the average of the 2 scores

    if average >= 75 and average <= 100: #code to compute whether the average is passing
        result = "You Passed, Congratulations!"
    elif average <= 74: #code to compute whether the average is failing
        result = "You Failed, but there's always next time!"
    elif average > 100: #checks whether there's an average that's more than 100
        result = "Error, Pleas input only scores of 1 - 100, Thank you."

    if average <= 100: #runs the code when only plausible/ average is within 1-100
        display(average, target="average", append=False)
        display(result, target="pass", append=False)
    else: #runs when the average goes above 100
        display("Error", target="average", append=False)
        display(result, target="pass", append=False)