"""
Example of liquidity aggregation and generation.
"""

from llm_zk_sdk import LiquidityAggregator, LiquidityGenerator, LiquidityPool

# Create liquidity aggregator
print("Creating liquidity aggregator...")
aggregator = LiquidityAggregator(aggregator_id="llm-liquidity-hub")

# Create liquidity pools for different models
print("\nCreating liquidity pools...")
models = ["gpt-small", "gpt-medium", "gpt-large"]
pools = {}

for model_id in models:
    pool = aggregator.create_pool(
        model_id=model_id,
        initial_liquidity=10000.0
    )
    pools[model_id] = pool
    print(f"Created pool for {model_id}")

# Add liquidity from providers
print("\nAdding liquidity from providers...")
providers = ["alice", "bob", "charlie", "david"]

for provider_id in providers:
    for model_id, pool in pools.items():
        amount = 5000.0 if provider_id in ["alice", "bob"] else 2500.0
        result = pool.add_liquidity(provider_id, amount)
        if result["success"]:
            print(f"  {provider_id} added ${amount:,.2f} to {model_id}")

# Get aggregation summary
print("\n" + "="*60)
print("Liquidity Aggregation Summary")
print("="*60)
summary = aggregator.aggregate_liquidity()
print(f"Total Pools: {summary['total_pools']}")
print(f"Total Liquidity: ${summary['total_liquidity']:,.2f}")
print(f"Total Shares: {summary['total_shares']:,.2f}")
print(f"Average Share Price: ${summary['average_share_price']:.2f}")

# Create liquidity generator
print("\n" + "="*60)
print("Liquidity Generation")
print("="*60)
generator = LiquidityGenerator()

# Generate liquidity from inference
print("\nGenerating liquidity from inference...")
for model_id in models:
    inference_count = 1000 if model_id == "gpt-small" else 5000 if model_id == "gpt-medium" else 10000
    generated = generator.generate_from_inference(
        model_id=model_id,
        inference_count=inference_count,
        reward_per_inference=0.01
    )
    print(f"  {model_id}: ${generated:.2f} from {inference_count} inferences")

# Generate liquidity from training contributions
print("\nGenerating liquidity from training contributions...")
for model_id in models:
    compute = 100.0 if model_id == "gpt-small" else 250.0 if model_id == "gpt-medium" else 500.0
    generated = generator.generate_from_training(
        model_id=model_id,
        compute_contributed=compute,
        reward_per_compute=0.001
    )
    print(f"  {model_id}: ${generated:.2f} from {compute} TFLOPS")

# Generate liquidity from model sharing
print("\nGenerating liquidity from model sharing...")
for model_id in models:
    shares = 10 if model_id == "gpt-small" else 25 if model_id == "gpt-medium" else 50
    generated = generator.generate_from_sharing(
        model_id=model_id,
        share_count=shares,
        reward_per_share=1.0
    )
    print(f"  {model_id}: ${generated:.2f} from {shares} shares")

# Get generation summary
print("\n" + "="*60)
print("Liquidity Generation Summary")
print("="*60)
gen_summary = generator.get_generation_summary()
print(f"Total Generated: ${gen_summary['total_generated']:,.2f}")
print(f"Total Generations: {gen_summary['total_generations']}")

print("\nBy Strategy:")
for strategy, amount in gen_summary['by_strategy'].items():
    print(f"  {strategy}: ${amount:,.2f}")

print("\nBy Model:")
for model_id, amount in gen_summary['by_model'].items():
    print(f"  {model_id}: ${amount:,.2f}")

# Update share prices based on generated liquidity
print("\n" + "="*60)
print("Updating Share Prices")
print("="*60)
for model_id, pool in pools.items():
    generated_liquidity = gen_summary['by_model'].get(model_id, 0)
    new_liquidity = pool.liquidity + generated_liquidity
    new_price = new_liquidity / pool.total_shares if pool.total_shares > 0 else 1.0
    
    pool.update_share_price(new_price)
    print(f"{model_id}: ${pool.share_price:.2f} (was ${pool.share_price - (generated_liquidity / pool.total_shares):.2f})")

# Rebalance liquidity
print("\n" + "="*60)
print("Liquidity Rebalancing")
print("="*60)
rebalance_result = aggregator.rebalance_liquidity()
if rebalance_result["success"]:
    print(f"Rebalancing complete. {len(rebalance_result['transfers'])} transfers identified.")
    for transfer in rebalance_result["transfers"]:
        print(f"  {transfer['action']}: ${transfer['amount']:,.2f} from {transfer['from_pool'][:8]}...")
else:
    print(f"Rebalancing: {rebalance_result.get('error', 'Skipped')}")

# Final pool states
print("\n" + "="*60)
print("Final Pool States")
print("="*60)
for model_id, pool in pools.items():
    state = pool.get_pool_state()
    print(f"\n{model_id}:")
    print(f"  Liquidity: ${state['liquidity']:,.2f}")
    print(f"  Shares: {state['total_shares']:,.2f}")
    print(f"  Share Price: ${state['share_price']:.2f}")
    print(f"  Providers: {state['provider_count']}")
