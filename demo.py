"""
Simple Demo Script for Premium AI Assistant
Quick test without interactive mode
"""

from assistant import PremiumAssistant

def demo():
    print("="*60)
    print("Premium AI Assistant - Demo")
    print("="*60)
    
    # Initialize assistant
    assistant = PremiumAssistant(
        stt_model="tiny.en",
        tts_voice="af_sarah",
        llm_model="llama3.2:1b"
    )
    
    # Demo 1: Text-based interaction (no microphone needed)
    print("\n--- Demo 1: Text-to-Speech Test ---")
    test_text = "Hello! I'm your premium AI assistant. I can help you with various tasks."
    print(f"Speaking: {test_text}")
    assistant.speak(test_text, output_file="demo_output.wav", play_audio=True)
    
    # Demo 2: Text input to LLM and voice response
    print("\n--- Demo 2: Question & Answer ---")
    question = "What is Python?"
    print(f"Question: {question}")
    
    response = assistant.think(question)
    print(f"Answer: {response}")
    
    assistant.speak(response, output_file="demo_answer.wav", play_audio=True)
    
    # Demo 3: Try different voices
    print("\n--- Demo 3: Voice Comparison ---")
    voices = ["af_sarah", "am_adam", "bf_emma"]
    test_phrase = "This is how I sound with this voice."
    
    for voice in voices:
        print(f"\nTesting voice: {voice}")
        assistant.change_voice(voice)
        assistant.speak(test_phrase, output_file=f"demo_{voice}.wav", play_audio=True)
    
    print("\n" + "="*60)
    print("Demo complete! Audio files saved:")
    print("  - demo_output.wav")
    print("  - demo_answer.wav")
    print("  - demo_af_sarah.wav, demo_am_adam.wav, demo_bf_emma.wav")
    print("="*60)

if __name__ == "__main__":
    demo()
