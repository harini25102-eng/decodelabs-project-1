# Rule-Based AI Chatbot

A simple rule-based chatbot built in Python that uses `if`/`elif`/`else` control flow to respond to user input. It demonstrates core programming concepts — conditionals, loops, and string matching — as the foundation before moving on to probabilistic/ML-based approaches.

## How It Works

The chatbot runs in a continuous loop, reading user input, normalizing it (lowercasing and stripping whitespace), and matching it against a series of predefined rules. If no rule matches, it falls back to a generic response.

```
User Input → Normalize → Match Rule → Generate Response → Loop
```

## Features

- **Continuous conversation loop** — keeps running until the user exits
- **Input normalization** — handles different casing and extra whitespace
- **Exit commands** — type `exit` or `quit` to end the conversation
- **Empty input handling** — prompts the user if they submit nothing
- **Greetings & farewells** — recognizes common hellos and goodbyes
- **Programming topics** — basic info on Python, JavaScript, and Java
- **Learning guidance** — tips for getting started with programming
- **Weather queries** — redirects to a weather site/app (no live data)
- **Small talk** — responds to "how are you," "what's your name," etc.
- **Help command** — lists what the bot can answer
- **Fallback response** — handles anything that doesn't match a known rule

## Example Conversation

```
Welcome to Rule-Based AI Chatbot!
Hello! I'm a rule-based chatbot. I can answer questions about programming, weather, and general topics.
Type 'exit' or 'quit' to end the conversation.

You: hello
Chatbot: Hello! How can I help you today?

You: what is python?
Chatbot: Python is a high-level, interpreted programming language known for its simplicity and readability. It's widely used in web development, data science, and automation.

You: exit
Chatbot: Thank you for chatting with me. Goodbye!
```

## Getting Started

### Prerequisites
- Python 3.x (no external libraries required)

### Running the Chatbot
```bash
python chatbot.py
```

Then just start typing. Type `exit` or `quit` at any time to end the conversation.

## Project Structure
```
.
├── rule_based_chatbot.py     # Main chatbot script
└── README.md      # Project documentation
```

## Key Concepts Demonstrated
- Control flow with `if`/`elif`/`else`
- `while True` loops with a `break` condition
- String methods: `.strip()`, `.lower()`
- Substring matching with the `in` operator
- Deterministic, rule-based decision-making (as opposed to ML-based responses)

## Limitations
- Responses are based on exact phrases or keyword matches, not true language understanding
- No memory of previous messages in the conversation
- No real-time data (e.g., actual weather)
- Rules are checked sequentially, so very similar phrasings may not all be caught

## Future Improvements
- Expand the rule set with more topics and keyword variations
- Move responses into a dictionary (`responses.get()`) for faster, cleaner lookups as the rule set grows
- Add a basic intent-matching layer to reduce reliance on exact substrings
- Give the bot a defined personality/name
- Integrate with a real weather API for live responses
