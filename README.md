# Telegram Customer Service Bot

A simple Telegram bot that provides customer service responses for a clinic.

## Features

- Responds to customer queries about prices, orders, and refunds
- Friendly greeting messages
- Help command for guidance

## Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/telegram-bot.git
cd telegram-bot
```

### 2. Create a Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Your Bot Token
1. Get your Telegram Bot API token from [@BotFather](https://t.me/botfather) on Telegram
2. Create a `.env` file in the project root:
```
TELEGRAM_BOT_TOKEN=your_token_here
```

### 5. Run the Bot
```bash
python .sixth/skills/bot.py
```

## Testing the Bot

### Manual Testing
1. Open Telegram and search for your bot (or use the link from @BotFather)
2. Send `/start` to test the welcome message
3. Send messages like:
   - "hello" - tests greeting
   - "what's the price?" - tests pricing query
   - "how do I order?" - tests order handling
   - "can I get a refund?" - tests refund information
   - "help" - tests help command

### Example Test Cases
- Message: "Hi there"
  - Expected: "Hello! How can I assist you today?"
  
- Message: "Tell me about prices"
  - Expected: "Our prices depend on the service. Can you specify what you need?"
  
- Message: "I want to place an order"
  - Expected: "You can place an order on our website or I can guide you."

## Project Structure
```
telegram-bot/
├── .sixth/
│   └── skills/
│       └── bot.py          # Main bot code
├── .env                     # Environment variables (not committed)
├── .gitignore              # Git ignore file
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## License

MIT License

## Support

If you encounter issues, please check:
1. Your bot token is correctly set in `.env`
2. The bot is running (`python .sixth/skills/bot.py`)
3. You're using a valid Telegram account
