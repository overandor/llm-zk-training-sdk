"""
Network Module
Network architecture for distributed LLM training and inference.
"""

from typing import Dict, List, Optional, Set
import hashlib
import json
from datetime import datetime
import secrets


class Node:
    """Network node representation."""
    
    def __init__(
        self,
        node_id: str,
        address: str,
        compute_capacity: float,
        storage_capacity: float,
        reputation: float = 1.0
    ):
        """
        Initialize network node.
        
        Args:
            node_id: Unique node identifier
            address: Network address
            compute_capacity: Compute capacity (in TFLOPS)
            storage_capacity: Storage capacity (in GB)
            reputation: Node reputation score (0-1)
        """
        self.node_id = node_id
        self.address = address
        self.compute_capacity = compute_capacity
        self.storage_capacity = storage_capacity
        self.reputation = reputation
        self.models_hosted = []
        self.last_active = datetime.now()
        self.total_compute_contributed = 0.0
    
    def to_dict(self) -> Dict:
        """Convert node to dictionary."""
        return {
            "node_id": self.node_id,
            "address": self.address,
            "compute_capacity": self.compute_capacity,
            "storage_capacity": self.storage_capacity,
            "reputation": self.reputation,
            "models_hosted": len(self.models_hosted),
            "last_active": self.last_active.isoformat(),
            "total_compute_contributed": self.total_compute_contributed
        }


class NetworkArchitect:
    """Network architect for distributed LLM infrastructure."""
    
    def __init__(self, network_id: str = "llm-zk-network"):
        """
        Initialize network architect.
        
        Args:
            network_id: Unique network identifier
        """
        self.network_id = network_id
        self.nodes: Dict[str, Node] = {}
        self.topology = {}
        self.model_allocations = {}
        self.network_hash = self._compute_network_hash()
    
    def _compute_network_hash(self) -> str:
        """Compute hash of network state."""
        network_state = {
            "nodes": [node.to_dict() for node in self.nodes.values()],
            "topology": self.topology,
            "model_allocations": self.model_allocations
        }
        return hashlib.sha256(json.dumps(network_state, sort_keys=True).encode()).hexdigest()
    
    def add_node(
        self,
        address: str,
        compute_capacity: float,
        storage_capacity: float,
        reputation: float = 1.0
    ) -> Node:
        """
        Add node to network.
        
        Args:
            address: Network address
            compute_capacity: Compute capacity
            storage_capacity: Storage capacity
            reputation: Node reputation
            
        Returns:
            Created Node instance
        """
        node_id = secrets.token_hex(16)
        node = Node(node_id, address, compute_capacity, storage_capacity, reputation)
        self.nodes[node_id] = node
        self.network_hash = self._compute_network_hash()
        return node
    
    def remove_node(self, node_id: str) -> bool:
        """
        Remove node from network.
        
        Args:
            node_id: Node identifier
            
        Returns:
            True if node was removed
        """
        if node_id in self.nodes:
            del self.nodes[node_id]
            self.network_hash = self._compute_network_hash()
            return True
        return False
    
    def allocate_model_to_node(self, model_id: str, node_id: str) -> bool:
        """
        Allocate model to node.
        
        Args:
            model_id: Model identifier
            node_id: Node identifier
            
        Returns:
            True if allocation successful
        """
        if node_id not in self.nodes:
            return False
        
        if model_id not in self.model_allocations:
            self.model_allocations[model_id] = []
        
        if node_id not in self.model_allocations[model_id]:
            self.model_allocations[model_id].append(node_id)
            self.nodes[node_id].models_hosted.append(model_id)
            self.network_hash = self._compute_network_hash()
            return True
        
        return False
    
    def get_network_capacity(self) -> Dict:
        """Get total network capacity."""
        total_compute = sum(node.compute_capacity for node in self.nodes.values())
        total_storage = sum(node.storage_capacity for node in self.nodes.values())
        avg_reputation = sum(node.reputation for node in self.nodes.values()) / len(self.nodes) if self.nodes else 0
        
        return {
            "total_compute": total_compute,
            "total_storage": total_storage,
            "node_count": len(self.nodes),
            "average_reputation": avg_reputation,
            "network_hash": self.network_hash
        }
    
    def select_nodes_for_training(
        self,
        required_compute: float,
        required_storage: float,
        min_reputation: float = 0.5,
        max_nodes: int = 5
    ) -> List[Node]:
        """
        Select optimal nodes for training task.
        
        Args:
            required_compute: Required compute capacity
            required_storage: Required storage capacity
            min_reputation: Minimum reputation threshold
            max_nodes: Maximum number of nodes to select
            
        Returns:
            List of selected nodes
        """
        eligible_nodes = [
            node for node in self.nodes.values()
            if node.compute_capacity >= required_compute / max_nodes
            and node.storage_capacity >= required_storage / max_nodes
            and node.reputation >= min_reputation
        ]
        
        # Sort by reputation and capacity
        eligible_nodes.sort(
            key=lambda n: (n.reputation, n.compute_capacity),
            reverse=True
        )
        
        return eligible_nodes[:max_nodes]
    
    def update_node_reputation(self, node_id: str, delta: float) -> bool:
        """
        Update node reputation.
        
        Args:
            node_id: Node identifier
            delta: Reputation change (-1 to 1)
            
        Returns:
            True if update successful
        """
        if node_id not in self.nodes:
            return False
        
        self.nodes[node_id].reputation = max(0, min(1, self.nodes[node_id].reputation + delta))
        self.network_hash = self._compute_network_hash()
        return True


