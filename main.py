import os
from dotenv import load_dotenv
from src import load_pdf_content, get_summarize_chain, get_quiz_chain

# Load environment variables (API Key)
load_dotenv()

def main():
    # Configuration
    pdf_path = "data/Prompt Engineering.pdf"
    
    # 1. Validation
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY not found. Please check your .env file.")
        return

    print(f"--- STUDY ASSISTANT STARTED ---\nProcessing: {pdf_path}")

    try:
        # 2. Load PDF
        raw_text = load_pdf_content(pdf_path)
        print("✔ PDF Loaded successfully.")

        # 3. Summarize
        print("\n--- GENERATING SUMMARY ---")
        summarize_chain = get_summarize_chain()
        summary_response = summarize_chain.invoke({"text": raw_text})
        summary_text = summary_response.content
        print(summary_text)

        # 4. Generate Quiz
        print("\n--- GENERATING QUIZ ---")
        quiz_chain = get_quiz_chain()
        quiz_response = quiz_chain.invoke({"summary": summary_text})
        print(quiz_response.content)
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()