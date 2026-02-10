"""
Example Usage Scripts for Premium AI Assistant
Various scenarios and use cases
"""

from assistant import PremiumAssistant
import time

def example_basic_conversation():
    """Example 1: Basic conversation"""
    print("\n" + "="*60)
    print("Example 1: Basic Conversation")
    print("="*60)
    
    assistant = PremiumAssistant()
    
    # Text-based conversation (no microphone)
    questions = [
        "What is artificial intelligence?",
        "Tell me a fun fact about space",
        "How does photosynthesis work?"
    ]
    
    for question in questions:
        print(f"\n👤 User: {question}")
        response = assistant.think(question)
        assistant.speak(response, play_audio=False)  # Set to True to hear
        time.sleep(1)


def example_voice_comparison():
    """Example 2: Compare different voices"""
    print("\n" + "="*60)
    print("Example 2: Voice Comparison")
    print("="*60)
    
    assistant = PremiumAssistant()
    
    voices = {
        "af_sarah": "Professional American Female",
        "am_adam": "Friendly American Male",
        "bf_emma": "British Female",
        "bm_george": "British Male"
    }
    
    text = "Hello, this is how I sound with this voice setting."
    
    for voice, description in voices.items():
        print(f"\n🔊 Testing: {description} ({voice})")
        assistant.change_voice(voice)
        assistant.speak(text, output_file=f"voice_sample_{voice}.wav", play_audio=False)
        print(f"   Saved to: voice_sample_{voice}.wav")


def example_with_system_prompt():
    """Example 3: Custom personality with system prompt"""
    print("\n" + "="*60)
    print("Example 3: Custom Personality")
    print("="*60)
    
    assistant = PremiumAssistant()
    
    # Different personalities
    personalities = {
        "Pirate": "You are a friendly pirate AI. Speak like a pirate and end sentences with pirate phrases.",
        "Shakespeare": "You are an AI assistant who speaks in Shakespearean English. Be poetic and dramatic.",
        "Scientist": "You are a scientific AI assistant. Explain everything with scientific accuracy and technical terms."
    }
    
    question = "What is the weather like today?"
    
    for name, prompt in personalities.items():
        print(f"\n🎭 Personality: {name}")
        print(f"👤 Question: {question}")
        response = assistant.think(question, system_prompt=prompt)
        print(f"🤖 Response: {response}\n")
        assistant.speak(response, output_file=f"personality_{name.lower()}.wav", play_audio=False)


def example_file_operations():
    """Example 4: File operations and conversation history"""
    print("\n" + "="*60)
    print("Example 4: File Operations")
    print("="*60)
    
    assistant = PremiumAssistant()
    
    # Have a conversation
    conversation = [
        "Hello, who are you?",
        "What can you help me with?",
        "Tell me about Python programming"
    ]
    
    for message in conversation:
        print(f"\n👤 User: {message}")
        response = assistant.think(message)
        print(f"🤖 Assistant: {response}")
    
    # Save conversation
    assistant.save_conversation("example_conversation.json")
    print("\n💾 Conversation saved!")
    
    # Clear history
    assistant.clear_history()
    print("🗑️  History cleared")
    
    # Load it back
    assistant.load_conversation("example_conversation.json")
    print("📂 Conversation loaded back!")


def example_audio_processing():
    """Example 5: Process existing audio file"""
    print("\n" + "="*60)
    print("Example 5: Process Audio File")
    print("="*60)
    
    assistant = PremiumAssistant()
    
    print("\n⚠️  This example requires an audio file named 'test_audio.wav'")
    print("    You can record one using your voice recorder app")
    
    # If you have an audio file, uncomment below:
    # user_text, response_text, audio_file = assistant.process(
    #     audio_file="test_audio.wav",
    #     play_response=True
    # )
    # print(f"\n📝 Transcribed: {user_text}")
    # print(f"💭 Response: {response_text}")


def example_different_models():
    """Example 6: Try different model configurations"""
    print("\n" + "="*60)
    print("Example 6: Different Model Configurations")
    print("="*60)
    
    configs = [
        {
            "name": "Ultra Fast (Tiny)",
            "stt_model": "tiny.en",
            "llm_model": "llama3.2:1b"
        },
        {
            "name": "Balanced (Base)",
            "stt_model": "base.en",
            "llm_model": "llama3.2:1b"
        }
        # Uncomment if you have the 3B model:
        # {
        #     "name": "High Quality (Base + 3B)",
        #     "stt_model": "base.en",
        #     "llm_model": "llama3.2:3b"
        # }
    ]
    
    question = "What is machine learning?"
    
    for config in configs:
        print(f"\n⚙️  Configuration: {config['name']}")
        print(f"   STT: {config['stt_model']}, LLM: {config['llm_model']}")
        
        assistant = PremiumAssistant(
            stt_model=config['stt_model'],
            llm_model=config['llm_model']
        )
        
        start_time = time.time()
        response = assistant.think(question)
        duration = time.time() - start_time
        
        print(f"   Response time: {duration:.2f}s")
        print(f"   Response: {response[:100]}...")


def example_context_conversation():
    """Example 7: Multi-turn conversation with context"""
    print("\n" + "="*60)
    print("Example 7: Context-Aware Conversation")
    print("="*60)
    
    assistant = PremiumAssistant()
    
    # Conversation with follow-up questions
    conversation = [
        "I'm planning a trip to Japan",
        "What should I pack?",
        "What about the weather?",
        "Any food recommendations?"
    ]
    
    for message in conversation:
        print(f"\n👤 User: {message}")
        response = assistant.think(message)
        print(f"🤖 Assistant: {response}")
        assistant.speak(response, output_file="temp_response.wav", play_audio=False)
        time.sleep(0.5)


def main_menu():
    """Interactive menu to run examples"""
    examples = {
        "1": ("Basic Conversation", example_basic_conversation),
        "2": ("Voice Comparison", example_voice_comparison),
        "3": ("Custom Personality", example_with_system_prompt),
        "4": ("File Operations", example_file_operations),
        "5": ("Audio Processing", example_audio_processing),
        "6": ("Different Models", example_different_models),
        "7": ("Context Conversation", example_context_conversation),
        "all": ("Run All Examples", None)
    }
    
    print("\n" + "="*60)
    print("Premium AI Assistant - Example Scripts")
    print("="*60)
    
    for key, (name, _) in examples.items():
        print(f"  {key}. {name}")
    
    print("\n  q. Quit")
    print("="*60)
    
    while True:
        choice = input("\nSelect an example (or 'q' to quit): ").strip().lower()
        
        if choice == 'q':
            print("👋 Goodbye!")
            break
        
        if choice == "all":
            for key, (name, func) in examples.items():
                if key != "all" and func:
                    print(f"\n{'='*60}")
                    print(f"Running: {name}")
                    print('='*60)
                    func()
                    time.sleep(2)
            print("\n✅ All examples completed!")
            break
        
        if choice in examples and examples[choice][1]:
            examples[choice][1]()
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()
