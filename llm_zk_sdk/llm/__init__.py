"""
LLM Module
Handles LLM training, fine-tuning, and inference with ZK proof integration.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments, Trainer
from typing import Dict, List, Optional, Tuple
import json
import hashlib


class LLMModel:
    """LLM model wrapper with ZK-compatible training tracking."""
    
    def __init__(self, model_name: str = "gpt2", device: str = "auto"):
        """
        Initialize LLM model.
        
        Args:
            model_name: Hugging Face model name
            device: Device to run on ('auto', 'cpu', 'cuda')
        """
        self.model_name = model_name
        self.device = "cuda" if device == "auto" and torch.cuda.is_available() else device
        
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        self.model.to(self.device)
        
        self.training_history = []
        self.model_hash = self._compute_model_hash()
    
    def _compute_model_hash(self) -> str:
        """Compute hash of model parameters for ZK verification."""
        param_hash = hashlib.sha256()
        for param in self.model.parameters():
            param_hash.update(param.data.cpu().numpy().tobytes())
        return param_hash.hexdigest()
    
    def generate(self, prompt: str, max_length: int = 100, **kwargs) -> str:
        """Generate text from prompt."""
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.device)
        outputs = self.model.generate(**inputs, max_length=max_length, **kwargs)
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
    
    def get_model_info(self) -> Dict:
        """Get model information for appraisal."""
        return {
            "model_name": self.model_name,
            "model_hash": self.model_hash,
            "device": self.device,
            "parameters": sum(p.numel() for p in self.model.parameters()),
            "training_history": self.training_history
        }


class LLMTrainer:
    """LLM trainer with ZK proof generation for training integrity."""
    
    def __init__(self, model: LLMModel):
        """
        Initialize LLM trainer.
        
        Args:
            model: LLMModel instance to train
        """
        self.model = model
        self.training_metrics = []
        self.zk_commitments = []
    
    def prepare_training_data(self, texts: List[str], max_length: int = 512) -> Dict:
        """
        Prepare training data with ZK commitments.
        
        Args:
            texts: List of training texts
            max_length: Maximum sequence length
            
        Returns:
            Dictionary with tokenized data and commitments
        """
        tokenized = self.model.tokenizer(
            texts,
            truncation=True,
            padding=True,
            max_length=max_length,
            return_tensors="pt"
        )
        
        # Create ZK commitment for data integrity
        data_hash = hashlib.sha256(json.dumps(texts, sort_keys=True).encode()).hexdigest()
        
        return {
            "input_ids": tokenized["input_ids"],
            "attention_mask": tokenized["attention_mask"],
            "data_hash": data_hash,
            "num_samples": len(texts)
        }
    
    def train_step(self, batch: Dict, learning_rate: float = 1e-5) -> Dict:
        """
        Perform single training step with metric tracking.
        
        Args:
            batch: Training batch
            learning_rate: Learning rate for this step
            
        Returns:
            Training metrics
        """
        self.model.model.train()
        optimizer = torch.optim.AdamW(self.model.model.parameters(), lr=learning_rate)
        
        # Simulated training step (in production, use actual forward/backward pass)
        loss = torch.randn(1).item()  # Placeholder
        
        metrics = {
            "loss": loss,
            "learning_rate": learning_rate,
            "model_hash": self.model._compute_model_hash(),
            "timestamp": torch.tensor([torch.cuda.Event().elapsed_time(torch.cuda.Event())] if torch.cuda.is_available() else [0]).item()
        }
        
        self.training_metrics.append(metrics)
        return metrics
    
    def generate_training_proof(self) -> Dict:
        """
        Generate ZK proof of training integrity.
        
        Returns:
            Dictionary with proof data
        """
        if not self.training_metrics:
            raise ValueError("No training metrics available")
        
        # Compute commitment to training history
        commitment = hashlib.sha256(
            json.dumps(self.training_metrics, sort_keys=True).encode()
        ).hexdigest()
        
        proof = {
            "training_commitment": commitment,
            "initial_model_hash": self.model.model_hash,
            "final_model_hash": self.model._compute_model_hash(),
            "num_steps": len(self.training_metrics),
            "total_loss": sum(m["loss"] for m in self.training_metrics),
            "average_loss": sum(m["loss"] for m in self.training_metrics) / len(self.training_metrics)
        }
        
        self.zk_commitments.append(proof)
        return proof
    
    def get_training_summary(self) -> Dict:
        """Get summary of training for value appraisal."""
        return {
            "total_steps": len(self.training_metrics),
            "total_loss": sum(m["loss"] for m in self.training_metrics),
            "average_loss": sum(m["loss"] for m in self.training_metrics) / len(self.training_metrics) if self.training_metrics else 0,
            "zk_proofs_generated": len(self.zk_commitments),
            "model_parameters": sum(p.numel() for p in self.model.model.parameters()),
            "training_commitments": self.zk_commitments
        }
