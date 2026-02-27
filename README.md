# KeyMan Web - API Key Manager

A secure web application for managing all your API keys locally.

## Features

- 🔐 **Encrypted Storage** - All keys encrypted with device-bound encryption
- 🎨 **Modern Web UI** - Clean, responsive interface with categorized providers
- 📋 **One-click Copy** - Copy keys to clipboard instantly
- 📤 **Export All** - Export all keys as environment variables
- 🔍 **Reveal Keys** - View keys securely with confirmation
- 🗑️ **Easy Delete** - Remove keys with confirmation
- ➕ **Custom Services** - Add API keys for any custom service

## Supported Providers (75+)

### AI / LLM (17)
OpenAI, Anthropic (Claude), Google AI (Gemini), Groq, DeepSeek, Mistral AI, Cohere, OpenRouter, Kilo Gateway, Azure OpenAI, Perplexity, xAI (Grok), Together AI, Fireworks AI, Replicate, Hugging Face, Poe

### Cloud Services (11)
AWS, Google Cloud, Azure, DigitalOcean, Linode, Vercel, Netlify, Heroku, Firebase, Supabase, Cloudflare

### Developer Tools (10)
GitHub, GitLab, Bitbucket, Docker Hub, npm, PyPI, Sentry, Datadog, PagerDuty, Terraform Cloud, Pulumi

### Communication (8)
Slack, Discord, Telegram Bot, Twilio, SendGrid, Mailgun, Postmark, Resend

### Payment (5)
Stripe, PayPal, Square, Razorpay, Braintree

### Database (6)
MongoDB Atlas, Redis, PlanetScale, Neon, Turso, Fauna

### Storage & CDN (5)
AWS S3, Cloudflare R2, Backblaze B2, Wasabi, Bunny.net

### Monitoring (6)
New Relic, Grafana, LogRocket, Amplitude, Mixpanel, Segment

### Security (5)
1Password, Bitwarden, Auth0, Okta, Clerk

### Other
Custom Service (add any API key)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the app:
```bash
python app.py
```

3. Open browser at `http://127.0.0.1:5000/`

## Data Storage

- Database: `~/.config/keyman-web/keys.db`
- Encryption salt: `~/.config/keyman-web/salt`
- Keys are encrypted using your Mac's hardware UUID

## Security Notes

- Keys are encrypted at rest using Fernet encryption
- Encryption key is derived from your Mac's hardware UUID
- Data never leaves your local machine
- No cloud storage or external services

## Usage

### Adding a Key

1. Select a provider from the categorized dropdown
2. For custom services, enter the service name and environment variable name
3. Paste your API key
4. Add optional notes
5. Click "Save Key"

### Managing Keys

- **Copy**: Copies the key to clipboard
- **Reveal**: Shows the full key in a modal
- **Delete**: Removes the key after confirmation

### Exporting Keys

Click "Export All" to copy all keys as environment variables to your clipboard. Paste into your `.zshrc`, `.bashrc`, or shell profile:

```bash
# Paste the exported content
eval $(pbpaste)
```

## Custom Services

Select "Custom Service" from the dropdown to add any API key:
- Enter your service name (e.g., "My API")
- Enter the environment variable name (e.g., "MY_API_KEY")
- Paste the API key

## Running on Startup

To start KeyMan automatically on macOS:

1. Create a plist file:
```bash
cat > ~/Library/LaunchAgents/com.keyman.web.plist << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.keyman.web</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/local/bin/python3</string>
        <string>/path/to/keyman_web/app.py</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <false/>
</dict>
</plist>
EOF
```

2. Load the service:
```bash
launchctl load ~/Library/LaunchAgents/com.keyman.web.plist
```

## Development

Project structure:
```
keyman_web/
├── app.py              # Flask application
├── models.py           # Database models & provider config
├── encryption.py       # Encryption utilities
├── templates/
│   └── index.html     # Web UI
├── requirements.txt    # Dependencies
└── README.md          # Documentation
```

## License

MIT License - Use at your own risk. Always backup your keys.
