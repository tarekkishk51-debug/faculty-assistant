import structlog
from openai import OpenAI, OpenAIError

from app.core.config import Settings
from app.core.errors import ProviderError

log = structlog.get_logger()


class LLMProvider:
    def __init__(self, s: Settings):
        self.client = OpenAI(api_key=s.llm_api_key.get_secret_value(), base_url=s.llm_base_url or None, timeout=s.llm_timeout)
        self.model = s.llm_model

    def complete(self, system: str, user: str) -> str:
        try:
            r = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            )
        except OpenAIError as e:
            log.error("llm_failed", error=type(e).__name__)
            raise ProviderError("LLM service is unavailable") from e
        return r.choices[0].message.content or ""
