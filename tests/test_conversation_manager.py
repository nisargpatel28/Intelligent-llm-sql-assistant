import pytest

from ai_features.conversation.manager import ConversationManager


def test_get_context_with_zero_limit_returns_no_messages(tmp_path):
    manager = ConversationManager(str(tmp_path / "conversation.db"))
    manager.add_message("user-1", "user", "hello")
    manager.add_message("user-1", "assistant", "hi")

    assert manager.get_context("user-1", limit=0) == []


def test_get_context_rejects_negative_limit(tmp_path):
    manager = ConversationManager(str(tmp_path / "conversation.db"))
    manager.add_message("user-1", "user", "hello")

    with pytest.raises(ValueError, match="Context limit must be non-negative"):
        manager.get_context("user-1", limit=-1)


def test_get_recent_context_rejects_negative_hours(tmp_path):
    manager = ConversationManager(str(tmp_path / "conversation.db"))
    manager.add_message("user-1", "user", "hello")

    with pytest.raises(ValueError, match="Context hours must be non-negative"):
        manager.get_recent_context("user-1", hours=-1)


@pytest.mark.parametrize(
    ("search_query", "matching_content"),
    [
        ("%", "100% complete"),
        ("_", "customer_name"),
        ("\\", r"C:\reports"),
    ],
)
def test_search_conversation_treats_like_metacharacters_literally(
    tmp_path, search_query, matching_content
):
    manager = ConversationManager(str(tmp_path / "conversation.db"))
    contents = ("ordinary message", "100% complete", "customer_name", r"C:\reports")
    for content in contents:
        manager.add_message("user-1", "user", content)

    results = manager.search_conversation("user-1", search_query)

    assert [message["content"] for message in results] == [matching_content]
