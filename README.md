# Agentic Travel Planner (Google ADK)

A simple agentic travel planner built using **Google ADK** and **Gemini on Vertex AI**.

This project demonstrates how to create an AI agent using ADK that can interactively plan trips based on user input using a conversational interface.

---

## 🚀 Project Overview

The Travel Planner agent can:
- Ask follow-up questions about travel preferences
- Suggest destinations, itineraries, and travel ideas
- Demonstrate memory across turns (session-based)
- Run using ADK CLI or ADK Web UI

This project was built as part of learning **Agentic AI fundamentals** using Google ADK.

---

## 🧠 Architecture

```text
User Input
   ↓
ADK Root Agent (Gemini)
   ↓
Conversational Responses
