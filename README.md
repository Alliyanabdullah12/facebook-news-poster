# Foreign Affairs News Bot

This bot fetches foreign affairs news articles, summarizes them using a generative AI model, and posts them to a Facebook page.

## Running the Bot Locally

To run this bot on your local PC, follow these steps:

### 1. Prerequisites

*   **Python 3:** Make sure you have Python 3 installed on your computer. You can download it from [python.org](https://www.python.org/downloads/).
*   **Git:** You will need Git to clone the project repository. You can download it from [git-scm.com](https://git-scm.com/downloads).

### 2. Clone the Repository

Open your terminal or command prompt and run the following command to clone the project to your local machine:

```bash
git clone <repository_url>
```
Replace `<repository_url>` with the actual URL of this project's repository.

### 3. Set Up a Virtual Environment

It is highly recommended to use a virtual environment to manage the project's dependencies. Navigate to the project directory in your terminal and run the following commands:

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate the virtual environment
# On Windows
.venv\Scripts\activate
# On macOS and Linux
source .venv/bin/activate
```

### 4. Install Dependencies

With the virtual environment activated, install the required Python packages using `pip`:

```bash
pip install -r requirements.txt
```

### 5. Create a `.env` File

The bot uses a `.env` file to manage API keys and access tokens. Create a file named `.env` in the root of the project directory and add the following lines:

```
NEWS_API_KEY="YOUR_NEWS_API_KEY"
FACEBOOK_ACCESS_TOKEN="YOUR_FACEBOOK_ACCESS_TOKEN"
GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Replace the placeholder values with your actual keys and tokens:

*   `YOUR_NEWS_API_KEY`: Your API key from [NewsAPI.org](https://newsapi.org/).
*   `YOUR_FACEBOOK_ACCESS_TOKEN`: Your long-lived Facebook Page Access Token.
*   `YOUR_GEMINI_API_KEY`: Your API key for the Gemini API from [Google AI Studio](https://aistudio.google.com/).

### 6. Run the Bot

You can now run the bot by executing the `bot.py` script:

```bash
python bot.py
```

This will start the bot, which will then begin fetching, summarizing, and posting news articles. To run a test of the bot that posts a few articles and then stops, you can run the `test_post.py` script:

```bash
python test_post.py
```
