"""
Example of value appraisal for LLM models.
"""

from llm_zk_sdk import ValueAppraiser, ModelValuation

# Initialize appraiser
print("Initializing value appraiser...")
appraiser = ValueAppraiser(base_model_value=1000.0)

# Update market factors
print("Setting market factors...")
appraiser.update_market_factors(
    demand=1.3,  # High demand
    supply=0.7,  # Low supply
    innovation=0.15  # Innovation bonus
)

# Appraise different models
models = [
    {
        "model_id": "gpt-small",
        "parameters": 124_000_000,
        "training_metrics": {
            "initial_loss": 3.0,
            "final_loss": 1.2,
            "loss_variance": 0.08,
            "data_quality": 0.85
        },
        "zk_proofs": 5,
        "network_metrics": {
            "inference_count": 10000,
            "model_shares": 50,
            "liquidity_provided": 75000.0
        }
    },
    {
        "model_id": "gpt-medium",
        "parameters": 350_000_000,
        "training_metrics": {
            "initial_loss": 2.8,
            "final_loss": 0.9,
            "loss_variance": 0.05,
            "data_quality": 0.92
        },
        "zk_proofs": 12,
        "network_metrics": {
            "inference_count": 25000,
            "model_shares": 100,
            "liquidity_provided": 150000.0
        }
    },
    {
        "model_id": "gpt-large",
        "parameters": 1_300_000_000,
        "training_metrics": {
            "initial_loss": 2.5,
            "final_loss": 0.7,
            "loss_variance": 0.03,
            "data_quality": 0.95
        },
        "zk_proofs": 20,
        "network_metrics": {
            "inference_count": 50000,
            "model_shares": 200,
            "liquidity_provided": 300000.0
        }
    }
]

# Appraise all models
print("\n" + "="*60)
print("Model Valuations")
print("="*60)

valuations = []
for model_data in models:
    valuation = appraiser.appraise_model(**model_data)
    valuations.append(valuation)
    
    print(f"\nModel: {valuation.model_id}")
    print(f"  Parameters: {valuation.parameters:,}")
    print(f"  Base Value: ${valuation.base_value:,.2f}")
    print(f"  Training Quality: {valuation.training_quality:.2%}")
    print(f"  ZK Proofs: {valuation.zk_proofs}")
    print(f"  Network Contribution: {valuation.network_contribution:.2%}")
    print(f"  Total Value: ${valuation.total_value:,.2f}")

# Get market summary
print("\n" + "="*60)
print("Market Summary")
print("="*60)
summary = appraiser.get_market_summary()
print(f"Total Models: {summary['model_count']}")
print(f"Total Market Value: ${summary['total_value']:,.2f}")
print(f"Average Model Value: ${summary['average_value']:,.2f}")
print(f"Demand Multiplier: {summary['market_factors']['demand_multiplier']:.2f}x")
print(f"Supply Multiplier: {summary['market_factors']['supply_multiplier']:.2f}x")
print(f"Innovation Bonus: {summary['market_factors']['innovation_bonus']:.2%}")

# Get top valuations
print("\n" + "="*60)
print("Top Valuations")
print("="*60)
top_valuations = appraiser.get_top_valuations(3)
for i, valuation in enumerate(top_valuations, 1):
    print(f"{i}. {valuation.model_id}: ${valuation.total_value:,.2f}")
