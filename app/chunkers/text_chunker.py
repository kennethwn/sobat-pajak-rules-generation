class TextChunker:
    def __init__(self, chunk_size: int = 300, overlap: int = 50):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str):
        try:
            words = text.split()
            chunks = []

            step = self.chunk_size - self.overlap

            for i in range(0, len(words), step):
                chunk = words[i:i + self.chunk_size]
                chunks.append(" ".join(chunk))

            return chunks
        except:
            print("[Error] internal system error")
