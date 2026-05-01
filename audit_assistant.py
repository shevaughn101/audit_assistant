import google.generativeai as genai
import os
import logging
from typing import Optional
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuration
API_KEY = os.getenv('GEMINI_API_KEY', 'YOUR_GEMINI_API_KEY')

def configure_api(api_key: str) -> bool:
    """
    Configure the Gemini API with the provided API key.
    
    Args:
        api_key: The Gemini API key
        
    Returns:
        True if configuration successful, False otherwise
    """
    try:
        genai.configure(api_key=api_key)
        logger.info("Gemini API configured successfully")
        return True
    except Exception as e:
        logger.error(f"Failed to configure API: {e}")
        return False

def read_document(document_path: str) -> Optional[str]:
    """
    Read a document from the given path.
    
    Args:
        document_path: Path to the document file
        
    Returns:
        Document content as string, or None if error
    """
    try:
        path = Path(document_path)
        if not path.exists():
            logger.error(f"Document not found: {document_path}")
            return None
        
        with open(path, 'r', encoding='utf-8') as file:
            content = file.read()
            logger.info(f"Successfully read document: {document_path}")
            return content
    except Exception as e:
        logger.error(f"Error reading document: {e}")
        return None

def ai_audit_tool(document_path: str, user_query: str, api_key: Optional[str] = None) -> str:
    """
    Simulates an AI Adoption workflow by analyzing business documents
    to identify status quo challenges and opportunities.
    
    Args:
        document_path: Path to the business document
        user_query: User's specific question about the document
        api_key: Optional API key (uses configured key if not provided)
        
    Returns:
        AI-generated analysis and recommendations
    """
    
    # Configure API if key provided
    if api_key:
        if not configure_api(api_key):
            return "Error: Failed to configure Gemini API. Please check your API key."
    
    # Read document
    document_content = read_document(document_path)
    if not document_content:
        return f"Error: Unable to read document from {document_path}"
    
    try:
        # Initialize the model (Gemini 1.5 Flash is fast and free)
        model = genai.GenerativeModel('gemini-1.5-flash')

        # The System Prompt: This is where you show "Expertise"
        # We tell the AI to act as a KPMG JESS Adoption Specialist
        system_instruction = (
            "You are a KPMG JESS AI Adoption Specialist. Analyze the provided business "
            "document and identify opportunities to embed AI tools like M365 Copilot "
            "to improve efficiency. Challenge the status quo and provide a strategic "
            "summary for leadership. Format your response with clear sections for "
            "Current State, Challenges, AI Opportunities, Implementation Roadmap, and "
            "Expected Business Impact."
        )

        full_prompt = f"{system_instruction}\n\nDocument Content:\n{document_content}\n\nUser Question: {user_query}"

        # Generate the response
        response = model.generate_content(full_prompt)
        logger.info("Successfully generated AI analysis")
        
        return response.text
        
    except Exception as e:
        logger.error(f"Error generating analysis: {e}")
        return f"Error: Failed to generate analysis. {str(e)}"

# --- Example Usage ---
if __name__ == "__main__":
    # Create a dummy audit file if it doesn't exist for the demo
    sample_audit = "sample_audit.txt"
    with open(sample_audit, "w") as f:
        f.write("Manual Process Report: Currently, 5 staff members spend 20 hours a week "
                "manually cross-referencing tax receipts with bank statements in Excel. "
                "Errors are common due to manual data entry.")

    # Configure API (set your actual key here or via GEMINI_API_KEY environment variable)
    if not configure_api(API_KEY):
        print("❌ Failed to configure API. Please set a valid GEMINI_API_KEY.")
        exit(1)
    
    query = "How can we embed AI to automate this process and what is the strategic value?"
    
    print("🚀 AI Audit Assistant Analysis:\n")
    print(ai_audit_tool(sample_audit, query))

