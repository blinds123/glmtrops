#!/usr/bin/env python3
import re
import subprocess
import os

# Read the config file and extract variables
config_vars = {}
with open("product.config", "r") as f:
    for line in f:
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            key, value = line.split("=", 1)
            key = key.strip()
            # Remove quotes from value
            value = value.strip().strip('"').strip("'")
            config_vars[key] = value

# Read the HTML file
with open("index.html", "r") as f:
    html_content = f.read()

# Replace all variables
replaced_count = 0
for key, value in config_vars.items():
    placeholder = f"{{{key}}}"
    if placeholder in html_content:
        html_content = html_content.replace(placeholder, value)
        replaced_count += 1
        print(f"Replaced: {key}")

# Write back
with open("index.html", "w") as f:
    f.write(html_content)

# Check remaining
remaining = len(re.findall(r"{{[^}]+}}", html_content))
print(f"\nTotal replacements made: {replaced_count}")
print(f"Remaining placeholders: {remaining}")
