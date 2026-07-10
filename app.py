from flask import Flask, request, jsonify
from flask_cors import CORS
from PyPDF2 import PdfReader

# CREATE APP
app = Flask(__name__)
CORS(app)

# ---------------- HOME ----------------
@app.route('/')
def home():
    return "Backend Running 🚀"


# ---------------- ASK AI ----------------
@app.route('/ask', methods=['POST'])
def ask_ai():
    data = request.json
    question = data.get("question").lower()

    if "pid" in question:
        answer = """
<strong>PID Controller:</strong><br><br>
• Proportional → reacts to present error<br>
• Integral → reacts to past error<br>
• Derivative → predicts future error<br><br>
Used in industrial control systems for stability and accuracy.
"""

    elif "cnc" in question:
        answer = """
<strong>CNC (Computer Numerical Control):</strong><br><br>
CNC machines are automated machines controlled by computer programs.<br><br>

• Used for cutting, drilling, milling operations<br>
• High precision and accuracy<br>
• Reduces human effort<br><br>

<strong>Applications:</strong> Manufacturing, automotive, aerospace industries.
"""

    elif "robot" in question or "robotics" in question:
        answer = """
<strong>Robotics:</strong><br><br>
Robotics is a branch of engineering that deals with designing and building robots.<br><br>

• Combines mechanical + electronics + AI<br>
• Used in automation and manufacturing<br><br>

<strong>Examples:</strong> Industrial robots, humanoid robots.
"""

    elif "microcontroller" in question or "8051" in question:
        answer = """
<strong>Microcontroller:</strong><br><br>
A microcontroller is a compact integrated circuit designed to govern a specific operation.<br><br>

• Contains CPU, memory, I/O ports<br>
• Used in embedded systems<br><br>

<strong>Examples:</strong> Arduino, 8051 microcontroller.
"""

    elif "hydraulic" in question:
        answer = """
<strong>Hydraulics:</strong><br><br>
Hydraulics is a technology that uses liquid to transmit power.<br><br>

• Based on Pascal’s Law<br>
• Used in heavy machinery<br><br>

<strong>Applications:</strong> Cranes, excavators, brakes.
"""

    elif "plc" in question:
        answer = """
<strong>PLC (Programmable Logic Controller):</strong><br><br>
PLC is an industrial computer used to control machines.<br><br>

• Highly reliable<br>
• Used in automation systems<br><br>

<strong>Applications:</strong> Manufacturing, process control.
"""

    elif "sensor" in question:
        answer = """
<strong>Sensors:</strong><br><br>
Sensors are devices that detect changes in environment and send signals.<br><br>

• Convert physical parameters into electrical signals<br><br>

<strong>Examples:</strong> Temperature sensor, pressure sensor.
"""

    elif "ai" in question:
        answer = """
<strong>Artificial Intelligence:</strong><br><br>
AI is the simulation of human intelligence in machines.<br><br>

• Includes machine learning and deep learning<br>
• Used in automation, robotics, chatbots<br><br>

<strong>Applications:</strong> Self-driving cars, virtual assistants.
"""

    else:
        answer = f"""
<strong>Answer:</strong><br><br>
You asked: {question}<br><br>
This topic is not yet trained.<br><br>
Try topics like: PID, CNC, Robotics, PLC, AI, Hydraulics.
"""

    return jsonify({"answer": answer})


# ---------------- TEXT SUMMARY ----------------
@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.json
    text = data.get("text")

    if text.strip() == "":
        return jsonify({"summary": "Please enter some text."})

    summary = f"""
<strong>Summary:</strong><br><br>
{text[:200]}...<br><br>
(This is a short simulated summary)
"""

    return jsonify({"summary": summary})


# ---------------- PDF UPLOAD & SUMMARY ----------------
@app.route('/upload-pdf', methods=['POST'])
def upload_pdf():
    file = request.files.get('file')

    if not file:
        return jsonify({"summary": "No file uploaded"})

    try:
        reader = PdfReader(file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        if text.strip() == "":
            return jsonify({"summary": "No readable text found in PDF"})

        summary = f"""
<strong>PDF Summary:</strong><br><br>
{text[:300]}...<br><br>
(This is a simulated summary of your PDF)
"""

        return jsonify({"summary": summary})

    except Exception as e:
        return jsonify({"summary": f"Error reading PDF: {str(e)}"})


# ---------------- EXAM GENERATOR ----------------
@app.route('/generate-questions', methods=['POST'])
def generate_questions():
    data = request.json
    topic = data.get("topic")
    difficulty = data.get("difficulty")

    if topic.strip() == "":
        return jsonify({"questions": "Please enter a topic."})

    if difficulty == "Easy":
        questions = f"""
1. What is {topic}?<br>
2. Define {topic}.<br>
3. List basic concepts of {topic}.<br>
4. Give example of {topic}.<br>
5. Why is {topic} important?
"""
    elif difficulty == "Medium":
        questions = f"""
1. Explain {topic}.<br>
2. Describe working principle.<br>
3. Derive formula.<br>
4. Applications of {topic}.<br>
5. Solve basic problem.
"""
    else:
        questions = f"""
1. Derive equations.<br>
2. Analyze real system.<br>
3. Compare concepts.<br>
4. Solve numerical.<br>
5. Limitations of {topic}.
"""

    return jsonify({"questions": questions})


# ---------------- RUN SERVER ----------------
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
