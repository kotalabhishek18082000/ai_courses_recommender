from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")

# RECOMMENDATION API
@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json
    category = data.get("category")
    knowledge = data.get("knowledge")

    courses = []

    if category == "Cloud" and knowledge == "Beginner":
        courses = [
            {"title": "Cloud Computing Basics", "video": "https://www.youtube.com/watch?v=EN4fEbcFZ_E"},
            {"title": "Introduction to AWS", "video": "https://www.youtube.com/watch?v=ulprqHHWlng"},
            {"title": "Cloud Architecture Fundamentals", "video": "https://www.youtube.com/watch?v=2LaAJq1lB1Q"},
            {"title": "Virtualization Concepts", "video": "https://www.youtube.com/watch?v=FZR0rG3HKIk"}
        ]

    elif category == "Cloud" and knowledge == "Intermediate":
        courses = [
            {"title": "AWS Solutions Architect", "video": "https://www.youtube.com/watch?v=Ia-UEYYR44s"},
            {"title": "Azure Administrator", "video": "https://www.youtube.com/watch?v=10PbGbTUSAg"},
            {"title": "Google Cloud Engineer", "video": "https://www.youtube.com/watch?v=jpno8FSqpc8"},
            {"title": "Docker & Kubernetes", "video": "https://www.youtube.com/watch?v=3c-iBn73dDE"}
        ]

    elif category == "AI" and knowledge == "Beginner":
        courses = [
            {"title": "Introduction to AI", "video": "https://www.youtube.com/watch?v=2ePf9rue1Ao"},
            {"title": "Python for AI", "video": "https://www.youtube.com/watch?v=rfscVS0vtbw"},
            {"title": "Math for Machine Learning", "video": "https://www.youtube.com/watch?v=I74ymkoNTnw"},
            {"title": "AI Basics", "video": "https://www.youtube.com/watch?v=JMUxmLyrhSk"}
        ]

    elif category == "Web" and knowledge == "Beginner":
        courses = [
            {"title": "HTML & CSS Fundamentals", "video": "https://www.youtube.com/watch?v=mU6anWqZJcc"},
            {"title": "JavaScript for Beginners", "video": "https://www.youtube.com/watch?v=PkZNo7MFNFg"},
            {"title": "Responsive Web Design", "video": "https://www.youtube.com/watch?v=srvUrASNj0s"},
            {"title": "Web Development Basics", "video": "https://www.youtube.com/watch?v=Q33KBiDriJY"}
        ]

    return jsonify(courses)



if __name__ == "__main__":
    app.run(debug=True)
