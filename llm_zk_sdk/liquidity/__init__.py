"""
Liquidity Module
Liquidity aggregation and generation for LLM model value.
"""

from typing import Dict, List, Optional
from datetime import datetime
import hashlib
import json
import secrets


class LiquidityPool:
    """Liquidity pool for model value."""
    
    def __init__(
        self,
        pool_id: str,
        model_id: str,
        initial_liquidity: float = 0.0
    ):
        """
        Initialize liquidity pool.
        
        Args:
            pool_id: Unique pool identifier
            model_id: Model identifier
            initial_liquidity: Initial liquidity amount
        """
        self.pool_id = pool_id
        self.model_id = model_id
        self.liquidity = initial_liquidity
        self.providers = {}
        self.total_shares = 0.0
        self.share_price = 1.0
        self.created_at = datetime.now()
        self.transaction_history = []
    
    def add_liquidity(self, provider_id: str, amount: float) -> Dict:
        """
        Add liquidity to pool.
        
        Args:
            provider_id: Provider identifier
            amount: Amount to add
            
        Returns:
            Transaction details
        """
        if amount <= 0:
            return {"success": False, "error": "Invalid amount"}
        
        shares = amount / self.share_price
        
        if provider_id not in self.providers:
            self.providers[provider_id] = 0.0
        
        self.providers[provider_id] += shares
        self.liquidity += amount
        self.total_shares += shares
        
        transaction = {
            "type": "add_liquidity",
            "provider_id": provider_id,
            "amount": amount,
            "shares": shares,
            "share_price": self.share_price,
            "timestamp": datetime.now().isoformat()
        }
        
        self.transaction_history.append(transaction)
        return {"success": True, "transaction": transaction}
    
    def remove_liquidity(self, provider_id: str, shares: float) -> Dict:
        """
        Remove liquidity from pool.
        
        Args:
            provider_id: Provider identifier
            shares: Number of shares to remove
            
        Returns:
            Transaction details
        """
        if provider_id not in self.providers:
            return {"success": False, "error": "Provider not found"}
        
        if self.providers[provider_id] < shares:
            return {"success": False, "error": "Insufficient shares"}
        
        amount = shares * self.share_price
        
        if amount > self.liquidity:
            return {"success": False, "error": "Insufficient pool liquidity"}
        
        self.providers[provider_id] -= shares
        self.liquidity -= amount
        self.total_shares -= shares
        
        transaction = {
            "type": "remove_liquidity",
            "provider_id": provider_id,
            "amount": amount,
            "shares": shares,
            "share_price": self.share_price,
            "timestamp": datetime.now().isoformat()
        }
        
        self.transaction_history.append(transaction)
        return {"success": True, "transaction": transaction}
    
    def update_share_price(self, new_price: float) -> bool:
        """
        Update share price based on model value.
        
        Args:
            new_price: New share price
            
        Returns:
            True if update successful
        """
        if new_price <= 0:
            return False
        
        self.share_price = new_price
        return True
    
    def get_pool_state(self) -> Dict:
        """Get current pool state."""
        return {
            "pool_id": self.pool_id,
            "model_id": self.model_id,
            "liquidity": self.liquidity,
            "total_shares": self.total_shares,
            "share_price": self.share_price,
            "provider_count": len(self.providers),
            "created_at": self.created_at.isoformat()
        }


class LiquidityAggregator:
    """Aggregates liquidity across multiple model pools."""
    
    def __init__(self, aggregator_id: str = "llm-liquidity-aggregator"):
        """
        Initialize liquidity aggregator.
        
        Args:
            aggregator_id: Unique aggregator identifier
        """
        self.aggregator_id = aggregator_id
        self.pools: Dict[str, LiquidityPool] = {}
        self.cross_pool_transfers = []
        self.aggregation_rules = {
            "min_liquidity_threshold": 1000.0,
            "max_pool_concentration": 0.3,
            "auto_rebalance": True
        }
    
    def create_pool(self, model_id: str, initial_liquidity: float = 0.0) -> LiquidityPool:
        """
        Create new liquidity pool.
        
        Args:
            model_id: Model identifier
            initial_liquidity: Initial liquidity
            
        Returns:
            Created LiquidityPool
        """
        pool_id = secrets.token_hex(16)
        pool = LiquidityPool(pool_id, model_id, initial_liquidity)
        self.pools[pool_id] = pool
        return pool
    
    def aggregate_liquidity(self) -> Dict:
        """
        Aggregate liquidity across all pools.
        
        Returns:
            Aggregation summary
        """
        total_liquidity = sum(pool.liquidity for pool in self.pools.values())
        total_shares = sum(pool.total_shares for pool in self.pools.values())
        
        pool_summary = {
            "total_pools": len(self.pools),
            "total_liquidity": total_liquidity,
            "total_shares": total_shares,
            "average_share_price": total_liquidity / total_shares if total_shares > 0 else 0,
            "pools": [pool.get_pool_state() for pool in self.pools.values()]
        }
        
        return pool_summary
    
    def rebalance_liquidity(self) -> Dict:
        """
        Rebalance liquidity across pools based on rules.
        
        Returns:
            Rebalancing details
        """
        if not self.aggregation_rules["auto_rebalance"]:
            return {"success": False, "error": "Auto-rebalance disabled"}
        
        total_liquidity = sum(pool.liquidity for pool in self.pools.values())
        max_concentration = self.aggregation_rules["max_pool_concentration"]
        max_allowed = total_liquidity * max_concentration
        
        transfers = []
        
        for pool in self.pools.values():
            if pool.liquidity > max_allowed:
                excess = pool.liquidity - max_allowed
                transfers.append({
                    "from_pool": pool.pool_id,
                    "amount": excess,
                    "action": "redistribute"
                })
        
        self.cross_pool_transfers.extend(transfers)
        return {"success": True, "transfers": transfers}
    
    def get_liquidity_by_model(self, model_id: str) -> float:
        """
        Get total liquidity for a specific model.
        
        Args:
            model_id: Model identifier
            
        Returns:
            Total liquidity
        """
        return sum(
            pool.liquidity for pool in self.pools.values()
            if pool.model_id == model_id
        )


