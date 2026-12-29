from ai_features.suggestions.predictor import QueryPredictor


def test_pattern_suggestions_exclude_failed_queries(tmp_path):
    predictor = QueryPredictor(str(tmp_path / "history.db"))
    predictor.record_query("user-1", "show failed records", success=False)
    predictor.record_query("user-1", "show completed records", success=True)

    suggestions = predictor._get_pattern_suggestions("user-1", "show")

    assert [suggestion["query"] for suggestion in suggestions] == [
        "show completed records"
    ]
