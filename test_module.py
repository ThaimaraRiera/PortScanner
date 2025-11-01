import unittest
from port_scanner import get_open_ports

class BasicTests(unittest.TestCase):
    def test_invalid_hostname(self):
        self.assertEqual(get_open_ports("invalid_host_@@@", [1, 10]), "Error: Invalid hostname")

    def test_invalid_ip(self):
        self.assertEqual(get_open_ports("999.999.999.999", [1, 10]), "Error: Invalid IP address")

    def test_return_types(self):
        result = get_open_ports("localhost", [1, 10])
        self.assertTrue(isinstance(result, list) or isinstance(result, str))

if __name__ == '__main__':
    unittest.main()
