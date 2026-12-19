import unittest
from xml.etree import ElementTree as ET

from lgchannelsepgmaker import xmltv_bytes


class XMLTVBytesTests(unittest.TestCase):
    def test_escapes_xml_metacharacters_and_removes_illegal_controls(self):
        data = {
            'language': 'en',
            'channels': [{
                'id': 'channel&1',
                'name': 'News <Live>',
                'logo': 'https://example.test/logo?a=1&b=2',
                'programmes': [{
                    'start': 0,
                    'stop': 60,
                    'title': 'Show \x01 & more',
                    'description': 'Description \x0b',
                    'category': 'News',
                    'image': 'https://example.test/poster.png',
                    'rating': 'TV-14',
                }],
            }],
        }

        payload = xmltv_bytes(data)
        root = ET.fromstring(payload)

        channel = root.find('channel')
        programme = root.find('programme')
        self.assertEqual(channel.attrib['id'], 'channel&1')
        self.assertEqual(channel.find('display-name').text, 'News <Live>')
        self.assertEqual(programme.find('title').text, 'Show \ufffd & more')
        self.assertEqual(programme.find('desc').text, 'Description \ufffd')
        self.assertEqual(channel.find('icon').attrib['src'],
                         'https://example.test/logo?a=1&b=2')


if __name__ == '__main__':
    unittest.main()
