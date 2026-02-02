# 🤖 Email Automation Agent

An intelligent email automation agent built with Google's Agent Development Kit (ADK) and powered by Gemini 2.5 Flash.

## ✨ Features

- **AI-Powered Email Composition**: Generate personalized emails using Gemini 2.5 Flash
- **Multiple Personas**: Choose from professional, casual, or formal tones
- **Interactive CLI**: Easy-to-use command-line interface
- **Smart Context Understanding**: Agent understands your intent and generates appropriate content
- **Email Simulation**: Test email composition before integrating with real email services

## 📋 Prerequisites

- Python 3.8 or higher
- Gemini API key (get it from [Google AI Studio](https://aistudio.google.com/app/apikey))

## 🚀 Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd sdr-agent
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure your API key**:
   - Copy `.env.example` to `.env`:
     ```bash
     copy .env.example .env
     ```
   - Edit `.env` and add your Gemini API key:
     ```
     GEMINI_API_KEY=your_actual_api_key_here
     ```

## 💻 Usage

Run the agent:
```bash
python main.py
```

### Example Interactions

```
You: Compose an email to introduce myself as a software developer to a potential client

Agent: [Generates personalized introduction email]

You: Write a follow-up email for a job application I sent last week

Agent: [Generates professional follow-up email]
```

## 🎭 Personas

Choose from three different email personas:

1. **Professional** (default): Formal business communication
2. **Casual**: Friendly and relaxed tone
3. **Formal**: Very formal and structured communication

## 🛠️ Project Structure

```
sdr-agent/
├── email_agent.py      # Main agent implementation
├── tools.py            # Email composition and sending tools
├── main.py             # CLI application entry point
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .env                # Your API key (not committed)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🔧 Configuration

### Environment Variables

- `GEMINI_API_KEY`: Your Gemini API key (required)

## 📝 Notes

- **Email Sending**: Currently simulates email sending. To integrate with real email services (Gmail, SMTP, SendGrid), modify the `send_email` function in `tools.py`
- **API Costs**: Be aware of Gemini API usage costs
- **Security**: Never commit your `.env` file or expose your API key

## 🚧 Future Enhancements

- [ ] Integration with Gmail API for real email sending
- [ ] Email template management
- [ ] Conversation history and context retention
- [ ] Batch email processing
- [ ] Email scheduling
- [ ] Advanced personalization with user profiles

## 🐛 Troubleshooting

### "GEMINI_API_KEY not found" error
- Ensure you've created a `.env` file
- Verify your API key is correctly set in the `.env` file
- Make sure the `.env` file is in the same directory as `main.py`

### Import errors
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify your virtual environment is activated

### API errors
- Check your API key is valid
- Ensure you have internet connectivity
- Verify your API quota hasn't been exceeded

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
