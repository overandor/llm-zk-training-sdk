"""
LLM ZK Training SDK
A comprehensive SDK for LLM training with Zero-Knowledge proofs,
value appraisal, network architecture, and liquidity aggregation.
"""

from llm_zk_sdk.llm import LLMTrainer, LLMModel
from llm_zk_sdk.zk import ZKProver, ZKVerifier
from llm_zk_sdk.training import TrainingPipeline, TrainingData
from llm_zk_sdk.appraisal import ValueAppraiser, ModelValuation
from llm_zk_sdk.network import NetworkArchitect, NodeManager
from llm_zk_sdk.liquidity import LiquidityAggregator, LiquidityGenerator

__version__ = "0.1.0"
__all__ = [
    "LLMTrainer",
    "LLMModel",
    "ZKProver",
    "ZKVerifier",
    "TrainingPipeline",
    "TrainingData",
    "ValueAppraiser",
    "ModelValuation",
    "NetworkArchitect",
    "NodeManager",
    "LiquidityAggregator",
    "LiquidityGenerator",
]
