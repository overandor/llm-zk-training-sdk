"""
Basic example of LLM training with ZK proofs.
"""

from llm_zk_sdk import LLMModel, TrainingPipeline, TrainingData, ZKProver

# Initialize model
print("Initializing LLM model...")
model = LLMModel(model_name="gpt2", device="cpu")

# Prepare training data
print("Preparing training data...")
training_texts = [
    "The quick brown fox jumps over the lazy dog.",
    "Machine learning is transforming the world.",
    "Zero-knowledge proofs enable privacy.",
    "Distributed networks scale compute resources.",
    "Liquidity pools enable value aggregation.",
] * 10  # Repeat for more data

training_data = TrainingData(texts=training_texts)

# Create training pipeline with ZK prover
print("Setting up training pipeline...")
prover = ZKProver(circuit_type="training_integrity")
pipeline = TrainingPipeline(model, prover)

# Train the model
print("Starting training...")
summary = pipeline.train(
    training_data=training_data,
    epochs=2,
    batch_size=4,
    learning_rate=1e-5
)

# Print results
print("\n" + "="*50)
print("Training Complete!")
print("="*50)
print(f"Epochs: {summary['epochs']}")
print(f"Total time: {summary['total_time']:.2f}s")
print(f"Total loss: {summary['total_loss']:.4f}")
print(f"Average loss: {summary['average_loss']:.4f}")
print(f"ZK proofs generated: {len(summary['checkpoints']) + 1}")
print(f"Initial model hash: {summary['initial_model_hash'][:16]}...")
print(f"Final model hash: {summary['final_model_hash'][:16]}...")

# Export proofs
proofs = pipeline.export_proofs()
print(f"\nExported {len(proofs)} ZK proofs")

# Generate text
print("\n" + "="*50)
print("Text Generation")
print("="*50)
prompt = "The future of AI is"
generated = model.generate(prompt, max_length=50)
print(f"Prompt: {prompt}")
print(f"Generated: {generated}")
