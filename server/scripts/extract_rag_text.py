import pandas as pd
import os

# Define file paths
CSV_PATH = r"D:\AI_NAVIGATE_LAB\PROJECTS\Month-4\rainfall\datasets\rag_crop_dataset.csv"
OUTPUT_TXT_PATH = r"D:\AI_NAVIGATE_LAB\PROJECTS\Month-4\rainfall\datasets\rag_crop_documents.txt"

def extract_and_save_text():
    print(f"Loading dataset from:\n   {CSV_PATH}")
    
    # Check if the CSV exists
    if not os.path.exists(CSV_PATH):
        print(f"Error: Could not find the CSV file at {CSV_PATH}")
        return

    # Read the dataset
    df = pd.read_csv(CSV_PATH)

    # Check for the 'text' column
    if 'text' not in df.columns:
        print("Error: The 'text' column is missing from the dataset.")
        return

    # Extract all the text into a list, dropping any missing/empty values
    documents = df['text'].dropna().tolist()
    total_docs = len(documents)
    
    print(f"Successfully loaded {total_docs} RAG documents from the dataset.")
    print(f"Processing and writing to text file...")

    # Open the text file for writing (using utf-8 encoding to avoid symbol issues)
    with open(OUTPUT_TXT_PATH, 'w', encoding='utf-8') as f:
        for index, doc in enumerate(documents):
            # Write the raw document text
            f.write(str(doc).strip() + "\n")
            
            # Add a clear separator. This is extremely helpful for vector databases!
            # When you chunk this file later, you can split by "--------------------------------------------------"
            f.write("\n" + "-"*50 + "\n\n")

    print(f"Done! The clean text file is ready for your embedding/chunking pipeline.")
    print(f"Saved to: {OUTPUT_TXT_PATH}")
    
    # Show a small preview of the file size
    file_size_mb = os.path.getsize(OUTPUT_TXT_PATH) / (1024 * 1024)
    print(f"File size: {file_size_mb:.2f} MB")

if __name__ == "__main__":
    extract_and_save_text()
