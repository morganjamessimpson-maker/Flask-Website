from flask import Flask, render_template, request, url_for, session, jsonify
import random

app = Flask(__name__)
current_object = random.choice(["cat.png", "cheese.png", "tires.png"])
app.secret_key = b'(>//:fgdsfghj#%^*('


@app.route("/timeup", methods=["POST"])
def time_up():
       message1 = "Your time is up"
       return jsonify({"status": "ok", "message": message1})


@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    global current_object
    if "team" not in session:
        session["team"] = 1
    if "p1" not in session:
        session["p1"] = ""
    if "p2" not in session:
        session["p2"] = ""
    if "current_ob" not in session:
        session["current_ob"] = current_object = random.choice(["cat.png",
"cheese.png",
"tires.png",
"Yacht PNG 1.png",
"Yacht PNG 10.png",
"Yacht PNG 11.png",
"Yacht PNG 12.png",
"Yacht PNG 13.png",
"Yacht PNG 14.png",
"Yacht PNG 15.png",
"Yacht PNG 16.png",
"Yacht PNG 17.png",
"Yacht PNG 18.png",
"Yacht PNG 19.png",
"Yacht PNG 2.png",
"Yacht PNG 20.png",
"Yacht PNG 21.png",
"Yacht PNG 22.png",
"Yacht PNG 23.png",
"Yacht PNG 24.png",
"Yacht PNG 25.png",
"Yacht PNG 26.png",
"Yacht PNG 27.png",
"Yacht PNG 28.png",
"Yacht PNG 29.png",
"Yacht PNG 3.png",
"Yacht PNG 30.png",
"Yacht PNG 31.png",
"Yacht PNG 32.png",
"Yacht PNG 33.png",
"Yacht PNG 34.png",
"Yacht PNG 35.png",
"Yacht PNG 36.png",
"Yacht PNG 37.png",
"Yacht PNG 38.png",
"Yacht PNG 39.png",
"Yacht PNG 4.png",
"Yacht PNG 40.png",
"Yacht PNG 41.png",
"Yacht PNG 42.png",
"Yacht PNG 43.png",
"Yacht PNG 44.png",
"Yacht PNG 45.png",
"Yacht PNG 46.png",
"Yacht PNG 47.png",
"Yacht PNG 48.png",
"Yacht PNG 49.png",
"Yacht PNG 5.png",
"Yacht PNG 50.png",
"Yacht PNG 51.png",
"Yacht PNG 52.png",
"Yacht PNG 53.png",
"Yacht PNG 54.png",
"Yacht PNG 55.png",
"Yacht PNG 56.png",
"Yacht PNG 57.png",
"Yacht PNG 58.png",
"Yacht PNG 59.png",
"Yacht PNG 6.png",
"Yacht PNG 60.png",
"Yacht PNG 61.png",
"Yacht PNG 62.png",
"Yacht PNG 63.png",
"Yacht PNG 7.png",
"Yacht PNG 8.png",
"Yacht PNG 9.png",
"Bear PNG 1.png",
"Bear PNG 10.png",
"Bear PNG 11.png",
"Bear PNG 12.png",
"Bear PNG 13.png",
"Bear PNG 14.png",
"Bear PNG 15.png",
"Bear PNG 16.png",
"Bear PNG 17.png",
"Bear PNG 18.png",
"Bear PNG 19.png",
"Bear PNG 2.png",
"Bear PNG 20.png",
"Bear PNG 21.png",
"Bear PNG 22.png",
"Bear PNG 23.png",
"Bear PNG 24.png",
"Bear PNG 25.png",
"Bear PNG 26.png",
"Bear PNG 27.png",
"Bear PNG 28.png",
"Bear PNG 29.png",
"Bear PNG 3.png",
"Bear PNG 30.png",
"Bear PNG 31.png",
"Bear PNG 32.png",
"Bear PNG 33.png",
"Bear PNG 34.png",
"Bear PNG 35.png",
"Bear PNG 36.png",
"Bear PNG 37.png",
"Bear PNG 38.png",
"Bear PNG 39.png",
"Bear PNG 4.png",
"Bear PNG 40.png",
"Bear PNG 41.png",
"Bear PNG 42.png",
"Bear PNG 43.png",
"Bear PNG 44.png",
"Bear PNG 45.png",
"Bear PNG 5.png",
"Bear PNG 6.png",
"Bear PNG 7.png",
"Bear PNG 8.png",
"Bear PNG 9.png",])
        

    if "p1A" not in session:
        session["p1A"] = "Womp Womp Womp your answer was incorrect!"
    if "p2A" not in session:
        session["p2A"] = "Womp Womp Womp your answer was incorrect!"
    
    guess = None
    message = ""
    message1 = ""
    correct = None
    final_message = ""
    p1A = ""
    p2A = ""
    file_to_answer = {
    "cat.png": "cat",
    "cheese.png": "cheese",
    "tires.png": "tires",
    }
    
    for i in range(1,64):
        file_to_answer[f"Yacht PNG {i}.png"] = "boat"

    for i in range(1,45):
        file_to_answer[f"Bear PNG {i}.png"] = ["bear"]

    
    if request.method == "POST":
        current_object = session["current_ob"]
        answer = file_to_answer.get(current_object, "unknown")
        guess = request.form.get("guess")


        if guess == "":
            message = "please enter a guess"
        else:
            # if answer is correct
            if guess == answer:
                correct = url_for('static', filename=r'c:\Users\annec\Downloads\New game\static\ding-101377.mp3') 
                if session["team"] == 1:
                    session["p1"] = guess
                    session["p1A"] = "Good job! your answer was correct"
                else:
                    session["p2"] = guess
                    session["p2A"] = "Good job! your answer was correct"
    
            # if answer is incorrect    
            if guess != answer:
                correct = url_for('static', filename=r'c:\Users\annec\Downloads\New game\static\ding-101377.mp3') 
                if session["team"] == 1:
                    session["p1"] = guess
                else:
                    session["p2"] = guess
            session["team"] += 1

            if session["team"] >= 3:
                p1 = session.get("p1", "")
                p2 = session.get("p2", "")
                p1A = session.get("p1A")
                p2A = session.get("p2A")
                session.clear()
                return render_template("gameover.html", p1=p1, p2=p2, p1A=p1A, p2A = p2A)

    p1 = session.get("p1", "")  
    p2 = session.get("p2", "")
    return render_template(
        "index.html",
        guess=guess,
        message=message,
        current_object=current_object,
        correct=correct,
        final_message=final_message,
        p1=p1,
        p2=p2,
        message1 = message1
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
