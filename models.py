from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class APIKey(db.Model):
    __tablename__ = 'api_keys'
    
    id = db.Column(db.Integer, primary_key=True)
    provider = db.Column(db.String(50), nullable=False)
    provider_name = db.Column(db.String(100), nullable=False)
    encrypted_key = db.Column(db.Text, nullable=False)
    masked_key = db.Column(db.String(50), nullable=False)
    env_variable = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    notes = db.Column(db.Text)
    
    def to_dict(self):
        return {
            'id': self.id,
            'provider': self.provider,
            'provider_name': self.provider_name,
            'masked_key': self.masked_key,
            'env_variable': self.env_variable,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'notes': self.notes,
        }
    
    @staticmethod
    def mask_key(key: str) -> str:
        if len(key) <= 12:
            return "****"
        return f"{key[:8]}...{key[-4:]}"

class ProviderConfig:
    """Configuration for supported providers organized by category"""
    
    CATEGORIES = {
        'AI / LLM': [
            'openai', 'anthropic', 'google', 'groq', 'deepseek', 'mistral', 
            'cohere', 'openrouter', 'kilo', 'azure', 'perplexity', 'xai',
            'together', 'fireworks', 'replicate', 'huggingface', 'poe'
        ],
        'Cloud Services': [
            'aws', 'gcp', 'azure', 'digitalocean', 'linode', 'vercel',
            'netlify', 'heroku', 'firebase', 'supabase', 'cloudflare'
        ],
        'Developer Tools': [
            'github', 'gitlab', 'bitbucket', 'docker', 'npm', 'pypi',
            'homebrew', 'jetbrains', 'postman', 'sentry', 'datadog',
            'pagerduty', 'terraform', 'pulumi'
        ],
        'Communication': [
            'slack', 'discord', 'telegram', 'twilio', 'sendgrid', 'mailgun',
            'postmark', 'resend'
        ],
        'Payment': [
            'stripe', 'paypal', 'square', 'razorpay', 'braintree'
        ],
        'Database': [
            'mongodb', 'redis', 'planetscale', 'neon', 'turso', 'fauna'
        ],
        'Storage & CDN': [
            'aws_s3', 'cloudflare_r2', 'backblaze', 'wasabi', 'bunny'
        ],
        'Monitoring': [
            'newrelic', 'datadog', 'grafana', 'logrocket', 'amplitude',
            'mixpanel', 'segment'
        ],
        'Security': [
            '1password', 'bitwarden', 'lastpass', 'auth0', 'okta', 'clerk'
        ],
        'Other': [
            'custom'
        ]
    }
    
    PROVIDERS = {
        # AI / LLM
        'openai': {
            'name': 'OpenAI',
            'env_var': 'OPENAI_API_KEY',
            'docs_url': 'https://platform.openai.com/api-keys',
            'category': 'AI / LLM',
        },
        'anthropic': {
            'name': 'Anthropic (Claude)',
            'env_var': 'ANTHROPIC_API_KEY',
            'docs_url': 'https://console.anthropic.com/settings/keys',
            'category': 'AI / LLM',
        },
        'google': {
            'name': 'Google AI (Gemini)',
            'env_var': 'GOOGLE_API_KEY',
            'docs_url': 'https://aistudio.google.com/app/apikey',
            'category': 'AI / LLM',
        },
        'groq': {
            'name': 'Groq',
            'env_var': 'GROQ_API_KEY',
            'docs_url': 'https://console.groq.com/keys',
            'category': 'AI / LLM',
        },
        'deepseek': {
            'name': 'DeepSeek',
            'env_var': 'DEEPSEEK_API_KEY',
            'docs_url': 'https://platform.deepseek.com/api_keys',
            'category': 'AI / LLM',
        },
        'mistral': {
            'name': 'Mistral AI',
            'env_var': 'MISTRAL_API_KEY',
            'docs_url': 'https://console.mistral.ai/api-keys/',
            'category': 'AI / LLM',
        },
        'cohere': {
            'name': 'Cohere',
            'env_var': 'COHERE_API_KEY',
            'docs_url': 'https://dashboard.cohere.com/api-keys',
            'category': 'AI / LLM',
        },
        'openrouter': {
            'name': 'OpenRouter',
            'env_var': 'OPENROUTER_API_KEY',
            'docs_url': 'https://openrouter.ai/settings/keys',
            'category': 'AI / LLM',
        },
        'kilo': {
            'name': 'Kilo Gateway',
            'env_var': 'KILO_API_KEY',
            'docs_url': 'https://app.kilo.ai',
            'category': 'AI / LLM',
        },
        'azure': {
            'name': 'Azure OpenAI',
            'env_var': 'AZURE_OPENAI_API_KEY',
            'docs_url': 'https://portal.azure.com',
            'category': 'AI / LLM',
        },
        'perplexity': {
            'name': 'Perplexity',
            'env_var': 'PERPLEXITY_API_KEY',
            'docs_url': 'https://www.perplexity.ai/settings/api',
            'category': 'AI / LLM',
        },
        'xai': {
            'name': 'xAI (Grok)',
            'env_var': 'XAI_API_KEY',
            'docs_url': 'https://console.x.ai',
            'category': 'AI / LLM',
        },
        'together': {
            'name': 'Together AI',
            'env_var': 'TOGETHER_API_KEY',
            'docs_url': 'https://api.together.xyz/settings/api-keys',
            'category': 'AI / LLM',
        },
        'fireworks': {
            'name': 'Fireworks AI',
            'env_var': 'FIREWORKS_API_KEY',
            'docs_url': 'https://app.fireworks.ai/users/settings/api-keys',
            'category': 'AI / LLM',
        },
        'replicate': {
            'name': 'Replicate',
            'env_var': 'REPLICATE_API_TOKEN',
            'docs_url': 'https://replicate.com/account/api-tokens',
            'category': 'AI / LLM',
        },
        'huggingface': {
            'name': 'Hugging Face',
            'env_var': 'HF_TOKEN',
            'docs_url': 'https://huggingface.co/settings/tokens',
            'category': 'AI / LLM',
        },
        'poe': {
            'name': 'Poe',
            'env_var': 'POE_API_KEY',
            'docs_url': 'https://poe.com/api_key',
            'category': 'AI / LLM',
        },
        
        # Cloud Services
        'aws': {
            'name': 'AWS',
            'env_var': 'AWS_SECRET_ACCESS_KEY',
            'docs_url': 'https://console.aws.amazon.com/iam',
            'category': 'Cloud Services',
        },
        'gcp': {
            'name': 'Google Cloud',
            'env_var': 'GOOGLE_APPLICATION_CREDENTIALS',
            'docs_url': 'https://console.cloud.google.com/apis/credentials',
            'category': 'Cloud Services',
        },
        'azure_cloud': {
            'name': 'Azure',
            'env_var': 'AZURE_SUBSCRIPTION_KEY',
            'docs_url': 'https://portal.azure.com',
            'category': 'Cloud Services',
        },
        'digitalocean': {
            'name': 'DigitalOcean',
            'env_var': 'DIGITALOCEAN_TOKEN',
            'docs_url': 'https://cloud.digitalocean.com/account/api/tokens',
            'category': 'Cloud Services',
        },
        'linode': {
            'name': 'Linode',
            'env_var': 'LINODE_TOKEN',
            'docs_url': 'https://cloud.linode.com/profile/tokens',
            'category': 'Cloud Services',
        },
        'vercel': {
            'name': 'Vercel',
            'env_var': 'VERCEL_TOKEN',
            'docs_url': 'https://vercel.com/account/tokens',
            'category': 'Cloud Services',
        },
        'netlify': {
            'name': 'Netlify',
            'env_var': 'NETLIFY_AUTH_TOKEN',
            'docs_url': 'https://app.netlify.com/user/applications/personal',
            'category': 'Cloud Services',
        },
        'heroku': {
            'name': 'Heroku',
            'env_var': 'HEROKU_API_KEY',
            'docs_url': 'https://dashboard.heroku.com/account',
            'category': 'Cloud Services',
        },
        'firebase': {
            'name': 'Firebase',
            'env_var': 'FIREBASE_TOKEN',
            'docs_url': 'https://console.firebase.google.com/project/_/settings/serviceaccounts/adminsdk',
            'category': 'Cloud Services',
        },
        'supabase': {
            'name': 'Supabase',
            'env_var': 'SUPABASE_KEY',
            'docs_url': 'https://app.supabase.com/project/_/settings/api',
            'category': 'Cloud Services',
        },
        'cloudflare': {
            'name': 'Cloudflare',
            'env_var': 'CLOUDFLARE_API_TOKEN',
            'docs_url': 'https://dash.cloudflare.com/profile/api-tokens',
            'category': 'Cloud Services',
        },
        
        # Developer Tools
        'github': {
            'name': 'GitHub',
            'env_var': 'GITHUB_TOKEN',
            'docs_url': 'https://github.com/settings/tokens',
            'category': 'Developer Tools',
        },
        'gitlab': {
            'name': 'GitLab',
            'env_var': 'GITLAB_TOKEN',
            'docs_url': 'https://gitlab.com/-/profile/personal_access_tokens',
            'category': 'Developer Tools',
        },
        'bitbucket': {
            'name': 'Bitbucket',
            'env_var': 'BITBUCKET_APP_PASSWORD',
            'docs_url': 'https://bitbucket.org/[workspace]/workspace/settings/oauth-consumers',
            'category': 'Developer Tools',
        },
        'docker': {
            'name': 'Docker Hub',
            'env_var': 'DOCKER_PASSWORD',
            'docs_url': 'https://hub.docker.com/settings/security',
            'category': 'Developer Tools',
        },
        'npm': {
            'name': 'npm',
            'env_var': 'NPM_TOKEN',
            'docs_url': 'https://www.npmjs.com/settings/[user]/tokens',
            'category': 'Developer Tools',
        },
        'pypi': {
            'name': 'PyPI',
            'env_var': 'PYPI_API_TOKEN',
            'docs_url': 'https://pypi.org/manage/account/token/',
            'category': 'Developer Tools',
        },
        'sentry': {
            'name': 'Sentry',
            'env_var': 'SENTRY_AUTH_TOKEN',
            'docs_url': 'https://sentry.io/settings/account/api/auth-tokens/',
            'category': 'Developer Tools',
        },
        'datadog': {
            'name': 'Datadog',
            'env_var': 'DATADOG_API_KEY',
            'docs_url': 'https://app.datadoghq.com/organization-settings/api-keys',
            'category': 'Developer Tools',
        },
        'pagerduty': {
            'name': 'PagerDuty',
            'env_var': 'PAGERDUTY_TOKEN',
            'docs_url': 'https://[subdomain].pagerduty.com/api_keys',
            'category': 'Developer Tools',
        },
        'terraform': {
            'name': 'Terraform Cloud',
            'env_var': 'TF_API_TOKEN',
            'docs_url': 'https://app.terraform.io/app/settings/tokens',
            'category': 'Developer Tools',
        },
        'pulumi': {
            'name': 'Pulumi',
            'env_var': 'PULUMI_ACCESS_TOKEN',
            'docs_url': 'https://app.pulumi.com/account/tokens',
            'category': 'Developer Tools',
        },
        
        # Communication
        'slack': {
            'name': 'Slack',
            'env_var': 'SLACK_BOT_TOKEN',
            'docs_url': 'https://api.slack.com/apps',
            'category': 'Communication',
        },
        'discord': {
            'name': 'Discord',
            'env_var': 'DISCORD_BOT_TOKEN',
            'docs_url': 'https://discord.com/developers/applications',
            'category': 'Communication',
        },
        'telegram': {
            'name': 'Telegram Bot',
            'env_var': 'TELEGRAM_BOT_TOKEN',
            'docs_url': 'https://t.me/BotFather',
            'category': 'Communication',
        },
        'twilio': {
            'name': 'Twilio',
            'env_var': 'TWILIO_AUTH_TOKEN',
            'docs_url': 'https://console.twilio.com',
            'category': 'Communication',
        },
        'sendgrid': {
            'name': 'SendGrid',
            'env_var': 'SENDGRID_API_KEY',
            'docs_url': 'https://app.sendgrid.com/settings/api_keys',
            'category': 'Communication',
        },
        'mailgun': {
            'name': 'Mailgun',
            'env_var': 'MAILGUN_API_KEY',
            'docs_url': 'https://app.mailgun.com/app/account/security/api_keys',
            'category': 'Communication',
        },
        'postmark': {
            'name': 'Postmark',
            'env_var': 'POSTMARK_API_TOKEN',
            'docs_url': 'https://account.postmarkapp.com/servers/[id]/credentials',
            'category': 'Communication',
        },
        'resend': {
            'name': 'Resend',
            'env_var': 'RESEND_API_KEY',
            'docs_url': 'https://resend.com/api-keys',
            'category': 'Communication',
        },
        
        # Payment
        'stripe': {
            'name': 'Stripe',
            'env_var': 'STRIPE_SECRET_KEY',
            'docs_url': 'https://dashboard.stripe.com/apikeys',
            'category': 'Payment',
        },
        'paypal': {
            'name': 'PayPal',
            'env_var': 'PAYPAL_CLIENT_SECRET',
            'docs_url': 'https://developer.paypal.com/dashboard/',
            'category': 'Payment',
        },
        'square': {
            'name': 'Square',
            'env_var': 'SQUARE_ACCESS_TOKEN',
            'docs_url': 'https://developer.squareup.com/apps',
            'category': 'Payment',
        },
        'razorpay': {
            'name': 'Razorpay',
            'env_var': 'RAZORPAY_KEY_SECRET',
            'docs_url': 'https://dashboard.razorpay.com/app/keys',
            'category': 'Payment',
        },
        'braintree': {
            'name': 'Braintree',
            'env_var': 'BRAINTREE_PRIVATE_KEY',
            'docs_url': 'https://sandbox.braintreegateway.com/merchants/[id]/api_credentials',
            'category': 'Payment',
        },
        
        # Database
        'mongodb': {
            'name': 'MongoDB Atlas',
            'env_var': 'MONGODB_URI',
            'docs_url': 'https://cloud.mongodb.com/v2/[id]#/access',
            'category': 'Database',
        },
        'redis': {
            'name': 'Redis',
            'env_var': 'REDIS_PASSWORD',
            'docs_url': 'https://app.redislabs.com/',
            'category': 'Database',
        },
        'planetscale': {
            'name': 'PlanetScale',
            'env_var': 'PLANETSCALE_TOKEN',
            'docs_url': 'https://app.planetscale.com/settings/tokens',
            'category': 'Database',
        },
        'neon': {
            'name': 'Neon',
            'env_var': 'NEON_API_KEY',
            'docs_url': 'https://console.neon.tech/app/settings/api-keys',
            'category': 'Database',
        },
        'turso': {
            'name': 'Turso',
            'env_var': 'TURSO_AUTH_TOKEN',
            'docs_url': 'https://app.turso.tech/',
            'category': 'Database',
        },
        'fauna': {
            'name': 'Fauna',
            'env_var': 'FAUNA_SECRET_KEY',
            'docs_url': 'https://dashboard.fauna.com/keys',
            'category': 'Database',
        },
        
        # Storage & CDN
        'aws_s3': {
            'name': 'AWS S3',
            'env_var': 'AWS_SECRET_ACCESS_KEY',
            'docs_url': 'https://s3.console.aws.amazon.com/iam',
            'category': 'Storage & CDN',
        },
        'cloudflare_r2': {
            'name': 'Cloudflare R2',
            'env_var': 'R2_SECRET_ACCESS_KEY',
            'docs_url': 'https://dash.cloudflare.com/account/r2/api-tokens',
            'category': 'Storage & CDN',
        },
        'backblaze': {
            'name': 'Backblaze B2',
            'env_var': 'B2_APPLICATION_KEY',
            'docs_url': 'https://secure.backblaze.com/app_keys.htm',
            'category': 'Storage & CDN',
        },
        'wasabi': {
            'name': 'Wasabi',
            'env_var': 'WASABI_SECRET_KEY',
            'docs_url': 'https://console.wasabisys.com/#/keys',
            'category': 'Storage & CDN',
        },
        'bunny': {
            'name': 'Bunny.net',
            'env_var': 'BUNNY_API_KEY',
            'docs_url': 'https://panel.bunny.net/account/settings',
            'category': 'Storage & CDN',
        },
        
        # Monitoring
        'newrelic': {
            'name': 'New Relic',
            'env_var': 'NEW_RELIC_LICENSE_KEY',
            'docs_url': 'https://one.newrelic.com/launcher/api-keys-ui.api-keys-launcher',
            'category': 'Monitoring',
        },
        'grafana': {
            'name': 'Grafana',
            'env_var': 'GRAFANA_API_KEY',
            'docs_url': 'https://[instance].grafana.net/org/apikeys',
            'category': 'Monitoring',
        },
        'logrocket': {
            'name': 'LogRocket',
            'env_var': 'LOGROCKET_API_KEY',
            'docs_url': 'https://app.logrocket.com/settings',
            'category': 'Monitoring',
        },
        'amplitude': {
            'name': 'Amplitude',
            'env_var': 'AMPLITUDE_API_KEY',
            'docs_url': 'https://data.amplitude.com/settings/api-key',
            'category': 'Monitoring',
        },
        'mixpanel': {
            'name': 'Mixpanel',
            'env_var': 'MIXPANEL_TOKEN',
            'docs_url': 'https://mixpanel.com/settings/project/[id]',
            'category': 'Monitoring',
        },
        'segment': {
            'name': 'Segment',
            'env_var': 'SEGMENT_WRITE_KEY',
            'docs_url': 'https://app.segment.com/[workspace]/sources/[source]/settings/keys',
            'category': 'Monitoring',
        },
        
        # Security
        '1password': {
            'name': '1Password',
            'env_var': 'OP_SERVICE_ACCOUNT_TOKEN',
            'docs_url': 'https://my.1password.com/developer-tools/infrastructure-secrets',
            'category': 'Security',
        },
        'bitwarden': {
            'name': 'Bitwarden',
            'env_var': 'BW_PASSWORD',
            'docs_url': 'https://vault.bitwarden.com/#/settings/security/security-keys',
            'category': 'Security',
        },
        'auth0': {
            'name': 'Auth0',
            'env_var': 'AUTH0_CLIENT_SECRET',
            'docs_url': 'https://manage.auth0.com/dashboard',
            'category': 'Security',
        },
        'okta': {
            'name': 'Okta',
            'env_var': 'OKTA_API_TOKEN',
            'docs_url': 'https://[subdomain].okta.com/admin/access/api/tokens',
            'category': 'Security',
        },
        'clerk': {
            'name': 'Clerk',
            'env_var': 'CLERK_SECRET_KEY',
            'docs_url': 'https://dashboard.clerk.com/last-active?path=api-keys',
            'category': 'Security',
        },
        
        # Custom/Other
        'custom': {
            'name': 'Custom Service',
            'env_var': 'API_KEY',
            'docs_url': '',
            'category': 'Other',
            'customizable': True,
        },
    }
    
    @classmethod
    def get_provider_list(cls):
        return [{'id': k, **v} for k, v in cls.PROVIDERS.items()]
    
    @classmethod
    def get_provider(cls, provider_id):
        return cls.PROVIDERS.get(provider_id)
    
    @classmethod
    def get_providers_by_category(cls):
        """Return providers organized by category"""
        result = {}
        for cat_id, provider_ids in cls.CATEGORIES.items():
            result[cat_id] = []
            for pid in provider_ids:
                if pid in cls.PROVIDERS:
                    provider = cls.PROVIDERS[pid].copy()
                    provider['id'] = pid
                    result[cat_id].append(provider)
        return result
