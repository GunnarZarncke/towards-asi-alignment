import unittest

from sandboxed_agent_mcp.openai_engine import (
    _reasoning_effort_for_tools,
    _use_responses_api,
)


class TestOpenAIReasoningEffort(unittest.TestCase):
    def test_sol_models_use_responses(self):
        self.assertTrue(_use_responses_api("gpt-6.2-sol"))
        self.assertIsNone(_reasoning_effort_for_tools("gpt-6.2-sol"))

    def test_gpt4o_uses_chat(self):
        self.assertFalse(_use_responses_api("gpt-4o"))
        self.assertIsNone(_reasoning_effort_for_tools("gpt-4o"))


if __name__ == "__main__":
    unittest.main()