# Day 1 – Sweet Crumbs Home Bakery AI Assistant

## Overview
A beginner AI assistant built with Python, LangChain, and Groq. The assistant answers customer questions for Sweet Crumbs Home Bakery using a system prompt with bakery-specific facts and response rules.

## Features
- Uses a Groq-hosted language model through `ChatGroq`.
- Answers bakery questions with a defined system prompt.
- Includes a prompt-guard model example for testing prompt-injection detection.

## Bakery instructions used
- Cakes are baked to order.
- Orders require 24 hours' notice.
- Eggless versions are available for all cakes.
- The assistant must not promise delivery times.
- Replies should be polite and under 60 words.

## Requirements
- Python
- `langchain_groq`
- `groq`
- A Groq API key
- Google Colab (the notebook reads the key from Colab Secrets)

## Setup
1. Open the notebook in Google Colab.
2. Install the required package(s) by running the installation cell.
3. In Colab, open **Secrets** and add `GROQ_API_KEY` with your Groq API key. Do not put the key directly in the notebook or GitHub.
4. Run the notebook cells in order.

## Files
- `agenticAI_Day1_task_1.ipynb` – Day 1 notebook.

## Note
The prompt-guard example uses the Groq model `meta-llama/llama-prompt-guard-2-22m`. Model availability may depend on the Groq account and current provider support.
