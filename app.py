from flask import Flask, render_template, Response, request, jsonify
import cv2
import threading
from modules.security import FaceAuth
from modules.dialog import DialogManager
from modules.executor import CommandExecutor

app = Flask(__name__)

# Initialize Modules
face_auth = FaceAuth()
dialog_manager = DialogManager()
command_executor = CommandExecutor()

# Global State
camera = None
camera_lock = threading.Lock()
is_authenticated = False
current_user = None

def get_camera():
    global camera
    with camera_lock:
        if camera is None:
            camera = cv2.VideoCapture(0)
    return camera

def gen_frames():
    global is_authenticated, current_user
    while True:
        cam = get_camera()
        success, frame = cam.read()
        if not success:
            break
        else:
            # Face Detection / Auth Logic
            faces = face_auth.detect_face(frame)
            
            # Simple simulation: If face detected, auth is true
            # In a real app, we'd match embeddings
            if len(faces) > 0:
                is_authenticated = True
                current_user = "Admin"
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                    cv2.putText(frame, "Authenticated: Admin", (x, y-10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            else:
                is_authenticated = False
                current_user = None

            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/status')
def status():
    return jsonify({
        'authenticated': is_authenticated,
        'user': current_user
    })

@app.route('/command', methods=['POST'])
def command():
    if not is_authenticated:
        return jsonify({'response': "Access Denied. Please authenticate first."})
    
    data = request.json
    text = data.get('command')
    
    intent, params = dialog_manager.process_input(text)
    
    if intent == 'UNKNOWN':
        response = "I didn't understand that."
    else:
        # Execute Command
        # Mapping intent to executor logic
        executor_intent = intent 
        response = command_executor.execute(executor_intent, params)
        
    return jsonify({'response': response, 'intent': intent, 'params': params})

if __name__ == '__main__':
    app.run(debug=True, threaded=True)
