import pytest

from grok_mini_tools.config import load_api_key


def test_missing_key_raises():
    with pytest.raises(RuntimeError, match="XAI_API_KEY"):
        load_api_key({})


def test_blank_key_raises():
    with pytest.raises(RuntimeError):
        load_api_key({"XAI_API_KEY": "   "})


def test_key_is_trimmed():
    assert load_api_key({"XAI_API_KEY": " value \n"}) == "value"
