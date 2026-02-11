# End-to-End AI Capstone Demo Script

Follow this script to demonstrate the capabilities of the AI system.

## 1. Setup Phase
1.  Open the terminal.
2.  Navigate to `D:\SYNTEXHUB PROJECTS\End_to_End_AI_Capstone`.
3.  Run the application: `python app.py`.
4.  Open your browser to `http://localhost:5000`.

## 2. Authentication Phase
*Initial State*: The screen shows "SCANNING..." and the terminal input is locked.

**Action**: Look at the camera.
**Expected Result**:
- A green box appears around your face.
- "Authenticated: Admin" label is shown.
- The status indicator changes to "ACCESS GRANTED: Admin".
- The command input field is unlocked.

## 3. Command Execution Phase
*Goal*: Demonstrate the dialog and execution capabilities.

### Scenario A: Greeting
**Action**: Type `Hello` in the command box and press Enter (or click EXECUTE).
**Response (Log)**: "Hello! I am your AI assistant. How can I help you?"

### Scenario B: Time Check
**Action**: Type `What time is it?`
**Response (Log)**: "The time is HH:MM:SS."

### Scenario C: Web Search
**Action**: Type `Search Artificial Intelligence`
**Response (Log)**: "Searching Google for 'Artificial Intelligence'."
**System Action**: A new browser tab opens with the Google search results.

### Scenario D: Open Application
**Action**: Type `Open calculator`
**Response (Log)**: "Opening Calculator."
**System Action**: The Windows Calculator app launches.

## 4. Security Check (Negative Test)
**Action**: Cover the camera or step away.
**Expected Result**:
- The status indicator changes back to "SCANNING...".
- The terminal input is locked.
- You cannot type commands.
