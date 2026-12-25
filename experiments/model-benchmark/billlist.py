import json; [print(c['name'],c['units'],c['unit_price']) for c in json.load(open('research/billed.json')).values() if any(k in c['name'] for k in('h3turbo','heygen','sd15','klingav','veolite'))]
