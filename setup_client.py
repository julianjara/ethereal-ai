from dotenv import load_dotenv
load_dotenv()

import os
from anthropic import Anthropic

client = Anthropic()          # picks up ANTHROPIC_BASE_URL and ANTHROPIC_API_KEY from .env
model = os.getenv("MODEL")    # course: "claude-haiku-4-5"; here: your local model
