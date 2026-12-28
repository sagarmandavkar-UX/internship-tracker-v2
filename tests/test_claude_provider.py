from tracker import ai

def test_claude_summary_and_local_fallback(monkeypatch):
    monkeypatch.setenv("AI_PROVIDER", "anthropic")
    monkeypatch.setattr(ai.claude_provider, "complete", lambda _: '{"summary":"SQL role","key_skills":["SQL"],"deadline":null}')
    assert ai.summarize_job("SQL required")["source"] == "Claude"
    monkeypatch.setattr(ai.claude_provider, "complete", lambda _: '{"summary":"SQL","key_skills":[42]}')
    assert ai.summarize_job("SQL required")["source"] == "Local term scan"

def test_claude_cover_letter(monkeypatch):
    monkeypatch.setenv("AI_PROVIDER", "anthropic")
    monkeypatch.setattr(ai.claude_provider, "complete", lambda _: "Dear team, I know SQL.")
    assert ai.cover_letter("Acme", "Analyst", "SQL", "SQL role", "Sam")["source"] == "Claude"
    monkeypatch.setattr(ai.claude_provider, "complete", lambda _: "")
    assert ai.cover_letter("Acme", "Analyst", "SQL", "SQL role", "Sam")["source"] == "Local template"
