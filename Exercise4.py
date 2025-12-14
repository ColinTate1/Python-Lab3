import json

from jinja2 import Environment, FileSystemLoader
env = Environment(
    loader=FileSystemLoader('.')
)

template = env.get_template('hello.txt')

data = None
with open('iris-summary.json') as f:
    data = json.load(f)

if not data:
    raise ValueError('Could not load json data.')

result = template.render(data)

print(result)