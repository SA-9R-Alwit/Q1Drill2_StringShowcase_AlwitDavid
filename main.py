from pyscript import document

def compute_average(event=None):
    try:
        # Get values from inputs
        score1 = float(document.getElementById("score1").value)
        score2 = float(document.getElementById("score2").value)

        # Compute average
        average = (score1 + score2) / 2

        # Determine pass/fail
        result = "Yes" if average >= 75 else "No"

        # Display results in HTML
        document.getElementById("average").innerText = str(round(average, 2))
        document.getElementById("result").innerText = result

    except Exception:
        document.getElementById("average").innerText = "Error"
        document.getElementById("result").innerText = "Invalid input"
