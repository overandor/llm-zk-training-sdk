"""
Example of network architecture for distributed training.
"""

from llm_zk_sdk import NetworkArchitect, NodeManager

# Create network
print("Creating training network...")
architect = NetworkArchitect(network_id="distributed-llm-network")

# Add nodes to the network
print("Adding nodes to network...")
nodes = [
    architect.add_node(
        address="node1.training.net",
        compute_capacity=200.0,  # TFLOPS
        storage_capacity=2000.0,  # GB
        reputation=0.95
    ),
    architect.add_node(
        address="node2.training.net",
        compute_capacity=150.0,
        storage_capacity=1500.0,
        reputation=0.90
    ),
    architect.add_node(
        address="node3.training.net",
        compute_capacity=300.0,
        storage_capacity=3000.0,
        reputation=0.98
    ),
    architect.add_node(
        address="node4.training.net",
        compute_capacity=100.0,
        storage_capacity=1000.0,
        reputation=0.85
    ),
    architect.add_node(
        address="node5.training.net",
        compute_capacity=250.0,
        storage_capacity=2500.0,
        reputation=0.92
    )
]

print(f"Added {len(nodes)} nodes to network")

# Get network capacity
print("\n" + "="*60)
print("Network Capacity")
print("="*60)
capacity = architect.get_network_capacity()
print(f"Total Compute: {capacity['total_compute']:.1f} TFLOPS")
print(f"Total Storage: {capacity['total_storage']:.1f} GB")
print(f"Node Count: {capacity['node_count']}")
print(f"Average Reputation: {capacity['average_reputation']:.2%}")
print(f"Network Hash: {capacity['network_hash'][:16]}...")

# Select nodes for training task
print("\n" + "="*60)
print("Node Selection for Training Task")
print("="*60)
selected = architect.select_nodes_for_training(
    required_compute=500.0,
    required_storage=4000.0,
    min_reputation=0.9,
    max_nodes=3
)

print(f"Selected {len(selected)} nodes for training:")
for i, node in enumerate(selected, 1):
    print(f"  {i}. {node.node_id[:8]}... ({node.address})")
    print(f"     Compute: {node.compute_capacity} TFLOPS")
    print(f"     Storage: {node.storage_capacity} GB")
    print(f"     Reputation: {node.reputation:.2%}")

# Allocate model to nodes
print("\n" + "="*60)
print("Model Allocation")
print("="*60)
model_id = "gpt-distributed-v1"
for node in selected:
    success = architect.allocate_model_to_node(model_id, node.node_id)
    status = "✓" if success else "✗"
    print(f"{status} Allocated {model_id} to {node.node_id[:8]}...")

# Create node manager for task management
print("\n" + "="*60)
print("Task Management")
print("="*60)
manager = NodeManager(architect)

# Assign training task
task_result = manager.assign_training_task(
    task_id="training-task-001",
    model_id=model_id,
    required_compute=500.0,
    required_storage=4000.0
)

if task_result["success"]:
    task = task_result["task"]
    print(f"Task {task['task_id']} assigned successfully")
    print(f"Assigned to {len(task['assigned_nodes'])} nodes")
    print(f"Status: {task['status']}")
    
    # Simulate task completion
    print("\nSimulating task completion...")
    manager.complete_task(task_id="training-task-001", success=True)
    
    # Get task statistics
    stats = manager.get_task_statistics()
    print(f"\nTask Statistics:")
    print(f"  Total Tasks: {stats['total_tasks']}")
    print(f"  Successful Tasks: {stats['successful_tasks']}")
    print(f"  Success Rate: {stats['success_rate']:.2%}")
else:
    print(f"Task assignment failed: {task_result.get('error')}")

# Update node reputations
print("\n" + "="*60)
print("Reputation Updates")
print("="*60)
for node in selected:
    old_rep = node.reputation
    architect.update_node_reputation(node.node_id, 0.05)
    new_rep = architect.nodes[node.node_id].reputation
    print(f"{node.node_id[:8]}...: {old_rep:.2%} → {new_rep:.2%}")

# Final network state
print("\n" + "="*60)
print("Final Network State")
print("="*60)
final_capacity = architect.get_network_capacity()
print(f"Total Compute: {final_capacity['total_compute']:.1f} TFLOPS")
print(f"Total Storage: {final_capacity['total_storage']:.1f} GB")
print(f"Average Reputation: {final_capacity['average_reputation']:.2%}")
