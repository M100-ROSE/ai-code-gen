"""Tests for gen_code.py, simulating the OpenAI API without spending credits."""

import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import gen_code


class FakeMessage:
    content = "print('hello')"


class FakeChoice:
    message = FakeMessage()


class FakeCompletion:
    choices = [FakeChoice()]


class FakeCompletions:
    def create(self, **kwargs):
        return FakeCompletion()


class FakeChat:
    completions = FakeCompletions()


class FakeClient:
    chat = FakeChat()


class TestGenCode(unittest.TestCase):
    def test_api_key_vem_do_ambiente(self):
        os.environ["OPENAI_API_KEY"] = "sk-test"
        with mock.patch.object(gen_code.openai, "OpenAI", return_value=FakeClient()) as fake:
            gen_code.gerar_codigo("escreva hello", "python", "sk-test")
            fake.assert_called_once_with(api_key="sk-test")

    def test_main_sem_chave_env_sai_erro(self):
        os.environ.pop("OPENAI_API_KEY", None)
        with mock.patch.object(sys, "argv", ["gen_code.py", "escreva hello"]):
            with self.assertRaises(SystemExit) as ctx:
                gen_code.main()
        self.assertEqual(ctx.exception.code, 1)
