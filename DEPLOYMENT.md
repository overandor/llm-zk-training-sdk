# Deployment Guide

## Prerequisites

- Python 3.9+
- PyTorch or TensorFlow
- ZK proof system dependencies

## Local Development

```bash
pip install -r requirements.txt
python setup.py install
```

## Docker Deployment

```bash
docker build -t llm-zk-training-sdk .
docker run llm-zk-training-sdk
```

## Kubernetes

```bash
kubectl apply -f k8s/
```
