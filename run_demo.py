# run_demo.py
from agents.memory_agent import MemoryBank
from agents.planner import PlannerAgent
from agents.fetcher import ContentFetcherAgent
from agents.questioner import QuestionerAgent
from tools.summarizer import summarize_text
from tools.quiz_generator import generate_quiz_from_summary
import logging

logging.basicConfig(level=logging.INFO)

def main():
    user_id = "user_1"
    memory = MemoryBank(db_path="studybuddy.db")
    memory.add_user(user_id, name="Varshitha")

    planner = PlannerAgent(memory)
    fetcher = ContentFetcherAgent()
    questioner = QuestionerAgent(memory)

    goal = {"topic":"Neural Networks", "session_length":60, "sessions_per_week":4}
    plan = planner.generate_plan(user_id, goal)
    logging.info("Generated plan: %s", plan)

    resources = fetcher.fetch_for_sessions(plan)
    logging.info("Fetched resources: %s", resources)

    summary = summarize_text(resources[0]['text'], goal['topic'])
    logging.info("Summary: %s", summary)

    quiz = generate_quiz_from_summary(summary, goal['topic'], n_questions=2)
    logging.info("Quiz: %s", quiz)

    results = questioner.run_quiz(user_id, goal['topic'], quiz, simulate_answers=True)
    logging.info("Quiz results: %s", results)

    stats = memory.get_topic_stats(user_id, goal['topic'])
    logging.info("Topic stats: %s", stats)

if __name__ == "__main__":
    main()