class LiquidityGenerator:
    """Generates liquidity through various mechanisms."""
    
    def __init__(self, generator_id: str = "llm-liquidity-generator"):
        """
        Initialize liquidity generator.
        
        Args:
            generator_id: Unique generator identifier
        """
        self.generator_id = generator_id
        self.generation_strategies = {
            "inference_rewards": True,
            "training_contributions": True,
            "model_sharing": True,
            "staking_rewards": True
        }
        self.generated_liquidity = {}
        self.generation_history = []
    
    def generate_from_inference(
        self,
        model_id: str,
        inference_count: int,
        reward_per_inference: float = 0.01
    ) -> float:
        """
        Generate liquidity from inference requests.
        
        Args:
            model_id: Model identifier
            inference_count: Number of inferences
            reward_per_inference: Reward per inference
            
        Returns:
            Generated liquidity amount
        """
        if not self.generation_strategies["inference_rewards"]:
            return 0.0
        
        generated = inference_count * reward_per_inference
        
        if model_id not in self.generated_liquidity:
            self.generated_liquidity[model_id] = 0.0
        
        self.generated_liquidity[model_id] += generated
        
        self.generation_history.append({
            "strategy": "inference_rewards",
            "model_id": model_id,
            "amount": generated,
            "timestamp": datetime.now().isoformat()
        })
        
        return generated
    
    def generate_from_training(
        self,
        model_id: str,
        compute_contributed: float,
        reward_per_compute: float = 0.001
    ) -> float:
        """
        Generate liquidity from training contributions.
        
        Args:
            model_id: Model identifier
            compute_contributed: Compute contributed (in TFLOPS)
            reward_per_compute: Reward per unit compute
            
        Returns:
            Generated liquidity amount
        """
        if not self.generation_strategies["training_contributions"]:
            return 0.0
        
        generated = compute_contributed * reward_per_compute
        
        if model_id not in self.generated_liquidity:
            self.generated_liquidity[model_id] = 0.0
        
        self.generated_liquidity[model_id] += generated
        
        self.generation_history.append({
            "strategy": "training_contributions",
            "model_id": model_id,
            "amount": generated,
            "timestamp": datetime.now().isoformat()
        })
        
        return generated
    
    def generate_from_sharing(
        self,
        model_id: str,
        share_count: int,
        reward_per_share: float = 1.0
    ) -> float:
        """
        Generate liquidity from model sharing.
        
        Args:
            model_id: Model identifier
            share_count: Number of shares
            reward_per_share: Reward per share
            
        Returns:
            Generated liquidity amount
        """
        if not self.generation_strategies["model_sharing"]:
            return 0.0
        
        generated = share_count * reward_per_share
        
        if model_id not in self.generated_liquidity:
            self.generated_liquidity[model_id] = 0.0
        
        self.generated_liquidity[model_id] += generated
        
        self.generation_history.append({
            "strategy": "model_sharing",
            "model_id": model_id,
            "amount": generated,
            "timestamp": datetime.now().isoformat()
        })
        
        return generated
    
    def get_generation_summary(self) -> Dict:
        """Get liquidity generation summary."""
        total_generated = sum(self.generated_liquidity.values())
        
        strategy_totals = {}
        for entry in self.generation_history:
            strategy = entry["strategy"]
            if strategy not in strategy_totals:
                strategy_totals[strategy] = 0.0
            strategy_totals[strategy] += entry["amount"]
        
        return {
            "total_generated": total_generated,
            "by_model": self.generated_liquidity,
            "by_strategy": strategy_totals,
            "total_generations": len(self.generation_history)
        }
    
    def enable_strategy(self, strategy: str) -> bool:
        """
        Enable a generation strategy.
        
        Args:
            strategy: Strategy name
            
        Returns:
            True if enabled
        """
        if strategy in self.generation_strategies:
            self.generation_strategies[strategy] = True
            return True
        return False
    
    def disable_strategy(self, strategy: str) -> bool:
        """
        Disable a generation strategy.
        
        Args:
            strategy: Strategy name
            
        Returns:
            True if disabled
        """
        if strategy in self.generation_strategies:
            self.generation_strategies[strategy] = False
            return True
        return False
