import os
import unittest
from unittest.mock import patch

from sandboxed_agent_mcp.provider_env import child_environ, validate_provider


class ProviderEnvTests(unittest.TestCase):
    def test_validate_provider(self):
        self.assertEqual(validate_provider("Claude"), "claude")
        with self.assertRaises(ValueError):
            validate_provider("azure")

    def test_openrouter_sets_anthropic_proxy_env(self):
        parent = {"HOME": "/tmp", "OPENROUTER_API_KEY": "sk-or-test"}
        env = child_environ(parent, "openrouter")
        self.assertEqual(env["ANTHROPIC_BASE_URL"], "https://openrouter.ai/api")
        self.assertEqual(env["ANTHROPIC_AUTH_TOKEN"], "sk-or-test")
        self.assertEqual(env["ANTHROPIC_API_KEY"], "")

    def test_openrouter_requires_key(self):
        with self.assertRaises(ValueError):
            child_environ({"HOME": "/tmp"}, "openrouter")

    def test_claude_strips_proxy_vars(self):
        parent = {
            "ANTHROPIC_BASE_URL": "https://openrouter.ai/api",
            "ANTHROPIC_AUTH_TOKEN": "x",
            "ANTHROPIC_API_KEY": "ak",
            "HOME": os.path.expanduser("~"),
        }
        with patch(
            "sandboxed_agent_mcp.provider_env.claude_cli_logged_in",
            return_value=False,
        ):
            env = child_environ(parent, "claude")
        self.assertNotIn("ANTHROPIC_BASE_URL", env)
        self.assertNotIn("ANTHROPIC_AUTH_TOKEN", env)
        self.assertEqual(env["ANTHROPIC_API_KEY"], "ak")

    def test_claude_prefers_oauth_token_over_api_key(self):
        parent = {
            "ANTHROPIC_API_KEY": "ak",
            "CLAUDE_CODE_OAUTH_TOKEN": "oauth-test",
        }
        env = child_environ(parent, "claude")
        self.assertNotIn("ANTHROPIC_API_KEY", env)
        self.assertEqual(env["CLAUDE_CODE_OAUTH_TOKEN"], "oauth-test")

    def test_claude_force_api_key(self):
        parent = {
            "ANTHROPIC_API_KEY": "ak",
            "CLAUDE_CODE_OAUTH_TOKEN": "oauth-test",
            "FORCE_ANTHROPIC_API_KEY": "1",
        }
        env = child_environ(parent, "claude")
        self.assertEqual(env["ANTHROPIC_API_KEY"], "ak")

    def test_claude_prefers_cli_login_over_api_key(self):
        parent = {"ANTHROPIC_API_KEY": "ak"}
        with patch(
            "sandboxed_agent_mcp.provider_env.claude_cli_logged_in",
            return_value=True,
        ):
            env = child_environ(parent, "claude")
        self.assertNotIn("ANTHROPIC_API_KEY", env)

    def test_openai_requires_key(self):
        with self.assertRaises(ValueError):
            child_environ({"HOME": "/tmp"}, "openai")

    def test_openai_keeps_openai_key(self):
        env = child_environ({"OPENAI_API_KEY": "sk-test"}, "openai")
        self.assertEqual(env["OPENAI_API_KEY"], "sk-test")
        self.assertNotIn("ANTHROPIC_BASE_URL", env)


if __name__ == "__main__":
    unittest.main()