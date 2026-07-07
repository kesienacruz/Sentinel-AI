# 🛡️ Sentinel AI

An AI-powered behavioural threat detection system for intelligent cyber defence.

## Overview

Sentinel AI combines Machine Learning, Explainable AI, and Large Language Models to detect and explain suspicious cyber activities.

The system analyzes cybersecurity log data, predicts whether behaviour is normal or suspicious, assigns a risk level, and generates natural-language explanations to support cybersecurity analysts.

## Research Motivation

Modern cyber threats are becoming more stealthy and behaviour-based. Traditional security tools often depend on known attack signatures, which may fail to detect new or unknown threats.

Sentinel AI explores how AI can support behavioural threat detection by identifying abnormal patterns in network activity.

## Key Features

- Behaviour-based threat detection
- Machine learning classification
- Risk scoring
- Explainable AI
- LLM-powered threat explanation
- Streamlit dashboard
- CSV log analysis
- AI-generated security recommendations

## System Architecture

```text
Network Logs
    ↓
Data Preprocessing
    ↓
Machine Learning Model
    ↓
Threat Classification
    ↓
Risk Assessment
    ↓
Explainable AI Module
    ↓
Gemini / OpenAI LLM
    ↓
Natural Language Report
    ↓
Streamlit Dashboard
```

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Google Gemini API
- Python-dotenv
- Git
- GitHub

## Project Structure
```text
sentinel-ai/
│
├── app.py
├── train_model.py
├── explain.py
├── llm_explain.py
├── requirements.txt
├── README.md
│
├── data/
├── models/
├── reports/
├── notebooks/
├── images/
└── research/
```

## How to Run
1. Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/Sentinel-AI.git
cd Sentinel-AI
```
2. Create virtual environment
```bash
python -m venv venv
```
3. Activate virtual environment
```bash
venv\Scripts\activate
```
4. Install dependencies
```bash
pip install -r requirements.txt
```
5. Train the model
```bash
python train_model.py
```
6. Run the dashboard
```bash
streamlit run app.py
```

## Dataset
The first version uses sample cybersecurity log data.
Future versions will use public cybersecurity datasets such as:
- UNSW-NB15
- CICIDS2017
- CERT Insider Threat Dataset

## Machine Learning Model
The current version uses a Random Forest Classifier to classify network activity as either:
- Normal
- Attack

## LLM Explanation Engine
Sentinel AI uses an LLM explanation module to generate human-readable cybersecurity analysis.

The explanation includes:
- Why the activity may be suspicious
- Possible threat type
- Recommended security action

## Research Contributions
This project demonstrates the integration of:
- Artificial Intelligence
- Behavioural threat detection
- Machine learning
- Explainable AI
- Large Language Models
- Cybersecurity analytics

## Roadmap
Version 1
- CSV upload
- Random Forest model
- Risk scoring
- Streamlit dashboard
- LLM-powered explanations
- AI-generated recommendations
- Incident reporting

Version 2
- Real cybersecurity datasets
- Confusion matrix
- Model comparison
- Performance evaluation

Version 3
- Graph-based threat profiling
- Knowledge graph integration
- Vector database integration

Version 4
- Agentic AI response system
- Autonomous cyber defence assistant
- Multi-agent security operations platform

## Future Research Direction
Future work will focus on:

- Agentic AI for autonomous cyber defence
- Behavioural graph representation learning
- Vectorized knowledge integration
- Multi-hop stealthy threat profiling
- IoT network security
- LLM-powered security operations
- Graph neural networks for cyber threat detection

## Author
Kesiena Cruz Ohwota

Software Engineer | AI & Cybersecurity Research Enthusiast

LinkedIn: https://www.linkedin.com/in/kesiena-c-ohwota-ba715291




