import os
import time
from src.core.preprocessing import preprocess_text

def preprocess_raw_data(raw_dir="data/raw_data", processed_dir="data/processed"):
    """
    Preprocess all text files in the raw_data directory and save the preprocessed
    data into the processed directory, preserving the folder structure.

    Args:
        raw_dir (str): Path to the raw data directory.
        processed_dir (str): Path to the processed data directory.
    """
    print(f"Starting preprocessing...\nRaw Data Directory: {raw_dir}\nProcessed Data Directory: {processed_dir}")

    # Collect all text files to process
    files_to_process = []
    for root, dirs, files in os.walk(raw_dir):
        for file in files:
            if file.endswith(".txt"):
                files_to_process.append(os.path.join(root, file))
    
    total_files = len(files_to_process)
    if total_files == 0:
        print("No files found to process.")
        return

    print(f"Total files to process: {total_files}")

    # Start processing files
    start_time = time.time()
    for idx, raw_file_path in enumerate(files_to_process):
        relative_path = os.path.relpath(raw_file_path, raw_dir)
        processed_file_path = os.path.join(processed_dir, relative_path)

        # Ensure the directory exists for the processed file
        os.makedirs(os.path.dirname(processed_file_path), exist_ok=True)

        print(f"Processing file {idx + 1}/{total_files}: {raw_file_path}")

        try:
            # Read and preprocess the raw data
            with open(raw_file_path, "r", encoding="utf-8") as f:
                raw_text = f.read()
            
            # Preprocess the text
            preprocessed_tokens = preprocess_text(raw_text)
            preprocessed_text = " ".join(preprocessed_tokens)

            # Save the preprocessed data
            with open(processed_file_path, "w", encoding="utf-8") as f:
                f.write(preprocessed_text)

            print(f"Processed: {raw_file_path} -> {processed_file_path}")

            # Estimate remaining time
            elapsed_time = time.time() - start_time
            avg_time_per_file = elapsed_time / (idx + 1)
            remaining_files = total_files - (idx + 1)
            estimated_time_remaining = avg_time_per_file * remaining_files
            print(f"Estimated time remaining: {estimated_time_remaining:.2f} seconds")

        except Exception as e:
            print(f"Error processing file {raw_file_path}: {e}")

    print("Preprocessing completed successfully.")

if __name__ == "__main__":
    preprocess_raw_data()
