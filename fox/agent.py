from google.cloud import storage
from google.adk.agents.llm_agent import Agent
import PyPDF2
from io import BytesIO

# --- Tool: Read PDF directly from GCP ---
def read_worktips_from_gcp(bucket_name: str = "foxconn_will_db", blob_name: str = "worktips.pdf"):
    """
    Reads the PDF text from GCP bucket directly (no local file needed).
    """
    try:
        storage_client = storage.Client()
        bucket = storage_client.get_bucket(bucket_name)
        blob = bucket.blob(blob_name)
        pdf_bytes = blob.download_as_bytes()  # Download into memory

        text = ""
        reader = PyPDF2.PdfReader(BytesIO(pdf_bytes))
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

# --- Setup ADK Agent in RAG style ---
root_agent = Agent(
    model="gemini-2.0-flash-001",
    name="worktips_agent",
    tools=[read_worktips_from_gcp],
    instruction=(
        "You have access to the `worktips.pdf` document in the GCP bucket 'foxconn_will_db'. "
        "Use the tool `read_worktips_from_gcp` to retrieve the content. "
        "When a user asks a question that may be in the document, provide context from it directly "
        "instead of asking for the file name or bucket."
    ),
)

# Example usage:
# context = read_worktips_from_gcp()
# print(context[:500])  # print first 500 characters of context
