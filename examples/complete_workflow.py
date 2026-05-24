"""
Complete Workflow Example for LLM ZK Training SDK

This example demonstrates the full pipeline:
1. Train an LLM with ZK proofs
2. Appraise the model value
3. Deploy to a distributed network
4. Create and manage liquidity pools
"""

from llm_zk_sdk import (
    LLMModel, TrainingPipeline, TrainingData,
    ValueAppraiser, NetworkArchitect, NodeManager,
    LiquidityAggregator, LiquidityGenerator, ZKProver
)

def main():
    print("=" * 60)
    print("LLM ZK Training SDK - Complete Workflow")
    print("=" * 60)
    
    # Step 1: Initialize Model
    print("\n[Step 1] Initializing LLM Model...")
    model = LLMModel(model_name="gpt2")
    print(f"✓ Model loaded: {model.model_name}")
    print(f"  Parameters: {model.parameter_count:,}")
    
    # Step 2: Prepare Training Data
    print("\n[Step 2] Preparing Training Data...")
    training_texts = [
        "The quick brown fox jumps over the lazy dog.",
        "Machine learning is transforming the world.",
        "Blockchain technology enables decentralized systems.",
        "Artificial intelligence continues to advance rapidly.",
        "Zero-knowledge proofs provide privacy and verification.",
    ] * 100  # Repeat for more data
    
    training_data = TrainingData(texts=training_texts)
    print(f"✓ Training data prepared: {len(training_texts)} samples")
    
    # Step 3: Train with ZK Proofs
    print("\n[Step 3] Training Model with ZK Proofs...")
    prover = ZKProver()
    pipeline = TrainingPipeline(model, prover)
    
    summary = pipeline.train(
        training_data=training_data,
        epochs=3,
        batch_size=8,
        learning_rate=1e-5
    )
    
    print(f"✓ Training complete")
    print(f"  Epochs: {summary['epochs']}")
    print(f"  Final loss: {summary['final_loss']:.4f}")
    print(f"  ZK proofs generated: {len(summary['checkpoints'])}")
    
    # Step 4: Appraise Model Value
    print("\n[Step 4] Appraising Model Value...")
    appraiser = ValueAppraiser(base_model_value=1000.0)
    
    valuation = appraiser.appraise_model(
        model_id="my-model-001",
        parameters=model.parameter_count,
        training_metrics={
            "initial_loss": summary['initial_loss'],
            "final_loss": summary['final_loss'],
            "loss_variance": 0.05,
            "data_quality": 0.9
        },
        zk_proofs=len(summary['checkpoints']),
        network_metrics={
            "inference_count": 5000,
            "model_shares": 25,
            "liquidity_provided": 50000.0
        }
    )
    
    print(f"✓ Model valuation complete")
    print(f"  Base value: ${valuation.base_value:,.2f}")
    print(f"  Training bonus: ${valuation.training_bonus:,.2f}")
    print(f"  Network bonus: ${valuation.network_bonus:,.2f}")
    print(f"  Total value: ${valuation.total_value:,.2f}")
    
    # Step 5: Deploy to Network
    print("\n[Step 5] Deploying to Distributed Network...")
    architect = NetworkArchitect(network_id="my-training-network")
    
    # Add nodes
    node1 = architect.add_node(
        address="node1.example.com",
        compute_capacity=100.0,
        storage_capacity=1000.0,
        reputation=0.9
    )
    
    node2 = architect.add_node(
        address="node2.example.com",
        compute_capacity=150.0,
        storage_capacity=2000.0,
        reputation=0.95
    )
    
    print(f"✓ Added {len(architect.nodes)} nodes to network")
    
    # Select nodes for training
    selected = architect.select_nodes_for_training(
        required_compute=200.0,
        required_storage=1500.0,
        max_nodes=2
    )
    
    print(f"✓ Selected {len(selected)} nodes for deployment")
    for node in selected:
        print(f"  - {node.address}: {node.compute_capacity} TFLOPS")
    
    # Allocate model to node
    architect.allocate_model_to_node("my-model-001", selected[0].node_id)
    print(f"✓ Model allocated to node: {selected[0].address}")
    
    # Step 6: Create Liquidity Pool
    print("\n[Step 6] Creating Liquidity Pool...")
    aggregator = LiquidityAggregator()
    pool = aggregator.create_pool(
        model_id="my-model-001",
        initial_liquidity=valuation.total_value * 0.1
    )
    
    print(f"✓ Liquidity pool created")
    print(f"  Pool ID: {pool.pool_id}")
    print(f"  Initial liquidity: ${pool.total_liquidity:,.2f}")
    
    # Add liquidity from providers
    pool.add_liquidity(provider_id="user1", amount=5000.0)
    pool.add_liquidity(provider_id="user2", amount=3000.0)
    print(f"✓ Added liquidity from 2 providers")
    print(f"  Total liquidity: ${pool.total_liquidity:,.2f}")
    
    # Step 7: Generate Liquidity from Inference
    print("\n[Step 7] Generating Liquidity from Inference...")
    generator = LiquidityGenerator()
    
    generated = generator.generate_from_inference(
        model_id="my-model-001",
        inference_count=1000,
        reward_per_inference=0.01
    )
    
    print(f"✓ Generated ${generated:.2f} in liquidity from inference")
    
    # Step 8: Final Summary
    print("\n" + "=" * 60)
    print("Workflow Complete - Summary")
    print("=" * 60)
    print(f"Model ID: my-model-001")
    print(f"Parameters: {model.parameter_count:,}")
    print(f"Training Epochs: {summary['epochs']}")
    print(f"ZK Proofs: {len(summary['checkpoints'])}")
    print(f"Model Value: ${valuation.total_value:,.2f}")
    print(f"Network Nodes: {len(architect.nodes)}")
    print(f"Liquidity Pool: ${pool.total_liquidity:,.2f}")
    print("=" * 60)

if __name__ == "__main__":
    main()
