# End-to-End AI Capstone Project

A modular, secure, and interactive AI system that demonstrates the integration of computer vision, natural language processing, and system automation.

## 🌟 Features

-   **Face Authentication**: Secures the command interface using real-time face detection.
-   **Rule-Based Dialog**: Understands natural language commands for common tasks.
-   **Automated Execution**: Performs system actions like opening apps, searching the web, and checking time.
-   **Premium UI**: A futuristic "Holo-Blue" interface with glassmorphism effects.

## 🛠️ Architecture

The system is built on a modular Python backend with a Flask web server:

1.  **Security Module (`modules/security.py`)**: Handles camera feed and face verifications.
2.  **Dialog Module (`modules/dialog.py`)**: Parses user input to determine intent.
3.  **Executor Module (`modules/executor.py`)**: Executes the determined actions.
4.  **Orchestrator (`app.py`)**: Tying everything together and serving the frontend.

## 🚀 Setup & Usage

### 1. Prerequisites
-   Python 3.8+
-   Webcam

### 2. Installation
```bash
# Clone the repository (if not already done)
git clone <repository-url>
cd End_to_End_AI_Capstone

# Install dependencies
pip install -r requirements.txt
```

### 3. Running the App
```bash
python app.py
```
Access the interface at `http://localhost:5000`.

### 4. Basic Commands
Once authenticated (face visible):
-   "Hello"
-   "What time is it?"
-   "Open calculator"
-   "Search [query]"

## 📂 Project Structure
```
End_to_End_AI_Capstone/
├── modules/          # Core logic
│   ├── security.py
│   ├── dialog.py
│   └── executor.py
├── static/           # Frontend assets
│   ├── css/
│   └── js/
├── templates/        # HTML templates
├── app.py            # Main application
├── requirements.txt
├── demo_script.md    # Demonstration guide
└── README.md
```
