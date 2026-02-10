"""
OPTIMIZED Enhanced Assistant with Improved Wake Word Detection
- Faster speech recognition with energy-based detection
- Better wake word isolation
- Reduced latency
- Consistent user feedback
"""

from faster_whisper import WhisperModel
from kokoro_onnx import Kokoro
import soundfile as sf
import sounddevice as sd
import numpy as np
from scipy import signal
import json
import os
import subprocess
import platform
import time
import re
import queue
import threading

class OptimizedAssistant:
    def __init__(self, 
                 stt_model="tiny.en",
                 tts_voice="af_sarah",
                 llm_model="llama3.2:1b",
                 config_file="config.json",
                 wake_word="clanker",
                 debug_mode=False):
        
        print("🎤 Initializing Optimized AI Assistant...")
        print("="*60)
        
        # Wake word setting
        self.wake_word = wake_word.lower()
        self.is_active = False
        self.debug_mode = debug_mode
        
        # Audio configuration optimized for speech
        self.sample_rate = 16000
        self.energy_threshold = 0.008  # Higher threshold with frequency filtering
        self.silence_duration = 0.8    # Shorter silence detection
        
        # Check dependencies
        self._verify_system()
        
        self.config = self._load_config(config_file)
        
        # Import ollama
        import ollama
        self.ollama = ollama
        
        # STT: Whisper with optimized settings
        print(f"\nLoading Whisper STT ({stt_model})...")
        self.stt = WhisperModel(
            stt_model, 
            device="cpu", 
            compute_type="int8",
            num_workers=4  # Increased parallel processing
        )
        
        # TTS: Kokoro
        print(f"Loading Kokoro TTS (voice: {tts_voice})...")
        self.tts = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
        self.tts_voice = tts_voice
        
        # LLM
        self.llm_model = llm_model
        
        # Conversation history
        self.conversation_history = []
        
        # Application paths
        self.app_paths = self._setup_app_paths()
        
        print("\n✅ Assistant ready!")
        print(f"🔊 Wake word: '{self.wake_word}'")
        if self.debug_mode:
            print("🐛 DEBUG MODE: ON")
        print("="*60 + "\n")
    
    def _verify_system(self):
        """Quick system verification"""
        try:
            # Check Ollama
            result = subprocess.run(["ollama", "--version"], capture_output=True, timeout=5)
            if result.returncode != 0:
                raise RuntimeError("Ollama not running")
            
            # Check files
            if not os.path.exists("kokoro-v1.0.onnx"):
                raise RuntimeError("kokoro-v1.0.onnx not found")
            if not os.path.exists("voices-v1.0.bin"):
                raise RuntimeError("voices-v1.0.bin not found")
                
            print("✓ System verified")
        except Exception as e:
            raise RuntimeError(f"System check failed: {e}")
    
    def _setup_app_paths(self):
        """Setup application paths"""
        os_type = platform.system()
        
        if os_type == "Windows":
            user_home = os.path.expanduser('~')
            return {
                "browser": r"C:\Users\aaronlime\AppData\Local\Vivaldi\Application\vivaldi.exe",
                "vivaldi": r"C:\Users\aaronlime\AppData\Local\Vivaldi\Application\vivaldi.exe",
                "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                "files": f"explorer.exe \"{user_home}\"",
                "explorer": f"explorer.exe \"{user_home}\"",
                "file explorer": f"explorer.exe \"{user_home}\"",
                "spotify": r"C:\Users\{}\AppData\Roaming\Spotify\Spotify.exe".format(os.environ.get('USERNAME', '')),
                "notepad": "notepad.exe",
                "calculator": "calc.exe",
                "settings": "ms-settings:",
            }
        return {}
    
    def _load_config(self, config_file):
        """Load configuration"""
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                return json.load(f)
        return {}
    
    def has_speech_energy(self, audio_data):
        """Check if audio contains speech energy with frequency filtering"""
        # Apply bandpass filter for human speech (85Hz - 3000Hz)
        # This filters out low rumbles and high-frequency background noise
        from scipy import signal
        
        # Design bandpass filter for human speech range
        nyquist = self.sample_rate / 2
        low_freq = 85 / nyquist  # Lower bound of human speech
        high_freq = 3000 / nyquist  # Upper bound of human speech
        
        # Create bandpass filter
        b, a = signal.butter(4, [low_freq, high_freq], btype='band')
        
        # Apply filter to audio
        filtered_audio = signal.filtfilt(b, a, audio_data.flatten())
        
        # Calculate RMS energy on filtered audio
        energy = np.sqrt(np.mean(filtered_audio**2))
        
        # Higher threshold since we're filtering out noise
        return energy > self.energy_threshold
    
    def listen_optimized(self, duration=3, wait_for_speech=True):
        """
        Optimized listening with energy detection
        Returns transcribed text only if speech is detected
        """
        try:
            # Record audio
            audio_data = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                dtype=np.float32
            )
            sd.wait()
            
            # Quick energy check - skip transcription if no speech
            if wait_for_speech and not self.has_speech_energy(audio_data):
                if self.debug_mode:
                    print("🐛 DEBUG - No speech energy detected, skipping transcription")
                return None
            
            # Save to temp file
            audio_file = "temp_recording.wav"
            sf.write(audio_file, audio_data, self.sample_rate)
            
            # Transcribe with optimized settings for speed
            segments, info = self.stt.transcribe(
                audio_file,
                beam_size=1,  # Reduced from 3 for 3x speed boost
                best_of=1,  # Single pass
                vad_filter=True,
                vad_parameters=dict(
                    min_silence_duration_ms=300,  # Faster silence detection
                    threshold=0.5  # Higher threshold for speed
                ),
                language="en",  # Skip language detection
                condition_on_previous_text=False  # Skip context for speed
            )
            
            # Collect text
            text_parts = []
            for segment in segments:
                if segment.text.strip():
                    text_parts.append(segment.text.strip())
            
            full_text = " ".join(text_parts).strip()
            
            # Debug output
            if self.debug_mode and full_text:
                print(f"🐛 DEBUG - Transcribed: '{full_text}'")
            
            return full_text if full_text else None
            
        except Exception as e:
            if self.debug_mode:
                print(f"🐛 DEBUG - Listen error: {e}")
            return None
    
    def extract_command_from_wake_phrase(self, text):
        """
        Intelligently extract command after wake word
        Returns: (has_wake_word, command_text)
        """
        text_lower = text.lower().strip()
        
        # Expanded wake word variations (based on common misrecognitions)
        wake_variations = [
            # Original
            "clanker", "clanka", "clanger",
            # Hard C/K sounds
            "kranker", "cracker", "crank", "clank", "cranker",
            # L variations
            "clinker", "clankor", "clunker", "planker", "blanker",
            # Soft variations
            "lanker", "klanger", "klanker",
            # With prepositions (sometimes captured)
            "with lanker", "for clanker", "hey clanker",
            # Common mishears
            "tanker", "flanker", "banker"
        ]
        
        # Find wake word and extract everything after it
        for wake in wake_variations:
            # Try to find wake word
            idx = text_lower.find(wake)
            if idx != -1:
                # Found wake word - extract command after it
                command_start = idx + len(wake)
                command = text_lower[command_start:].strip()
                
                if self.debug_mode:
                    print(f"🐛 DEBUG - Wake word '{wake}' found at position {idx}")
                    print(f"🐛 DEBUG - Extracted command: '{command}'")
                
                return True, command
        
        # No wake word found
        return False, text_lower.strip()
    
    def interpret_command_with_llm(self, text):
        """
        Use LLM to interpret and correct commands
        Handles typos like 'potify' -> 'spotify', 'opens' -> 'open'
        """
        try:
            # First, check if text looks like an app-opening command
            # Skip LLM interpretation for questions and general conversation
            app_keywords = ['open', 'launch', 'start', 'run', 'show']
            has_app_keyword = any(keyword in text.lower() for keyword in app_keywords)
            
            # If no app-related keywords, skip LLM interpretation
            if not has_app_keyword:
                if self.debug_mode:
                    print(f"🐛 DEBUG - No app keywords found, skipping LLM interpretation")
                return None
            
            available_apps = list(self.app_paths.keys())
            
            prompt = f"""You are a command interpreter. The user said: "{text}"

Available apps: {', '.join(available_apps)}

Task: Determine if this is a command to open an application.

Rules:
- If the user wants to open/launch/start an app, return ONLY the app name from the list
- Fix typos (potify→spotify, broswer→browser, opens→open)
- If it's a QUESTION, CONVERSATION, or NOT about opening apps, return "NOT_APP_COMMAND"
- Return ONLY ONE WORD: either an app name or "NOT_APP_COMMAND"

Examples:
"open potify" → spotify
"opens browser" → browser
"what's 9 plus 10?" → NOT_APP_COMMAND
", what time is it?" → NOT_APP_COMMAND
"how are you" → NOT_APP_COMMAND

Response:"""

            response = self.ollama.chat(
                model=self.llm_model,
                messages=[{"role": "user", "content": prompt}]
            )
            
            result = response['message']['content'].strip().lower()
            
            if self.debug_mode:
                print(f"🐛 DEBUG - LLM interpreted '{text}' as '{result}'")
            
            # Only return if it's a valid app name
            if result in self.app_paths:
                return ("open_app", result)
            
            # Explicitly NOT an app command
            return None
            
        except Exception as e:
            if self.debug_mode:
                print(f"🐛 DEBUG - LLM interpretation error: {e}")
            return None
    def is_command(self, text):
        """Enhanced command detection with LLM fallback"""
        text_lower = text.lower().strip()
        
        # Skip empty or very short inputs
        if len(text_lower) < 2:
            return None
        
        # Try LLM interpretation first for app commands
        llm_result = self.interpret_command_with_llm(text_lower)
        if llm_result:
            return llm_result
        
        # Traditional regex patterns as fallback
        open_patterns = [
            r"open\s+(?:the\s+)?(?:my\s+)?(\w+(?:\s+\w+)?)",
            r"launch\s+(?:the\s+)?(?:my\s+)?(\w+(?:\s+\w+)?)",
            r"start\s+(?:the\s+)?(?:my\s+)?(\w+(?:\s+\w+)?)",
            r"run\s+(?:the\s+)?(?:my\s+)?(\w+(?:\s+\w+)?)",
            r"show\s+(?:me\s+)?(?:the\s+)?(\w+(?:\s+\w+)?)",
        ]
        
        for pattern in open_patterns:
            match = re.search(pattern, text_lower)
            if match:
                app_name = match.group(1).strip()
                if self.debug_mode:
                    print(f"🐛 DEBUG - Command: open '{app_name}'")
                return ("open_app", app_name)
        
        # Voice change
        if "voice" in text_lower and ("change" in text_lower or "switch" in text_lower or "set" in text_lower):
            voice_match = re.search(r"(?:to\s+)?([a-z_]+)(?:\s+voice)?", text_lower)
            if voice_match:
                return ("change_voice", voice_match.group(1))
        
        # Clear history
        if any(phrase in text_lower for phrase in ["clear history", "reset", "clear conversation"]):
            return ("clear_history", None)
        
        # List commands
        if "list" in text_lower or "show" in text_lower:
            if "app" in text_lower:
                return ("list_apps", None)
            if "voice" in text_lower:
                return ("list_voices", None)
        
        return None
    
    def execute_command(self, command_type, command_data):
        """Execute commands"""
        if command_type == "open_app":
            if command_data in self.app_paths:
                try:
                    app_path = self.app_paths[command_data]
                    
                    if platform.system() == "Windows":
                        if app_path.startswith("ms-"):
                            os.system(f'start {app_path}')
                        elif app_path.endswith('.exe') or app_path.lower().endswith('.exe"'):
                            subprocess.Popen([app_path], shell=False)
                        else:
                            import shlex
                            subprocess.Popen(shlex.split(app_path))
                    
                    print(f"✅ Opened {command_data}")
                    self.speak(f"Opening {command_data}")
                    return True
                except Exception as e:
                    print(f"❌ Error: {e}")
                    return False
            else:
                print(f"⚠️  App '{command_data}' not found")
                available = ', '.join(list(self.app_paths.keys())[:5])
                print(f"Available: {available}...")
                return False
        
        elif command_type == "change_voice":
            voices = ["af", "af_bella", "af_sarah", "am_adam", "am_michael", 
                     "bf_emma", "bf_isabella", "bm_george", "bm_lewis"]
            if command_data in voices:
                self.tts_voice = command_data
                print(f"✅ Voice: {command_data}")
                self.speak(f"Voice changed to {command_data}")
            else:
                print(f"⚠️  Voice not found")
            return True
        
        elif command_type == "clear_history":
            self.conversation_history = []
            print("✅ History cleared")
            return True
        
        elif command_type == "list_apps":
            print("\n📱 Available Apps:")
            for app in sorted(self.app_paths.keys()):
                print(f"  • {app}")
            return True
        
        elif command_type == "list_voices":
            print("\n🎤 Available Voices:")
            print("  • af, af_bella, af_sarah (Female)")
            print("  • am_adam, am_michael (Male)")
            return True
        
        return False
    
    def think(self, text):
        """Process with LLM - interruptible"""
        try:
            self.conversation_history.append({"role": "user", "content": text})
            
            # Start LLM processing in a thread
            response_container = {"response": None, "error": None}
            
            def llm_task():
                try:
                    response = self.ollama.chat(
                        model=self.llm_model,
                        messages=[
                            {"role": "system", "content": "You are a helpful voice assistant. Provide brief, direct answers in 1-2 sentences. Be concise."},
                            *self.conversation_history[-6:]
                        ]
                    )
                    response_container["response"] = response['message']['content'].strip()
                except Exception as e:
                    response_container["error"] = str(e)
            
            # Start LLM in background
            llm_thread = threading.Thread(target=llm_task, daemon=True)
            llm_thread.start()
            
            # Listen for interruption while LLM is thinking
            print("💭 Thinking... (say wake word to interrupt)")
            
            check_interval = 0.5  # Check every 500ms
            max_wait = 30  # Max 30 seconds for LLM response
            elapsed = 0
            
            while llm_thread.is_alive() and elapsed < max_wait:
                # Quick listen for wake word
                interrupt_text = self.listen_optimized(duration=check_interval, wait_for_speech=True)
                
                if interrupt_text:
                    has_wake, _ = self.extract_command_from_wake_phrase(interrupt_text)
                    if has_wake:
                        print("⚠️  Interrupted! Listening for new command...")
                        return "INTERRUPTED"
                
                time.sleep(check_interval)
                elapsed += check_interval
            
            # Get result
            llm_thread.join(timeout=1)
            
            if response_container["error"]:
                print(f"❌ LLM Error: {response_container['error']}")
                return None
            
            if response_container["response"]:
                reply = response_container["response"]
                self.conversation_history.append({"role": "assistant", "content": reply})
                return reply
            
            return None
            
        except Exception as e:
            print(f"❌ LLM Error: {e}")
            return None
    
    def speak(self, text):
        """TTS with validation"""
        if not text or len(text.strip()) < 2:
            return
        
        try:
            samples, sample_rate = self.tts.create(text, self.tts_voice)
            sd.play(samples, sample_rate)
            sd.wait()
        except Exception as e:
            print(f"❌ TTS Error: {e}")


