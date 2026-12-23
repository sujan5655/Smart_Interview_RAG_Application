
from chunking import fixed_chunking, recursive_chunking

sample_text = """
Artificial Intelligence is transforming the world.

Machine Learning is a subset of Artificial Intelligence.
It enables computers to learn from data.

Deep Learning uses neural networks to solve complex problems.
"""

fixed_chunks = fixed_chunking(
    sample_text,
    chunk_size=100,
    overlap=20
)

recursive_chunks = recursive_chunking(
    sample_text,
    chunk_size=100
)

print("FIXED CHUNKING:")
for i, chunk in enumerate(fixed_chunks):
    print(f"Chunk {i + 1}: {chunk}")

print("\nRECURSIVE CHUNKING:")
for i, chunk in enumerate(recursive_chunks):
    print(f"Chunk {i + 1}: {chunk}")
