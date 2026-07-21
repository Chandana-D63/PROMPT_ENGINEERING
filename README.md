🚀 Prompt Engineering

A hands-on collection of Prompt Engineering examples, techniques, and AI-powered applications built using Large Language Models (LLMs).

This repository demonstrates how effective prompt engineering can be used to build intelligent applications such as AI interview assistants, email generators, recipe generators, and multi-model AI interactions. It serves as a practical learning resource for developers, students, and AI enthusiasts who want to master prompt engineering and generative AI.

📖 Table of Contents
About
Features
Project Structure
Project Modules
Technologies Used
Getting Started
Example Use Cases
Future Enhancements
Contributing
License
📌 About

Prompt Engineering is the practice of designing and refining prompts to guide Large Language Models (LLMs) toward producing accurate, relevant, and high-quality responses.

This repository contains practical implementations that showcase how prompts can be structured for different domains and real-world AI applications.

✨** Features**
🤖 Prompt Engineering examples
📝 AI-powered Email Generation
🍽️ Recipe & Cuisine Recommendation
🎯 Interview Preparation Assistant
🔄 Sequential Prompt Chaining
🌍 Multiple LLM Integration
📚 Easy-to-understand Python examples
🔒 Secure API key management using .env
🧩 Modular and beginner-friendly code

📂 **Project Structure**

PROMPT_ENGINEERING/
│
├── cuisine.py
├── Email_marketing.py
├── interview_helper.py
├── multiple_llms.py
├── sequential_chain_demo.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md

📁 Project Modules

🍽️ **Cuisine Generator** (cuisine.py)

Generate recipes and cuisine recommendations based on user preferences using prompt engineering.

Features

Recipe generation
Meal suggestions
Ingredient-based cooking
Cuisine recommendations

📧 **Email Marketing** (Email_marketing.py)

Generate professional marketing emails using AI.

Features

Promotional emails
Product launch emails
Cold outreach
Customer engagement
Personalized email content

🎤 **Interview Helper** (interview_helper.py)

An AI assistant for interview preparation.

Features

Technical interview questions
HR interview questions
Mock interview practice
Answer evaluation
Career guidance

🤖** Multiple LLMs** (multiple_llms.py)

Interact with multiple Large Language Models using the same prompt for comparison.

Features

Compare AI responses
Evaluate prompt quality
Experiment with different LLMs
Understand model behavior

🔄 Sequential Prompt Chain (sequential_chain_demo.py)

Demonstrates how multiple prompts can work together to solve complex tasks.
**Workflow**

User Prompt
      │
      ▼
Prompt 1
      │
      ▼
Generated Output
      │
      ▼
Prompt 2
      │
      ▼
Final Response

**🛠 Technologies Used**
Python 3.x
Prompt Engineering
Large Language Models (LLMs)
Google Gemini API
OpenAI API
Groq API

Environment Variables (.env)
🚀 Getting Started
1. Clone the Repository
git clone https://github.com/Chandana-D63/PROMPT_ENGINEERING.git
2. Navigate to the Project
cd PROMPT_ENGINEERING
3. Create a Virtual Environment
python -m venv .venv
4. Activate the Virtual Environment

Windows

.venv\Scripts\activate

Linux/macOS

source .venv/bin/activate
5. Install Dependencies
pip install -r requirements.txt
6. Create a .env File

Create a .env file in the project root and add your API keys:

OPENAI_API_KEY=your_openai_api_key
GOOGLE_API_KEY=your_google_api_key
GROQ_API_KEY=your_groq_api_key

Note: Never commit your .env file or API keys to GitHub.

💡 **Example Applications**
AI Recipe Generator
AI Email Marketing Assistant
AI Interview Preparation Assistant
Multi-LLM Comparison Tool
Sequential Prompt Chaining Demo
Prompt Engineering Learning Examples
📈 Future Enhancements
RAG (Retrieval-Augmented Generation)
AI Agents
Function Calling
Prompt Templates Library
Image Prompt Engineering
Voice Prompt Engineering
Streaming Responses
Web Interface (Streamlit/FastAPI)
Prompt Evaluation Dashboard

🤝 Contributing

Contributions are welcome!

You can contribute by:

Adding new prompt engineering examples
Improving documentation
Fixing bugs
Optimizing prompts
Supporting additional LLM providers
Fork the repository.
Create a new branch.
Commit your changes.
Open a Pull Request.
📄 License

This project is licensed under the MIT License.

👨‍💻 Author

Chandana D

AI & Generative AI Enthusiast | Full-Stack AI Developer | Prompt Engineering Learner

💻 Python Developer
🤖 Generative AI
🧠 Prompt Engineering
🌐 Full-Stack AI Applications
⭐ Support

If you found this repository helpful, please consider giving it a ⭐ Star on GitHub. It helps others discover the project and motivates future improvements.

"Great prompts lead to great AI. Prompt engineering is the bridge between human intent and intelligent AI responses."
