import streamlit as st
import cv2
import numpy as np
import time
import pyttsx3
import threading
from core.hand_detector import HandDetector
from core.classifier import classify_hand

# Page Config
st.set_page_config(
    page_title="SignSpeak - ASL Interpreter",
    page_icon="👋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
with open('assets/style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Initialize Session State
if "sentence" not in st.session_state:
    st.session_state.sentence = ""
if "last_char" not in st.session_state:
    st.session_state.last_char = ""
if "char_count" not in st.session_state:
    st.session_state.char_count = 0

# Text-to-Speech Engine (running in thread to avoid blocking UI)
def speak_text(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def speak_async(text):
    if text.strip():
        threading.Thread(target=speak_text, args=(text,)).start()

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    detection_confidence = st.slider("Detection Confidence", 0.0, 1.0, 0.7)
    
    st.markdown("---")
    st.markdown("### 📝 History")
    st.text_area("Transcript", value=st.session_state.sentence, height=200, key="transcript_area")
    
    if st.button("Clear History"):
        st.session_state.sentence = ""
        st.experimental_rerun()

    st.markdown("---")
    st.markdown("*Currently Supports: A, B, C, D, L, V, Y*")

# Main Content
st.title("👋 SignSpeak: Real-time ASL Interpreter")

col1, col2 = st.columns([3, 2])

with col1:
    st.markdown("### Live Camera Feed")
    stframe = st.empty()

with col2:
    st.markdown("### Detection")
    st.markdown('<div class="output-box">Detected Character<br><span class="detected-char" id="char-display">waiting...</span></div>', unsafe_allow_html=True)
    
    st.markdown("### Constructed Sentence")
    sentence_placeholder = st.empty()
    sentence_placeholder.markdown(f'<div class="output-box" style="font-size: 1.5em; text-align: left;">{st.session_state.sentence}</div>', unsafe_allow_html=True)
    
    if st.button("🗣️ Speak Sentence"):
        speak_async(st.session_state.sentence)
        
    if st.button("❌ Backspace"):
        st.session_state.sentence = st.session_state.sentence[:-1]

# Initialize Detector
detector = HandDetector(detection_con=detection_confidence)

# Application Logic
if "camera_active" not in st.session_state:
    st.session_state.camera_active = False

start_cam = st.button("Start Camera 📷", key="start_cam")
stop_cam = st.button("Stop Camera ⏹️", key="stop_cam")

if start_cam:
    st.session_state.camera_active = True
if stop_cam:
    st.session_state.camera_active = False

cap = cv2.VideoCapture(0)

# Variables for debouncing detections
prev_char = None
frame_count = 0
stable_frames_required = 15 # Number of consistent frames to confirm a character

while st.session_state.camera_active:
    ret, frame = cap.read()
    if not ret:
        st.error("Could not access webcam.")
        break
    
    # Mirror and Process
    frame = cv2.flip(frame, 1)
    frame = detector.find_hands(frame)
    lm_list = detector.find_position(frame)
    
    current_char = None
    
    if len(lm_list) != 0:
        # Get dimensions for drawing specific overlay if needed
        # h, w, c = frame.shape
        detected_char = classify_hand(lm_list) # Simplified classifier needs list of coords
        
        # We need to adapt classify_hand logic. 
        # classify_hand expects lm_list from HandDetector which is [[id, x, y], ...]
        
        # Re-implement simplified classify calling here or import
        # Assuming imported correctly.
        
        # Debouncing Logic
        if detected_char:
            current_char = detected_char
            if current_char == prev_char:
                frame_count += 1
            else:
                frame_count = 0
                prev_char = current_char
            
            # If stable detection
            if frame_count > stable_frames_required:
                # Only add if distinct from last added char or after delay?
                # For this demo, let's just display it prominently
                
                # To add to sentence: User might want spacing. 
                # Let's add only if different from the very last character appended to sentence?
                # Or use a specific "Space" gesture?
                
                # For now, just update display
                pass

            cv2.putText(frame, f"Char: {current_char}", (50, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 255), 3)

    # Update UI outside loop logic (kind of, Streamlit reruns script on interaction but we are in a while loop)
    # We update placeholders
    
    if current_char and frame_count > stable_frames_required:
         # Update the big display
         # We can't update session state easily inside the loop without rerun, 
         # but we can update the placeholder.
         
         # Hacky way to update sentence: check time
         # If same char held for 2 seconds -> append?
         # Let's keep it simple: Show current stable char.
         pass

    # Display detected char
    display_text = current_char if current_char else "..."
    
    # We need to use html replacement for the placeholder to update just that part
    # But st.markdown doesn't support element ID updates directly without rerun.
    # We just overwrite the whole block.
    
    # Optimize: Only update if changed visually
    # But detection is frequent.
    
    # stframe.image(frame, channels="BGR") is main loop.
    stframe.image(frame, channels="BGR", use_column_width=True)
    
    # Update text display
    # This might flicker if done every frame. 
    # Better to update only on change.
    
    # To append to sentence:
    # A button "Add" might be better than auto-add.
    # Check if user presses "Space" key on keyboard? Streamlit doesn't capture keys well globally.
    
    # Let's add an "Auto-Add" toggle? 
    # For now: Display current prediction clearly.
    
    # Since we are in a loop, we can't rely on button clicks outside easily.
    # We rely on session state for control.
    
cap.release()
