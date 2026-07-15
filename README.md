# 🧑‍🍳 Smart-Recipe-Assistant

<div align="center">

# 🤖 AI Recipe Agent Powered by LangGraph & LLMs

An intelligent recipe assistant that generates personalized recipes, analyzes nutrition, handles user feedback, and improves suggestions through an AI-powered workflow.

Built using **LangGraph, LangChain, OpenAI GPT models, and Streamlit**, this project demonstrates the implementation of an AI Agent with state-based decision making.

<br>

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-AI%20Agent-orange)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT-black)

</div>

---

# 🌟 Overview

Smart Recipe Assistant is an AI-powered cooking companion that creates personalized recipes based on:

* Available ingredients
* Cuisine preferences
* Meal type
* Dietary restrictions
* Food preferences

The system uses **LangGraph as an AI workflow engine** to control the conversation flow and maintain application state.

---

# ✨ Features

## 🍲 Personalized Recipe Generation

Users can select:

* Cuisine type
* Meal category
* Food preference
* Available ingredients
* Dietary constraints

The AI generates a customized recipe according to user requirements.

---

## 🧠 AI Recipe Analysis

Each generated recipe is analyzed for:

* Nutritional information
* Calories
* Protein
* Carbohydrates
* Fats
* Age suitability
* Benefits and drawbacks

---

## 🔄 Feedback-Based Improvement

The assistant follows an iterative workflow:

```
Generate Recipe

        ↓

Analyze Recipe

        ↓

User Feedback

        ↓

Accept?

   Yes ↓        No

 Finish      Generate New Recipe
```

---

# 🏗️ Architecture

```
User Input

     ↓

LangGraph State Machine

     ↓

Recipe Generation Node

     ↓

Recipe Analysis Node

     ↓

Feedback Node

     ↓

Decision Making

     ↓

Final Recipe Output
```

---

# 🔗 LangGraph Workflow

The AI agent is divided into multiple nodes:

| Node            | Purpose                     |
| --------------- | --------------------------- |
| GetInput        | Captures user preferences   |
| SuggestRecipe   | Generates recipe using GPT  |
| AnalyzeRecipe   | Performs nutrition analysis |
| IngredientCheck | Displays recipe information |
| GetFeedback     | Collects user response      |
| End             | Shows final recommendations |

---

# 🧩 Core Components

## Recipe Generator

Responsible for:

* Creating recipes
* Understanding ingredients
* Following user constraints
* Generating cooking instructions

## Nutrition Analyzer

Provides:

* Nutritional breakdown
* Age suitability
* Recipe advantages/disadvantages

## Feedback Engine

Allows users to:

* Accept suggestions
* Request improvements
* Generate alternative recipes

---

# 🛠️ Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Application development   |
| Streamlit  | User interface            |
| LangGraph  | Agent workflow management |
| LangChain  | LLM integration           |
| OpenAI GPT | Recipe generation         |
| TypedDict  | State management          |

---

# 🚀 Installation

Clone repository:

```bash
git clone https://github.com/InshalZafar/Smart-Recipe-Assistant.git
```

Navigate:

```bash
cd Smart-Recipe-Assistant
```

Create environment:

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Setup

Create:

```
.env
```

Add:

```env
OPENAI_API_KEY=your_api_key_here
```

Never upload your real API key.

---

# ▶️ Run Application

Start Streamlit:

```bash
streamlit run recipe_generator.py
```

Open:

```
http://localhost:8501
```

---

# 📚 Learning Outcomes

This project demonstrates:

✅ AI Agent development
✅ LangGraph state machines
✅ LLM-powered applications
✅ Prompt engineering
✅ Feedback-driven workflows
✅ Streamlit AI interfaces

---

# 🔮 Future Improvements

* Add user profiles
* Save recipe history
* Add image generation for recipes
* Add calorie tracking
* Add voice interaction
* Deploy using Docker and cloud services

---

# 👨‍💻 Author

**Inshal Zafar**

AI / Machine Learning Engineer Enthusiast

---

⭐ If you like this project, consider giving it a star!
