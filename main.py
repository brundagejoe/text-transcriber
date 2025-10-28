from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import threading
import queue
import numpy as np
import sounddevice as sd
import wave
import tempfile
import os
import whisper
import base64
import json
import time

app = Flask(__name__)
CORS(app)


class AudioTranscriber:
    def __init__(self):
        self.is_recording = False
        self.audio_frames = []
        self.recording_stream = None
        self.whisper_model = None
        self.waveform_data = []

        # Load Whisper model in background
        threading.Thread(target=self.load_whisper_model, daemon=True).start()

    def load_whisper_model(self):
        """Load Whisper model in background thread"""
        try:
            print("Loading Whisper model...")
            self.whisper_model = whisper.load_model("base")
            print("Whisper model loaded successfully")
        except Exception as e:
            print(f"Error loading Whisper model: {e}")

    def audio_callback(self, indata, frames, time, status):
        """Callback for audio recording"""
        if self.is_recording:
            self.audio_frames.append(indata.copy())
            # Store waveform data (use RMS for simple visualization)
            rms = np.sqrt(np.mean(indata**2))
            self.waveform_data.append(rms)
            # Keep only last 200 samples for display
            if len(self.waveform_data) > 200:
                self.waveform_data = self.waveform_data[-200:]

    def start_recording(self):
        """Start audio recording"""
        if self.is_recording:
            return False

        self.is_recording = True
        self.audio_frames = []
        self.waveform_data = []

        try:
            self.recording_stream = sd.InputStream(
                samplerate=16000,
                channels=1,
                dtype=np.float32,
                callback=self.audio_callback
            )
            self.recording_stream.start()
            return True
        except Exception as e:
            print(f"Error starting recording: {e}")
            self.is_recording = False
            return False

    def append_recording(self):
        """Start recording and append to existing audio"""
        if self.is_recording:
            return False

        self.is_recording = True
        # Don't clear existing audio_frames - append to them
        self.waveform_data = []

        try:
            self.recording_stream = sd.InputStream(
                samplerate=16000,
                channels=1,
                dtype=np.float32,
                callback=self.audio_callback
            )
            self.recording_stream.start()
            return True
        except Exception as e:
            print(f"Error starting recording: {e}")
            self.is_recording = False
            return False

    def stop_recording(self):
        """Stop audio recording"""
        if not self.is_recording:
            return False

        self.is_recording = False

        if self.recording_stream:
            self.recording_stream.stop()
            self.recording_stream.close()

        return True

    def clear_recording(self):
        """Clear current recording"""
        self.stop_recording()
        self.audio_frames = []
        self.waveform_data = []

    def transcribe_audio(self):
        """Transcribe recorded audio using Whisper"""
        if not self.audio_frames or not self.whisper_model:
            return "No audio recorded or Whisper model not loaded"

        try:
            # Save audio to temporary file
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
                # Convert float32 audio to int16 for WAV file
                audio_data = np.concatenate(self.audio_frames)
                audio_int16 = (audio_data * 32767).astype(np.int16)

                wf = wave.open(tmp_file.name, 'wb')
                wf.setnchannels(1)
                wf.setsampwidth(2)  # 2 bytes for int16
                wf.setframerate(16000)
                wf.writeframes(audio_int16.tobytes())
                wf.close()

                # Transcribe with Whisper
                result = self.whisper_model.transcribe(tmp_file.name)
                transcription = result["text"].strip()

                # Clean up
                os.unlink(tmp_file.name)

                return transcription

        except Exception as e:
            return f"Transcription error: {e}"


# Global transcriber instance
transcriber = AudioTranscriber()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/start_recording', methods=['POST'])
def start_recording():
    success = transcriber.start_recording()
    return jsonify({'success': success})


@app.route('/api/append_recording', methods=['POST'])
def append_recording():
    success = transcriber.append_recording()
    return jsonify({'success': success})


@app.route('/api/stop_recording', methods=['POST'])
def stop_recording():
    success = transcriber.stop_recording()
    return jsonify({'success': success})


@app.route('/api/clear_recording', methods=['POST'])
def clear_recording():
    transcriber.clear_recording()
    return jsonify({'success': True})


@app.route('/api/get_waveform', methods=['GET'])
def get_waveform():
    # Convert numpy float32 to regular Python floats for JSON serialization
    waveform_data = [float(x) for x in transcriber.waveform_data]
    return jsonify({'waveform': waveform_data})


@app.route('/api/transcribe', methods=['POST'])
def transcribe():
    transcription = transcriber.transcribe_audio()
    return jsonify({'transcription': transcription})


@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify({
        'is_recording': transcriber.is_recording,
        'has_audio': len(transcriber.audio_frames) > 0,
        'model_loaded': transcriber.whisper_model is not None
    })


if __name__ == '__main__':
    print("Starting Audio Transcriber Web App...")
    print("Open your browser to: http://localhost:5555")
    app.run(debug=True, host='0.0.0.0', port=5555)
