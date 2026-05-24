"""
Appraisal Module
Value appraisal system for LLM models and training infrastructure.
"""

from typing import Dict, List, Optional
import numpy as np
from datetime import datetime
import hashlib


class ModelValuation:
    """Model valuation data structure."""
    
    def __init__(
        self,
        model_id: str,
        base_value: float,
        parameters: int,
        training_quality: float,
        zk_proofs: int,
        network_contribution: float = 0.0
    ):
        """
        Initialize model valuation.
        
        Args:
            model_id: Unique model identifier
            base_value: Base value of the model
            parameters: Number of model parameters
            training_quality: Quality score of training (0-1)
            zk_proofs: Number of ZK proofs generated
            network_contribution: Contribution to network value
        """
        self.model_id = model_id
        self.base_value = base_value
        self.parameters = parameters
        self.training_quality = training_quality
        self.zk_proofs = zk_proofs
        self.network_contribution = network_contribution
        self.valuation_timestamp = datetime.now()
        self.total_value = self._compute_total_value()
    
    def _compute_total_value(self) -> float:
        """Compute total value based on all factors."""
        # Value formula: base * (1 + quality) * (1 + proof_bonus) * (1 + network_bonus)
        quality_multiplier = 1 + (self.training_quality * 0.5)
        proof_bonus = min(self.zk_proofs * 0.1, 1.0)  # Max 100% bonus
        network_bonus = min(self.network_contribution * 0.3, 0.5)  # Max 50% bonus
        
        return self.base_value * quality_multiplier * (1 + proof_bonus) * (1 + network_bonus)
    
    def to_dict(self) -> Dict:
        """Convert valuation to dictionary."""
        return {
            "model_id": self.model_id,
            "base_value": self.base_value,
            "total_value": self.total_value,
            "parameters": self.parameters,
            "training_quality": self.training_quality,
            "zk_proofs": self.zk_proofs,
            "network_contribution": self.network_contribution,
            "valuation_timestamp": self.valuation_timestamp.isoformat()
        }


class ValueAppraiser:
    """Value appraiser for LLM models and infrastructure."""
    
    def __init__(self, base_model_value: float = 1000.0):
        """
        Initialize value appraiser.
        
        Args:
            base_model_value: Base value per million parameters
        """
        self.base_model_value = base_model_value
        self.valuations = []
        self.market_factors = {
            "demand_multiplier": 1.0,
            "supply_multiplier": 1.0,
            "innovation_bonus": 0.0
        }
    
    def appraise_model(
        self,
        model_id: str,
        parameters: int,
        training_metrics: Dict,
        zk_proofs: int,
        network_metrics: Optional[Dict] = None
    ) -> ModelValuation:
        """
        Appraise model value.
        
        Args:
            model_id: Unique model identifier
            parameters: Number of model parameters
            training_metrics: Training metrics dictionary
            zk_proofs: Number of ZK proofs generated
            network_metrics: Optional network contribution metrics
            
        Returns:
            ModelValuation instance
        """
        # Compute base value from parameters
        params_millions = parameters / 1_000_000
        base_value = self.base_model_value * params_millions
        
        # Compute training quality from metrics
        training_quality = self._compute_training_quality(training_metrics)
        
        # Compute network contribution
        network_contribution = self._compute_network_contribution(network_metrics or {})
        
        # Apply market factors
        base_value *= self.market_factors["demand_multiplier"]
        base_value *= self.market_factors["supply_multiplier"]
        base_value *= (1 + self.market_factors["innovation_bonus"])
        
        valuation = ModelValuation(
            model_id=model_id,
            base_value=base_value,
            parameters=parameters,
            training_quality=training_quality,
            zk_proofs=zk_proofs,
            network_contribution=network_contribution
        )
        
        self.valuations.append(valuation)
        return valuation
    
    def _compute_training_quality(self, metrics: Dict) -> float:
        """Compute training quality score from metrics."""
        # Quality based on loss reduction, stability, and data quality
        initial_loss = metrics.get("initial_loss", 10.0)
        final_loss = metrics.get("final_loss", 1.0)
        loss_reduction = (initial_loss - final_loss) / initial_loss if initial_loss > 0 else 0
        
        # Stability based on loss variance
        loss_variance = metrics.get("loss_variance", 0.1)
        stability = max(0, 1 - loss_variance)
        
        # Data quality based on data hash uniqueness
        data_quality = metrics.get("data_quality", 0.8)
        
        # Combined quality score
        quality = (loss_reduction * 0.4) + (stability * 0.3) + (data_quality * 0.3)
        return min(max(quality, 0), 1)
    
    def _compute_network_contribution(self, metrics: Dict) -> float:
        """Compute network contribution score."""
        # Contribution based on inference requests, model sharing, and liquidity provided
        inference_count = metrics.get("inference_count", 0)
        model_shares = metrics.get("model_shares", 0)
        liquidity_provided = metrics.get("liquidity_provided", 0.0)
        
        # Normalize and combine
        inference_score = min(inference_count / 10000, 1.0) * 0.4
        share_score = min(model_shares / 100, 1.0) * 0.3
        liquidity_score = min(liquidity_provided / 100000, 1.0) * 0.3
        
        return inference_score + share_score + liquidity_score
    
    def update_market_factors(self, demand: float, supply: float, innovation: float = 0.0):
        """
        Update market factors.
        
        Args:
            demand: Demand multiplier (0.5-2.0)
            supply: Supply multiplier (0.5-2.0)
            innovation: Innovation bonus (0.0-0.5)
        """
        self.market_factors["demand_multiplier"] = max(0.5, min(2.0, demand))
        self.market_factors["supply_multiplier"] = max(0.5, min(2.0, supply))
        self.market_factors["innovation_bonus"] = max(0.0, min(0.5, innovation))
    
    def get_market_summary(self) -> Dict:
        """Get market valuation summary."""
        if not self.valuations:
            return {"total_value": 0, "average_value": 0, "model_count": 0}
        
        total_value = sum(v.total_value for v in self.valuations)
        return {
            "total_value": total_value,
            "average_value": total_value / len(self.valuations),
            "model_count": len(self.valuations),
            "market_factors": self.market_factors
        }
    
    def get_top_valuations(self, n: int = 10) -> List[ModelValuation]:
        """Get top n valuations."""
        return sorted(self.valuations, key=lambda v: v.total_value, reverse=True)[:n]
