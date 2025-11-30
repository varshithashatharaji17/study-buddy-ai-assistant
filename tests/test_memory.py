# tests/test_memory.py
from agents.memory_agent import MemoryBank
import tempfile

def test_add_and_stats(tmp_path):
    db = tmp_path / "test.db"
    mem = MemoryBank(str(db))
    mem.add_user("u1")
    mem.add_quiz_result("u1","TopicX","q1",1)
    stats = mem.get_topic_stats("u1","TopicX")
    assert stats['attempts'] == 1
    assert stats['accuracy'] == 1.0
