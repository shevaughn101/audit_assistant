import google.generativeai as genai
import os

# 1. Configuration - Use your Gemini API Key (Free Tier)
# In a real KPMG environment, you'd use Azure OpenAI or M365 Copilot keys
genai.configure(api_key="YOUR_GEMINI_API_KEY")

def ai_audit_tool(document_path, user_query):
    """
    Simulates an AI Adoption workflow by analyzing business documents
    to identify status quo challenges and opportunities.
    """
    
    # Initialize the model (Gemini 1.5 Flash is fast and free)
    model = genai.GenerativeModel('gemini-1.5-flash')

    # Read the 'Business Process' or 'Audit' document
    try:
        with open(document_path, 'r') as file:
            document_content = file.read()
    except FileNotFoundError:
        return "Error: Document not found. Please provide a valid path."

    # The System Prompt: This is where you show "Expertise"
    # We tell the AI to act as a KPMG JESS Adoption Specialist
    system_instruction = (
        "You are a KPMG JESS AI Adoption Specialist. Analyze the provided business "
        "document and identify opportunities to embed AI tools like M365 Copilot "
        "to improve efficiency. Challenge the status quo and provide a strategic "
        "summary for leadership."
    )

    full_prompt = f"{system_instruction}\n\nDocument Content:\n{document_content}\n\nUser Question: {user_query}"

    # Generate the response
    response = model.generate_content(full_prompt)
    
    return response.text

# --- Example Usage for your GitHub Demo ---
if __name__ == "__main__":
    # Create a dummy audit file if it doesn't exist for the demo
    sample_audit = "sample_audit.txt"
    with open(sample_audit, "w") as f:
        f.write("Manual Process Report: Currently, 5 staff members spend 20 hours a week "
                "manually cross-referencing tax receipts with bank statements in Excel. "
                "Errors are common due to manual data entry.")

    query = "How can we embed AI to automate this process and what is the strategic value?"
    
    print("🚀 AI Audit Assistant Analysis:\n")
    print(ai_audit_tool(sample_audit, query))
