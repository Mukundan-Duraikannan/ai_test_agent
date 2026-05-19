from knowledge.loader import KnowledgeLoader
from knowledge.chunker import Chunker
from knowledge.embeddings import EmbeddingEngine
from knowledge.vector_store import VectorStore
from knowledge.retriever import Retriever
from knowledge.domain_analyzer import DomainAnalyzer

from generation.grounded_journey_generator import (GroundedJourneyGenerator)
from generation.grounded_dataset_generator import (GroundedDatasetGenerator)
from generation.adversarial_generator import (AdversarialGenerator)
from generation.stress_generator import (StressTestGenerator)


def main():

    print("\nLoading KB...\n")

    loader = KnowledgeLoader()

    docs = loader.load("uploaded_kb")

    print(f"Loaded docs: {len(docs)}")

    if not docs:
        raise ValueError(
            "No documents found in uploaded_kb"
        )


    print("\nChunking...\n")

    chunker = Chunker()

    chunks = chunker.chunk_documents(docs)

    print(f"Generated chunks: {len(chunks)}")

    if not chunks:
        raise ValueError(
            "No chunks generated from KB"
        )


    print("\nAnalyzing Domain...\n")

    analyzer = DomainAnalyzer()

    domain_info = analyzer.analyze(chunks)

    print("\nDetected Domain Info:\n")
    print(domain_info)
    print("\nGenerating Embeddings...\n")

    embedder = EmbeddingEngine()

    embeddings = embedder.embed(chunks)
    print("\nBuilding Vector Store...\n")

    store = VectorStore()

    store.add(embeddings, chunks)

    store.save()

    print("\nVector Store Ready\n")

    retriever = Retriever(store)

    print("\nGenerating Grounded User Journeys...\n")

    journey_generator = GroundedJourneyGenerator(
        retriever
    )

    journeys = journey_generator.generate(
        domain_info["domain"]
    )

    print("\nGenerated Journeys:\n")

    for j in journeys:
        print(j)


    print("\nGenerating Grounded Golden Dataset...\n")

    dataset_generator = GroundedDatasetGenerator(
        retriever
    )

    dataset = dataset_generator.generate(
        domain_info["domain"]
    )

    print("\nGenerated Dataset:\n")

    for d in dataset:
        print(d)


    print("\nGenerating Robustness Tests...\n")

    adversarial = AdversarialGenerator()

    attacks = adversarial.generate(
        domain_info["domain"]
    )

    print("\nGenerated Robustness Tests:\n")

    for a in attacks:
        print(a)

    print("\nGenerating Session Stress Tests...\n")

    stress = StressTestGenerator()

    tests = stress.generate(
        domain_info["domain"]
    )

    print("\nGenerated Stress Tests:\n")

    for t in tests:
        print(t)

    print("\nPhase 2 Pipeline Completed Successfully.\n")

if __name__ == "__main__":
    main()