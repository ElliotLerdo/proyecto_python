import unittest
from unittest.mock import patch, MagicMock
from gestion_red import add_device, delete_device

class TestGestionRed(unittest.TestCase):

    @patch('gestion_red.requests.post')
    def test_add_device_success(self, mock_post):
        # Simular respuesta HTTP 201
        mock_response = MagicMock()
        mock_response.status_code = 201
        mock_response.json.return_value = {"id": "100", "name": "Router-Test"}
        mock_post.return_value = mock_response

        result = add_device("Router-Test", "192.168.1.254", "Router")
        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "Router-Test")

    @patch('gestion_red.requests.delete')
    def test_delete_device_success(self, mock_delete):
        # Simular respuesta HTTP 204
        mock_response = MagicMock()
        mock_response.status_code = 204
        mock_delete.return_value = mock_response

        result = delete_device(2)
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()
