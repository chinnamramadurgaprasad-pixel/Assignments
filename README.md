# Multi-Agent Research Assistant

## Overview
A simple AI system using multiple agents connected via LangGraph.

## Features
- Planner Agent
- Research Agent
- MCP Tool (Mock Search)
- Django API
- Streamlit UI
- PostgreSQL storage

## Setup

### 1. Install dependencies
pip install -r requirements.txt

### 2. Run Django
python manage.py runserver

### 3. Run Streamlit
streamlit run ui/app.py

## Workflow
User → Planner → Research → Answer

## Example
Input: What is the capital of France?

Output:
Plan: Search for capital of France  
Research: Paris is the capital of France  
Answer: Paris  