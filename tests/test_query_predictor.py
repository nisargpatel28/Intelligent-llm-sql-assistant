import pytest

from ai_features.suggestions.predictor import QueryPredictor


@pytest.mark.parametrize(
    ("current_query", "matching_query"),
    [
        ("%", "% complete"),
        ("_", "_name"),
        ("\\", "\\path"),
    ],
)
def test_pattern_suggestions_treat_like_metacharacters_literally(
    tmp_path, current_query, matching_query
):
    predictor = QueryPredictor(str(tmp_path / "history.db"))
    user_id = "user-1"
    for query in ("status report", "% complete", "_name", "\\path"):
        predictor.record_query(user_id, query)

    suggestions = predictor._get_pattern_suggestions(user_id, current_query)

    assert [suggestion["query"] for suggestion in suggestions] == [matching_query]


def test_pattern_suggestions_ignore_outer_whitespace(tmp_path):
    predictor = QueryPredictor(str(tmp_path / "history.db"))
    predictor.record_query("user-1", "Show transactions")

    suggestions = predictor._get_pattern_suggestions("user-1", "  SHOW ")

    assert [suggestion["query"] for suggestion in suggestions] == [
        "show transactions"
    ]


def test_get_popular_queries_rejects_negative_limit(tmp_path):
    predictor = QueryPredictor(str(tmp_path / "history.db"))
    predictor.record_query("user-1", "show transactions")

    with pytest.raises(ValueError, match="Query limit must be non-negative"):
        predictor.get_popular_queries(limit=-1)
