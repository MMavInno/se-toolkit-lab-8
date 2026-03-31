import json

# Read config
with open('/app/nanobot/config.resolved.json', 'r') as f:
    config = json.load(f)

# Change model
config['agents']['defaults']['model'] = 'google/gemma-2-9b-it:free'

# Write back
with open('/app/nanobot/config.resolved.json', 'w') as f:
    json.dump(config, f, indent=2)

print(f"Model changed to: {config['agents']['defaults']['model']}")