class NodeManager:
    """Manager for node operations and monitoring."""
    
    def __init__(self, architect: NetworkArchitect):
        """
        Initialize node manager.
        
        Args:
            architect: NetworkArchitect instance
        """
        self.architect = architect
        self.active_tasks = {}
        self.task_history = []
    
    def assign_training_task(
        self,
        task_id: str,
        model_id: str,
        required_compute: float,
        required_storage: float
    ) -> Dict:
        """
        Assign training task to nodes.
        
        Args:
            task_id: Task identifier
            model_id: Model identifier
            required_compute: Required compute
            required_storage: Required storage
            
        Returns:
            Task assignment details
        """
        nodes = self.architect.select_nodes_for_training(
            required_compute,
            required_storage
        )
        
        if not nodes:
            return {"success": False, "error": "No eligible nodes"}
        
        # Allocate model to selected nodes
        for node in nodes:
            self.architect.allocate_model_to_node(model_id, node.node_id)
        
        task = {
            "task_id": task_id,
            "model_id": model_id,
            "assigned_nodes": [node.node_id for node in nodes],
            "status": "assigned",
            "created_at": datetime.now().isoformat()
        }
        
        self.active_tasks[task_id] = task
        return {"success": True, "task": task}
    
    def complete_task(self, task_id: str, success: bool) -> bool:
        """
        Mark task as complete and update node reputations.
        
        Args:
            task_id: Task identifier
            success: Whether task was successful
            
        Returns:
            True if task completed
        """
        if task_id not in self.active_tasks:
            return False
        
        task = self.active_tasks[task_id]
        task["status"] = "completed"
        task["success"] = success
        task["completed_at"] = datetime.now().isoformat()
        
        # Update node reputations
        reputation_delta = 0.1 if success else -0.05
        for node_id in task["assigned_nodes"]:
            self.architect.update_node_reputation(node_id, reputation_delta)
        
        self.task_history.append(task)
        del self.active_tasks[task_id]
        return True
    
    def get_task_statistics(self) -> Dict:
        """Get task statistics."""
        completed = [t for t in self.task_history if t["status"] == "completed"]
        successful = [t for t in completed if t.get("success", False)]
        
        return {
            "total_tasks": len(self.task_history),
            "active_tasks": len(self.active_tasks),
            "completed_tasks": len(completed),
            "successful_tasks": len(successful),
            "success_rate": len(successful) / len(completed) if completed else 0
        }
