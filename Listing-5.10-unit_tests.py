import unittest
from unittest.mock import patch, MagicMock
import os
from openai import OpenAI

class TestOpenAICompletion(unittest.TestCase):
    def setUp(self):
        self.api_key = "Key-here"
        os.environ["OPENAI_API_KEY"] = self.api_key

    @patch('__main__.OpenAI')
    def test_chat_completion_create(self, mock_openai):
        # Create mock response object
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message.content = "test_text"
        
        # Setup mock client
        mock_client = MagicMock()
        mock_client.chat.completions.create.return_value = mock_response
        mock_openai.return_value = mock_client
        
        # Test the API call
        prompt_startphrase = "Suggest three names for a new pet salon business."
        client = OpenAI(api_key=self.api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt_startphrase}
            ],
            temperature=0.8,
            max_tokens=100
        )
        self.assertEqual(response.choices[0].message.content, "test_text")

    @patch('builtins.print')
    def test_print(self, mock_print):
        prompt_startphrase = "Suggest three names for a new pet salon business."
        responsetext = "test_text"
        print("Prompt:" + prompt_startphrase + "\nResponse:" + responsetext)
        mock_print.assert_called_with("Prompt:Suggest three names for a new pet salon business.\nResponse:test_text")

if __name__ == '__main__':
    unittest.main()