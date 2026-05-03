import os
from app.processors.pdf_processor import PDFProcessor
from app.cleaners.text_cleaner import TextCleaner
from app.chunkers.text_chunker import TextChunker


class PDFPipeline:
    def __init__(self, chunk_size=300, overlap=50):
        self.processor = PDFProcessor()
        self.cleaner = TextCleaner()
        self.chunker = TextChunker(chunk_size, overlap)
    
    def process_file(self, file_path: str):
        try:
            print(f"Processing: {file_path}")

            text = self.processor.extract_text(file_path)
            cleaned = self.cleaner.clean(text)
            chunks = self.chunker.chunk(cleaned)

            print(f"Total chunks: {len(chunks)}")

            self.save_chunks(file_path, chunks)

            return chunks
        except:
            print("[Error] internal system error")

    def save_chunks(self, file_path: str, chunks: list):
        try:
            os.makedirs("results", exist_ok=True)

            filename = os.path.basename(file_path).replace(".pdf", ".txt")
            output_path = os.path.join("results", filename)

            with open(output_path, "w", encoding="utf-8") as f:
                for i, chunk in enumerate(chunks, 1):
                    f.write(f"=== CHUNK {i} ===\n")
                    f.write(chunk + "\n\n")

            print(f"Saved to: {output_path}")
        except:
            print("[Error] internal system error")

    def process_directory(self, dir_path: str):
        try:
            results = {}
            for filename in os.listdir(dir_path):
                if filename.endswith(".pdf"):
                    path = os.path.join(dir_path, filename)
                    results[filename] = self.process_file(path)
            return results
        except:
            print("[Error] internal system error")
