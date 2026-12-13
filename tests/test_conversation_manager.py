from ai_features.conversation.manager import ConversationManager


def test_get_context_with_zero_limit_returns_no_messages(tmp_path):
    manager = ConversationManager(str(tmp_path / "conversation.db"))
    manager.add_message("user-1", "user", "hello")
    manager.add_message("user-1", "assistant", "hi")

    assert manager.get_context("user-1", limit=0) == []
