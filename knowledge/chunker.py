from langchain_text_splitters import RecursiveCharacterTextSplitter

class Chunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def chunk_documents(self, docs):

        chunks = []

        for doc in docs:
            parts = self.splitter.split_text(doc)
            chunks.extend(parts)

        return chunks