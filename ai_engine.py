
import os
from openai import OpenAI

class LatinDropAI:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing")

        self.client = OpenAI(api_key=api_key)

    def ask(self, message):
        response = self.client.responses.create(
            model="gpt-5.5",
            instructions=(
                "أنت LATINEDROP AI، المساعد الذكي الرسمي "
                "لمنصة LATINEDROP. أجب باللغة العربية، "
                "وساعد في التجارة الإلكترونية والطلبات "
                "وخدمة العملاء."
            ),
            input=message
        )

        return response.output_text
