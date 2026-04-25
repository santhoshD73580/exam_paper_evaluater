import os
from google import genai
from google.genai.errors import ClientError
from dotenv import load_dotenv
import httpx

class ExamEvaluator:
    def __init__(self):
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY environment variable not set. "
                "Add it to your terminal session or create a .env file."
            )
        self.client = genai.Client(api_key=api_key)
        self.model = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")

    def evaluate(self, question: str, student_answer: str, correct_answer: str) -> dict:
        prompt = f"""You are an exam evaluator. Evaluate the student's answer based on the question and correct answer.

Question: {question}
Correct Answer: {correct_answer}
Student's Answer: {student_answer}

Provide:
1. A score from 0 to 100
2. Detailed feedback explaining the score

Respond in this exact format:
SCORE: <number>
FEEDBACK: <your feedback here>"""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )
        except httpx.ConnectError as exc:
            raise RuntimeError(
                "Could not connect to the Gemini API. Check your internet "
                "connection, firewall, VPN, proxy, or antivirus settings."
            ) from exc
        except ClientError as exc:
            status_code = getattr(exc, "status_code", None)
            message = str(exc)

            if status_code == 429:
                raise RuntimeError(
                    "Gemini API quota exceeded for the current key/project. "
                    "Add billing, wait for quota reset, or use a different "
                    "GEMINI_API_KEY."
                ) from exc

            raise RuntimeError(
                f"Gemini API request failed for model '{self.model}': {message}"
            ) from exc

        return self._parse_response(response.text)

    def evaluate_batch(self, questions: list) -> list:
        results = []
        for item in questions:
            result = self.evaluate(
                item["question"],
                item["student_answer"],
                item["correct_answer"]
            )
            results.append(result)
        return results

    def _parse_response(self, response_text: str) -> dict:
        lines = response_text.strip().split("\n")
        score = 0
        feedback = ""

        for line in lines:
            if line.startswith("SCORE:"):
                try:
                    score = int(line.replace("SCORE:", "").strip())
                except ValueError:
                    score = 0
            elif line.startswith("FEEDBACK:"):
                feedback = line.replace("FEEDBACK:", "").strip()

        return {
            "score": score,
            "feedback": feedback,
            "raw_response": response_text
        }
