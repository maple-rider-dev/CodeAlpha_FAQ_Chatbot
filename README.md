# CodeAlpha_FAQ_Chatbot

An FAQ chatbot for an online store. I made it for **Task 2 (Chatbot for FAQs)** of my Artificial Intelligence internship at **CodeAlpha**.

You type a question like *"where is my order?"* and the bot finds the closest question in its FAQ list and replies with the answer. It also understands greetings like "hi", "ok" and "thanks", and it replies politely when it does not know something.

![Chatbot screenshot](screenshot.png)

> My name is **[Your Name]**. This is my first NLP project, so I wrote down everything I learned in this file.

---

## Table of contents

1. [What this project does](#what-this-project-does)
2. [Features](#features)
3. [How it works (simple explanation)](#how-it-works-simple-explanation)
4. [Tech stack](#tech-stack)
5. [Project structure](#project-structure)
6. [How to run it on Windows](#how-to-run-it-on-windows)
7. [Example questions](#example-questions)
8. [Testing and accuracy](#testing-and-accuracy)
9. [Problems I faced and how I solved them](#problems-i-faced-and-how-i-solved-them)
10. [Limitations](#limitations)
11. [Future improvements](#future-improvements)
12. [What I learned](#what-i-learned)
13. [Author](#author)

---

## What this project does

Online stores get the same questions again and again: "Where is my order?", "How do I return something?", "When will I get my refund?". This chatbot answers those questions automatically.

The task from CodeAlpha asked me to:

- collect FAQs about a topic or product
- clean the text with an NLP library (NLTK)
- match the user's question with the most similar FAQ (cosine similarity)
- show the best answer as a chatbot reply
- (optional) make a simple chat UI

I did all five. I chose **an online store** as my topic, so the questions are about orders, delivery, returns, refunds, payments, accounts, coupons and support.

## Features

- Answers questions about **orders, delivery, shipping charges, returns, refunds, cancellation, payments, accounts, coupons, warranty and gift cards**
- Understands **reworded questions**, for example "track my parcel" and "where is my order" both give the tracking answer
- **Fixes simple spelling mistakes** (for example `ordr` becomes `order`)
- Replies to **small talk**: hi, ok, thanks, bye, how are you, and more (over 1,600 phrases, a few in Hinglish like "theek hai" and "shukriya")
- Picks a **random reply** from a few options for small talk, so it does not sound the same every time
- Says **"Sorry, I didn't understand"** and shows the support email when the question is not in the FAQs, instead of giving a random answer
- Simple **chat window** made with Streamlit that remembers the chat history on the page
- A **test file** that measures how accurate the bot is

## How it works (simple explanation)

Here is what happens when you type a question, step by step.

**Step 1: Check for small talk.**
The bot first cleans your message (lowercase, no punctuation). If it is something like "ok" or "thanks", it replies from the small talk list in `smalltalk.py` and stops here. Repeated letters are shortened, so "okkkk" is treated as "ok".

**Step 2: Clean the question.**
Using NLTK, I do these things to the text:
- make everything lowercase
- remove punctuation
- split the sentence into words (**tokenization**)
- remove common words like "the", "is", "my" (**stopwords**)
- change words to their base form (**lemmatization**), so "returns" becomes "return"

Example: `How can I track my order?` becomes `track order`

**Step 3: Fix spelling mistakes.**
If a word is not in my FAQ vocabulary and is also not a real English word, the bot looks for the closest word in the FAQs using `difflib`. I check the word with WordNet first, because without that check the bot changed real words (like "learn" to "earn").

**Step 4: Turn text into numbers (TF-IDF).**
A computer cannot compare sentences directly, so I use **TF-IDF** from scikit-learn. It gives every word a number. Words that appear in only a few FAQs (like "refund") get a high number, and words that appear everywhere get a low number. Every FAQ question becomes a list of numbers (a vector).

**Step 5: Find the closest FAQ (cosine similarity).**
The user's question is turned into numbers in the same way. Then I measure the **cosine similarity** between it and every FAQ question. The score goes from `0` (nothing in common) to `1` (exactly the same).

**Step 6: Decide what to reply.**
- If the best score is **0.25 or higher**, the bot shows the answer of that FAQ.
- If it is **lower than 0.25**, the bot says it did not understand. I call 0.25 the **threshold**. I tried other values, and this one gave me the best balance.

```
user question -> small talk? -> clean text -> fix typos -> TF-IDF -> cosine similarity -> best answer / fallback
```

## Tech stack

| Tool | What I used it for |
|---|---|
| Python 3 | the main language |
| NLTK | tokenization, stopwords, lemmatization, WordNet |
| scikit-learn | TF-IDF and cosine similarity |
| pandas | reading the FAQ file (`faqs.csv`) |
| Streamlit | the chat window in the browser |
| difflib | fixing spelling mistakes (comes with Python) |
| VS Code | where I wrote the code |
| Git and GitHub | saving and sharing the project |

## Project structure

```
CodeAlpha_FAQ_Chatbot/
├── app.py              # the Streamlit chat window
├── chatbot.py          # the main brain: cleaning, matching, replying
├── smalltalk.py        # replies for hi, ok, thanks, bye and similar messages
├── faqs.csv            # my FAQ data (question and answer columns)
├── test_chatbot.py     # checks how accurate the bot is
├── clean_faqs.py       # small helper I used once to clean my FAQ file
├── requirements.txt    # libraries to install
├── screenshot.png      # picture of the chatbot
├── .gitignore          # files Git should skip (venv, __pycache__)
└── README.md           # this file
```

**About `faqs.csv`:** it has two columns, `question` and `answer`. I started with 20 questions and then added many differently worded versions of the same questions, because the bot matches words, so more ways of asking means better matching. It now has about **[number of rows]** rows. Many rows share the same answer on purpose.

## How to run it on Windows

**1. Install Python** from [python.org](https://www.python.org/downloads/). Tick **"Add Python to PATH"** during installation. Check it with:

```
python --version
```

**2. Download this project**

```
git clone https://github.com/[your-username]/CodeAlpha_FAQ_Chatbot.git
cd CodeAlpha_FAQ_Chatbot
```

Or click the green **Code** button on GitHub, choose **Download ZIP**, and extract it.

**3. Create a virtual environment** (a separate space for this project's libraries)

```
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` at the start of the line.

> If PowerShell says "running scripts is disabled", run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` once, or just use Command Prompt instead.

**4. Install the libraries**

```
pip install -r requirements.txt
```

**5. Run the chat window**

```
streamlit run app.py
```

The browser opens at `http://localhost:8501`. The first time, Streamlit may ask for an email. You can just press Enter to skip it.

**Or test in the terminal only:**

```
python chatbot.py
```

Type `quit` to stop.

## Example questions

These are real things I tested. The words do not have to match the FAQ exactly.

| I typed | What the bot did |
|---|---|
| `what is your return policy` | Gave the 7-day return policy |
| `track my shipment` | Gave the order tracking steps |
| `wher is my ordr` | Fixed the typos and gave the tracking answer |
| `Where is my order #48213?` | Gave the tracking steps (it cannot see real orders, it only knows FAQs) |
| `do you take UPI` | Listed the payment methods |
| `i am sad` | Gave a small talk reply |
| `ok` / `thanks` / `bye` | Gave a friendly small talk reply |
| `what is the weather today` | Said it only helps with store questions |

## Testing and accuracy

I did not want to say "it works" only because a few questions worked. So I wrote `test_chatbot.py`. It has **58 test questions**: reworded questions, questions with spelling mistakes, and off-topic questions that the bot should NOT answer.

Run it with:

```
python test_chatbot.py
```

**My results:**

| Version | Accuracy |
|---|---|
| Before typo fixing and data cleaning | **[81]%** |
| After typo fixing and data cleaning | **[your result]%** |

I also tested hard cases by hand, like typing questions with spelling mistakes, two questions in one message, emoji only, and Hinglish. Some of them failed, and I wrote them in the [Limitations](#limitations) section.

> Note: I tried a character-based TF-IDF and a "Did you mean...?" reply, but they made accuracy *lower* in my tests, so I removed them.

## Problems I faced and how I solved them

**1. scikit-learn was blocked by Windows.**
When I first ran the bot, I got `ImportError: DLL load failed ... An Application Control policy has blocked this file`. I tried installing an older version, but that failed with `metadata-generation-failed`, because there was no ready-made build for my Python version (3.15). I reinstalled the latest scikit-learn without a version number, and then it worked.

**2. Streamlit looked frozen.**
When I ran `streamlit run app.py` the first time, nothing happened. It was waiting for an email address. Pressing Enter fixed it.

**3. I typed my test questions in the wrong place.**
I typed chatbot questions directly into PowerShell and got "not recognized" errors. The questions must be typed inside the running chatbot, not in the terminal prompt.

**4. The bot gave wrong answers to off-topic questions.**
For example, "recommend a good movie" matched "Good night". The reason was that I had added small talk rows to `faqs.csv`, which was a mistake. I moved all small talk into `smalltalk.py` and removed those rows.

**5. My typo fixer changed correct words.**
It turned "learn" into "earn". I fixed it by checking WordNet first, so real English words are never changed.

**6. "ok" got a "didn't understand" reply.**
So I built the small talk list.

## Limitations

I know where my bot fails:

- It matches **words, not meaning**. If a question has no word in common with any FAQ, it will not find the answer (for example "give back" instead of "return" only works because I added extra rows).
- It does not understand **"not"**. `I don't want a refund` still gives the refund answer.
- It answers only **one question at a time**. If I ask two things in one message, I get one answer.
- It has **no memory** of the previous message, so follow-up questions like "how long does it take?" are treated as new questions.
- Words that appear in both an off-topic question and an FAQ can cause a wrong answer, for example "who won the cricket **match**" matched an FAQ about a product that does not **match** the description.
- It does not know real order details, because it has no order database.
- Hinglish and other languages only work for the small talk phrases, not for FAQ questions.

## Future improvements

- Use **sentence embeddings** (like BERT or Sentence-Transformers) so the bot understands meaning and not only words
- Add **memory** so it can answer follow-up questions
- Split messages that contain more than one question
- Ask a **clarifying question** when two FAQs have almost the same score
- Add **Hindi and Bengali** FAQs
- Connect it to a real order database
- Deploy it online with Streamlit Community Cloud

## What I learned

- What **NLP preprocessing** is: tokenization, stopwords and lemmatization
- How **TF-IDF** turns text into numbers, and why rare words matter more
- What **cosine similarity** is, and how a **threshold** decides when the bot should say "I don't know"
- Why a bot that says "I don't know" is better than one that gives a confident wrong answer
- How to **test** a chatbot with a labelled test set instead of trying only a few questions
- How to use **virtual environments, Git and GitHub**
- How to fix real errors by reading the error message carefully

## Author

**[Your Name]**
AI Intern at [CodeAlpha](https://www.codealpha.tech)

- LinkedIn: [your LinkedIn link]
- GitHub: [your GitHub link]
- Email: [your email]

*This project was made as part of my Artificial Intelligence internship at CodeAlpha (Task 2: Chatbot for FAQs).*
