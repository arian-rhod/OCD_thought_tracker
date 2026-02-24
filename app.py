@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    suggestion = ""
    if request.method == "POST":
        user_input = request.form["thought"].lower()
        score = 0
        details = []

        # OCD keyword categories
        physical_keywords = [
            "check", "wash", "clean", "lock", "repeat", "count", "touch"
        ]
        mental_keywords = [
            "what if", "should", "guilt", "moral", "mistake",
            "blame", "repeat in mind", "perfect", "harm", "sin",
            "count silently", "memory doubt"
        ]
        # Emotion keywords
        emotion_keywords = {
            "anxiety": ["anxious", "worried", "nervous", "tense", "panic"],
            "sad": ["sad", "depressed", "unhappy", "low", "gloomy"],
            "happy": ["happy", "joyful", "excited", "content", "good"],
        }

        # Check physical OCD triggers
        for word in physical_keywords:
            if word in user_input:
                score += 1
                details.append(f"Physical trigger: '{word}'")

        # Check mental OCD triggers
        for word in mental_keywords:
            if word in user_input:
                score += 1
                details.append(f"Mental trigger: '{word}'")

        # Check explicit emotion keywords
        detected_emotions = []
        for emotion, keywords in emotion_keywords.items():
            for word in keywords:
                if word in user_input:
                    detected_emotions.append(emotion.capitalize())

        # Determine intensity
        if score == 0 and not detected_emotions:
            result = "Detected emotion: POSITIVE"
            suggestion = "No strong OCD patterns detected. Stay calm and continue your day."
        elif score == 0 and detected_emotions:
            # User feels anxiety or other emotions, even without OCD triggers
            result = "Detected emotion: " + ", ".join(detected_emotions)
            suggestion = "You expressed this emotion. Try grounding exercises or deep breathing."
        elif score <= 2:
            result = "Detected emotion: LOW ANXIETY"
            suggestion = ("Slight OCD thought detected. Try 5 deep breaths, "
                          "distraction, or let the thought pass without repeating it.")
        elif score <= 4:
            result = "Detected emotion: MEDIUM ANXIETY"
            suggestion = ("Moderate OCD thought detected. Consider writing it down once "
                          "or performing a brief grounding exercise.")
        else:
            result = "Detected emotion: HIGH ANXIETY"
            suggestion = ("High OCD thought detected. Pause, take deep breaths, "
                          "avoid repeating mentally, and focus on grounding exercises.")

        if details:
            result += "<br>Details: " + ", ".join(details)

    return render_template("index.html", result=result, suggestion=suggestion)