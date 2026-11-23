
import os
import logging

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.exceptions import LLMException

load_dotenv()

logger = logging.getLogger(__name__)


class GeminiService:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise LLMException(
                "GEMINI_API_KEY is missing"
            )

        self.model_name = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )

        self.llm = ChatGoogleGenerativeAI(
            model=self.model_name,
            google_api_key=api_key,
            temperature=0,
            timeout=60,
            max_retries=2
        )

    def invoke(self, prompt):

        try:
            logger.info(
                "Calling Gemini model: %s",
                self.model_name
            )

            response = self.llm.invoke(prompt)

            if not response.content:
                raise LLMException(
                    "Gemini returned an empty response"
                )

            return response.content

        except LLMException:
            raise

        except Exception as e:

            logger.exception(
                "Gemini API invocation failed"
            )

            raise LLMException(
                "Gemini model invocation failed"
            ) from e

    def get_structured_llm(self, schema):

        try:
            return self.llm.with_structured_output(
                schema,
                method="json_schema"
            )

        except Exception as e:

            logger.exception(
                "Unable to initialize structured output"
            )

            raise LLMException(
                "Structured output initialization failed"
            ) from e


# Shared service instance
gemini_service = GeminiService()
