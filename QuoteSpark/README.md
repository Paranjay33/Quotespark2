# QuoteSpark ✨ – AI Quote Recommendation Chatbot

## Introduction

QuoteSpark is a conversational AI chatbot built using the **Rasa framework** that provides inspirational and motivational quotes through natural language conversations.

The chatbot understands user queries using **Natural Language Understanding (NLU)** and responds with meaningful quotes selected randomly from a curated quote collection.

QuoteSpark can be accessed through a **web-based chat interface** that communicates with the Rasa backend using a **REST API**.

The goal of this project is to demonstrate the implementation of a **conversational recommendation system** using Rasa and a custom action server.

---

## Features

- Conversational chatbot built with **Rasa**
- Natural Language Understanding for intent detection
- Random quote recommendation using custom Python actions
- Multiple conversation intents:
  - Greeting
  - Quote requests
  - Motivation
  - Goodbye
- Interactive **web-based chatbot interface**
- REST API communication between frontend and backend
- Modular chatbot architecture

---

## Technologies Used

- Python
- Rasa Framework
- Rasa NLU
- HTML
- CSS
- JavaScript
- REST API

---

## Project Architecture

User Input  
↓  
Web Interface (`index.html`)  
↓  
REST API Request  
↓  
Rasa NLU (Intent Detection)  
↓  
Dialogue Manager (Stories)  
↓  
Custom Action (`action_give_quote`)  
↓  
Random Quote Response  
↓  
Displayed in Chat Interface  

---

## Project Structure

```
QuoteSpark
│
├── actions/                # Custom Python actions
│   └── actions.py
│
├── data/                   # NLU training data and conversation stories
│   ├── nlu.yml
│   └── stories.yml
│
├── tests/                  # Testing files
│
├── config.yml              # NLU pipeline configuration
├── domain.yml              # Intents, responses, and actions
├── endpoints.yml           # Action server configuration
├── index.html              # Web chatbot interface
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker deployment configuration
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Paranjay33/Quotespark2.git
cd Quotespark2
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Training the Chatbot

Train the Rasa model using:

```bash
rasa train
```

---

## Running the Chatbot

Start the **action server**:

```bash
rasa run actions
```

Run the chatbot:

```bash
rasa shell
```

---

## Running the Web Interface

Start the Rasa API server:

```bash
rasa run --enable-api
```

Open **index.html** in your browser to interact with the chatbot.

---

## Example Interaction

User:

```
hello
```

Bot:

```
Heyy!!! I am QuoteSpark ✨
```

User:

```
give me a quote
```

Bot:

```
Believe you can and you're halfway there.
```

---

## Future Improvements

Possible improvements for this project include:

- Adding **sentiment analysis** to detect user emotions
- Expanding the **quote dataset**
- Implementing **personalized quote recommendations**
- Deploying the chatbot on **cloud platforms**
- Creating a **mobile-friendly interface**

---

## Author

**Paranjay Singh Jamwal**  
B.Tech – Artificial Intelligence and Data Science  
Amrita Vishwa Vidyapeetham
