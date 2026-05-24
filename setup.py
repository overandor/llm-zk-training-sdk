from setuptools import setup, find_packages

setup(
    name="llm-zk-training-sdk",
    version="0.1.0",
    description="SDK for LLM ZK online training with value appraisal, network architecture, and liquidity aggregation",
    author="overandor",
    packages=find_packages(),
    install_requires=[
        "torch>=2.0.0",
        "transformers>=4.30.0",
        "circom2>=0.1.0",
        "snarkjs>=0.7.0",
        "web3>=6.0.0",
        "numpy>=1.24.0",
        "pandas>=2.0.0",
        "scikit-learn>=1.3.0",
        "requests>=2.31.0",
        "cryptography>=41.0.0",
    ],
    python_requires=">=3.9",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
