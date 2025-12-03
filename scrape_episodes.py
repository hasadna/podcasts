import json
import subprocess
import xml.etree.ElementTree as ET

from data import rssxml


root = ET.fromstring(rssxml)


def download_item(item):
    guid = item.findtext('guid')

    data = {
        "guid": guid,
        "title": item.findtext('title'),
        "description": item.findtext('description'),
        "link": item.findtext('link'),
        "enclosure_url": item.find('enclosure').get('url'),
        "pubDate": item.findtext('pubDate'),
        "image": item.find('{http://www.itunes.com/dtds/podcast-1.0.dtd}image').get('href'),
    }
    subprocess.run(["wget", "-O", f"site/images/{guid}.jpg", data['image']])
    with open(f'metadata/{guid}.json', 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        # subprocess.run(['wget', '-O', f'hasadnapodcasts/{guid}.mp3', data['enclosure_url']])


for item in root.findall('channel/item'):
    download_item(item)