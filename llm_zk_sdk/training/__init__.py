"""
Training Module
Orchestrates LLM training pipelines with ZK proof integration.
"""

from typing import Dict, List, Optional, Callable
import json
import time
from llm_zk_sdk.llm import LLMModel, LLMTrainer
from llm_zk_sdk.zk import ZKProver


class TrainingData:
    """Training data container with metadata."""
    
    def __init__(self, texts: List[str], labels: Optional[List] = None, metadata: Optional[Dict] = None):
        """
        Initialize training data.
        
        Args:
            texts: List of training texts
            labels: Optional labels for supervised learning
            metadata: Optional metadata dictionary
        """
        self.texts = texts
        self.labels = labels
        self.metadata = metadata or {}
        self.data_hash = self._compute_hash()
    
    def _compute_hash(self) -> str:
        """Compute hash of training data."""
        import hashlib
        data_str = json.dumps({"texts": self.texts, "labels": self.labels}, sort_keys=True)
        return hashlib.sha256(data_str.encode()).hexdigest()
    
    def get_batch(self, batch_size: int, start_idx: int = 0) -> Dict:
        """Get a batch of training data."""
        end_idx = min(start_idx + batch_size, len(self.texts))
        return {
            "texts": self.texts[start_idx:end_idx],
            "labels": self.labels[start_idx:end_idx] if self.labels else None,
            "batch_hash": self._compute_batch_hash(start_idx, end_idx)
        }
    
    def _compute_batch_hash(self, start: int, end: int) -> str:
        """Compute hash of a batch."""
        import hashlib
        batch_texts = self.texts[start:end]
        batch_labels = self.labels[start:end] if self.labels else []
        batch_str = json.dumps({"texts": batch_texts, "labels": batch_labels}, sort_keys=True)
        return hashlib.sha256(batch_str.encode()).hexdigest()


class TrainingPipeline:
    """Complete training pipeline with ZK proof generation."""
    
    def __init__(self, model: LLMModel, prover: Optional[ZKProver] = None):
        """
        Initialize training pipeline.
        
        Args:
            model: LLMModel to train
            prover: Optional ZKProver for proof generation
        """
        self.model = model
        self.trainer = LLMTrainer(model)
        self.prover = prover or ZKProver()
        self.pipeline_history = []
        self.checkpoints = []
    
    def train(
        self,
        training_data: TrainingData,
        epochs: int = 3,
        batch_size: int = 8,
        learning_rate: float = 1e-5,
        callback: Optional[Callable] = None
    ) -> Dict:
        """
        Execute training pipeline.
        
        Args:
            training_data: TrainingData instance
            epochs: Number of training epochs
            batch_size: Batch size for training
            learning_rate: Learning rate
            callback: Optional callback function for progress updates
            
        Returns:
            Training summary with ZK proofs
        """
        start_time = time.time()
        initial_model_hash = self.model._compute_model_hash()
        
        for epoch in range(epochs):
            epoch_loss = 0
            num_batches = (len(training_data.texts) + batch_size - 1) // batch_size
            
            for batch_idx in range(num_batches):
                batch = training_data.get_batch(batch_size, batch_idx * batch_size)
                
                # Prepare training data
                prepared = self.trainer.prepare_training_data(batch["texts"])
                
                # Train step
                metrics = self.trainer.train_step(prepared, learning_rate)
                epoch_loss += metrics["loss"]
                
                if callback:
                    callback(epoch, batch_idx, metrics)
            
            # Generate ZK proof for epoch
            epoch_proof = self.prover.generate_training_proof(
                self.trainer.training_metrics[-num_batches:],
                self.model._compute_model_hash()
            )
            
            self.checkpoints.append({
                "epoch": epoch,
                "loss": epoch_loss / num_batches,
                "proof": epoch_proof,
                "model_hash": self.model._compute_model_hash()
            })
        
        # Generate final training proof
        final_proof = self.prover.generate_training_proof(
            self.trainer.training_metrics,
            self.model._compute_model_hash()
        )
        
        training_summary = {
            "epochs": epochs,
            "total_time": time.time() - start_time,
            "initial_model_hash": initial_model_hash,
            "final_model_hash": self.model._compute_model_hash(),
            "total_loss": sum(m["loss"] for m in self.trainer.training_metrics),
            "average_loss": sum(m["loss"] for m in self.trainer.training_metrics) / len(self.trainer.training_metrics),
            "final_proof": final_proof,
            "checkpoints": self.checkpoints,
            "training_metrics": self.trainer.training_metrics
        }
        
        self.pipeline_history.append(training_summary)
        return training_summary
    
    def get_pipeline_summary(self) -> Dict:
        """Get summary of all training runs."""
        return {
            "total_runs": len(self.pipeline_history),
            "latest_run": self.pipeline_history[-1] if self.pipeline_history else None,
            "total_proofs": sum(len(run["checkpoints"]) + 1 for run in self.pipeline_history),
            "total_training_time": sum(run["total_time"] for run in self.pipeline_history)
        }
    
    def export_proofs(self) -> List[Dict]:
        """Export all generated ZK proofs."""
        proofs = []
        for run in self.pipeline_history:
            proofs.append(run["final_proof"])
            proofs.extend([cp["proof"] for cp in run["checkpoints"]])
        return proofs
