# Use this file to write your code
from xml.etree import ElementTree
import sys
import requests

url = 'https://weather.gc.ca/en/location/index.html?coords=44.649,-63.602'

try:
    result = requests.get(url)
    if result.status_code != 200:
        raise ConnectionError('Status code: {}'.format(result.status_code))

    #print(result.status_code, result.content)

    conditions_found = False

    tree = ElementTree.fromstring(result.content)

    for node in tree.itertext():
        print("test")
        if 'title' in node.tag:
            if 'Current Conditions' in node.text:
                print(node.text)
                conditions_found = True
                break
    if not conditions_found:
        raise ValueError('No weather conditions found')

except:
    print(sys.exc_info())