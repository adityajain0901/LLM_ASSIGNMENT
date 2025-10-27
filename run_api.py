# Import the tools we need: 'genai' is the Google API (the waiter)
# 'json' is the tool for writing our organized logbook
import google.generativeai as genai
import json

# --- 1. CONFIGURATION ---

# Paste your secret key here
API_KEY = "AIzaSyBr7uAkPMFXBQKwu-Ho2yzAvwxw_sxgNAw"

# Define the filenames we will use
INPUT_TEXT_FILE = "text.txt"      # The "order"
OUTPUT_JSON_FILE = "response.json"  # The "logbook"

# --- 2. MAIN SCRIPT ---

def main():
    print("🤖 Robot is starting...")

    # --- Setup the API ---
    # Give the "waiter" (genai) our "membership card" (API_KEY)
    try:
        genai.configure(api_key=API_KEY)
        # Choose the specific AI model (the "chef") we want
        model = genai.GenerativeModel('gemini-2.5-flash')
    except Exception as e:
        print(f"❌ Error setting up API. Is your API_KEY correct? \n{e}")
        return

    # --- Read the order from text.txt ---
    try:
        with open(INPUT_TEXT_FILE, 'r') as f:
            prompt = f.read()
        print(f"📄 Read order from {INPUT_TEXT_FILE}: '{prompt}'")
    except FileNotFoundError:
        print(f"❌ Error: Could not find {INPUT_TEXT_FILE}. Did you create it?")
        return
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return

    # --- Send the order to the API ---
    try:
        print("🧠 Sending prompt to the AI. Please wait...")
        # This is the line that actually calls the "waiter"
        response = model.generate_content(prompt)
        
        # Get the simple text answer from the AI's response
        response_text = response.text
        print("✅ Got response from AI!")
        
    except Exception as e:
        print(f"❌ Error talking to the AI: {e}")
        return

    # --- Save the results to response.json ---
    try:
        # We create a dictionary (a clean format) for our logbook
        output_data = {
            "prompt_we_sent": prompt,
            "response_from_ai": response_text
        }

        # Open the logbook file and "dump" our data into it
        # 'indent=4' makes it nicely formatted and readable
        with open(OUTPUT_JSON_FILE, 'w') as f:
            json.dump(output_data, f, indent=4)
            
        print(f"✅ Successfully saved log to {OUTPUT_JSON_FILE}")

    except Exception as e:
        print(f"❌ Error writing to JSON file: {e}")
        return

    print("🤖 Robot has finished the job.")

# This line tells Python to run the 'main' function
if __name__ == "__main__":
    main()