# Conversational Trade Agent

A Python-based conversational trade agent that uses **Google Gemini API** to simulate a trader persona based on historical trade data.

## Features

- 🎭 **Dynamic Persona** - Automatically generates trader personality from trading history
- 💬 **Natural Conversations** - Chat with an AI that behaves like a human trader
- 📊 **Data-Driven** - Responses reference actual trades and patterns
- 🔑 **Gemini Powered** - Uses Google's latest Gemini AI models

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set API Key

1. Copy `sample.env` to `.env`:
   ```bash
   cp sample.env .env
   ```
2. Edit `.env` and replace `YOUR_API_KEY_XXXXXXXXXXXXXXX` with your actual API key

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 3. Run the Agent

```bash
python main.py
```

## Usage

Chat with the trader:

```
You: What kind of trader are you?
Trader: I'm primarily a momentum trader with a medium risk appetite...

You: Why did you buy DOGE?
Trader: I bought DOGE because I saw strong community sentiment...

You: How do you deal with losses?
Trader: Losses are part of trading. I use stop-losses and learn from each one...
```

### Commands

- `/profile` - Show the trader's full profile
- `/help` - Show available commands
- `/quit` - Exit the chat

## Project Structure

```
project_new/
├── main.py              # CLI entry point
├── config.py            # Configuration
├── data/
│   └── trades.csv       # Trade history
├── persona/
│   ├── analyzer.py      # Persona analysis
│   └── profile.py       # Profile data class
├── agent/
│   ├── gemini_client.py # Gemini integration
│   └── prompts.py       # System prompts
└── requirements.txt     # Dependencies
```

## Customization

### Custom Trade Data

Edit `data/trades.csv` to create different trader personalities:

```csv
trade_id,asset,action,price,volume,date,outcome,tags
T001,BTC,Buy,30000,1.5,2024-10-01,Profit,"breakout,long-term"
```

### Persona Attributes

The analyzer derives these from trades:
- **Style**: Momentum / Value / Sentiment / Technical
- **Risk Appetite**: High / Medium / Low
- **Holding Period**: Intraday / Swing / Long-term

## License

MIT
