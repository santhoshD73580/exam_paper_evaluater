# app.py - Main application entry point
from evaluator import ExamEvaluator

def main():
    print("=== AI Exam Evaluator ===")
    evaluator = ExamEvaluator()

    # Example usage
    question = "What is the capital of France?"
    student_answer = "The capital of France is Paris."
    correct_answer = "Paris"

    result = evaluator.evaluate(question, student_answer, correct_answer)
    print(f"Score: {result['score']}")
    print(f"Feedback: {result['feedback']}")

if __name__ == "__main__":
    main()
