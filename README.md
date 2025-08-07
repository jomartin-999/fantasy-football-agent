
# 🏈 fantasy-football-agent

A local, open-source AI agent that scrapes live fantasy football player news, then summarizes the weekly outlook using state-of-the-art LLMs (like Mistral or GPT-OSS) — **all on your machine, no paid APIs required**.

---

## 🚀 Features

- **Scrapes live player news** from FantasyPros
- **Summarizes player outlook** using local LLMs (Mistral, GPT-OSS)
- **Benchmarks multiple models** (see how Mistral and GPT-OSS compare, side by side!)
- **Runs fully offline** (after model download)
- **Zero cost, privacy-friendly**

---

## 🛠️ Quick Start

### 1. Clone this repo

```bash
git clone https://github.com/your-username/fantasy-football-agent.git
cd fantasy-football-agent
````

### 2. Install [Ollama](https://ollama.com/download) (for macOS, Windows, or Linux)

* Download and install Ollama for your platform.

### 3. Pull the required models

```bash
ollama pull mistral
ollama pull llama3.1
```

### 4. Set up your Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 5. Run the agent

```bash
python main.py
```

* Enter a player name (e.g. `Tyreek Hill`)
* The agent will:

    * Fetch and save the latest blurbs
    * Generate and display **summaries from both Mistral and GPT-OSS:20B** side by side

---

## 🧪 Example Output

```
Enter a player name: Tyreek Hill

=== Mistral ===
Tyreek Hill is questionable for the preseason game...

=== GPT-OSS:20B ===
Tyreek Hill’s status for Week 1 is uncertain...
```

---

## 🗂️ Project Structure

```
fantasy-football-agent/
├── agents/
│   ├── scraper_agent.py      # Scrapes player blurbs
│   └── summarizer_agent.py   # Summarizes blurbs with LLMs
├── data/
│   └── player_blurbs.csv     # Saved news blurbs (auto-generated)
├── main.py                   # Entry point
├── requirements.txt
└── README.md
```

---

## 📦 Requirements

* Python 3.9+
* [Ollama](https://ollama.com/)
* (Models: `mistral`, `gpt-oss:20b` — see above for pull commands)

---

## 🧠 About the Models

* [Mistral](https://ollama.com/library/mistral): fast, strong summarizer, great for local/offline use
* [GPT-OSS:20B](https://ollama.com/library/gpt-oss): OpenAI’s new open-weight model, strong for reasoning and summarization

Try both and see which answers you like best!
