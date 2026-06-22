🔍 Deep Research Agent

An AI-powered research assistant that autonomously researches any topic on the web and delivers a comprehensive, well-structured report directly to your email inbox.


✨ Features


🤖 Multi-agent architecture — Planner, Researcher, Writer, and Email agents work together
🌐 Autonomous web search — Searches and synthesizes information from multiple sources using Tavily
⚡ Fast LLM inference — Powered by Groq for rapid AI responses
📧 Email delivery — Sends polished research reports via SendGrid
📝 Structured reports — Outputs clean, organized markdown reports



🛠 Tech Stack

ToolPurposeGroqLLM inference (fast AI responses)TavilyAI-powered web searchSendGridEmail deliveryPythonCore language


🚀 Getting Started

Prerequisites


Python 3.11+
API keys for Groq, Tavily, and SendGrid


Installation

bash# Clone the repository
git clone https://github.com/vedikasiiingh/deep-research.git
cd deep-research

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r pyproject.toml

Configuration

Create a .env file in the root directory:

envTAVILY_API_KEY="your_tavily_api_key_here"
GROQ_API_KEY="your_groq_api_key_here"
SENDGRID_API_KEY="your_sendgrid_api_key_here"

Usage

bashpython deep_research.py

Enter a research topic when prompted and provide your email address — the agent will handle the rest and deliver a full report to your inbox.


🏗 Project Structure

deep_research/
├── deep_research.py       # Main entry point
├── research_manager.py    # Orchestrates the research workflow
├── planner_agent.py       # Breaks down research into subtasks
├── search_agent.py        # Performs web searches via Tavily
├── writer_agent.py        # Synthesizes findings into a report
├── email_agent.py         # Sends the report via SendGrid
├── config.py              # Configuration and constants
└── .env                   # API keys (not committed)


📄 License

MIT License — feel free to use and modify this project