def main():
    """Main loop with optimized flow"""
    import sys
    debug_mode = "--debug" in sys.argv or "-d" in sys.argv

    try:
        assistant = OptimizedAssistant(
            stt_model="tiny.en",
            tts_voice="af_sarah",
            llm_model="llama3.2:1b",
            wake_word="clanker",
            debug_mode=debug_mode
        )
    except Exception as e:
        print(f"\n❌ Initialization failed: {e}")
        return

    print("\n" + "="*60)
    print("🎤 OPTIMIZED AI Assistant")
    print("="*60)
    print(f"Wake word: '{assistant.wake_word}' + your command")
    print("Example: 'clanker open browser'")
    if debug_mode:
        print("🐛 DEBUG MODE: ON")
    print("Press Ctrl+C to exit")
    print("="*60 + "\n")

    # Main loop
    print("🎧 Listening for wake word...\n")

    while True:
        try:
            # Listen for wake word + command (optimized duration)
            text = assistant.listen_optimized(duration=4, wait_for_speech=True)

            if not text:
                continue

            # Extract wake word and command
            has_wake, command = assistant.extract_command_from_wake_phrase(text)

            if not has_wake:
                # No wake word detected, keep listening
                if assistant.debug_mode:
                    print(f"🐛 DEBUG - No wake word in: '{text}'")
                continue

            # Wake word detected!
            print(f"✓ Wake word detected!")

            # Check if we got a command
            if not command or len(command) < 2:
                print("⏳ Listening for command...")
                
                # Listen with shorter intervals, stop when speech is detected
                max_wait_time = 6  # Reduced from 8 seconds
                interval = 1.0  # Reduced from 1.5 seconds
                total_waited = 0
                command_text = None
                
                while total_waited < max_wait_time:
                    partial_text = assistant.listen_optimized(duration=interval, wait_for_speech=True)
                    if partial_text:
                        command_text = partial_text
                        break  # Got speech, stop waiting
                    total_waited += interval
                
                if command_text:
                    command = command_text
                else:
                    print("⚠️  No command heard\n")
                    print("🎧 Listening for wake word...\n")
                    continue

            print(f"📝 You: {command}")

            # Process command
            cmd_result = assistant.is_command(command)

            if cmd_result:
                # Execute command
                cmd_type, cmd_data = cmd_result
                assistant.execute_command(cmd_type, cmd_data)
            else:
                # Answer question
                response = assistant.think(command)
                if response == "INTERRUPTED":
                    # Don't print anything, just continue to wake word detection
                    continue
                elif response:
                    print(f"💭 Alex: {response}")
                    assistant.speak(response)

            print("\n🎧 Listening for wake word...\n")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            if debug_mode:
                import traceback
                traceback.print_exc()
            continue


if __name__ == "__main__":
    main()