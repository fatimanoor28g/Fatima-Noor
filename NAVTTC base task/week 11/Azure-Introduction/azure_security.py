import os

# Check whether Azure credentials are configured
required_variables = [
    "VISION_ENDPOINT",
    "VISION_KEY",
    "LANGUAGE_ENDPOINT",
    "LANGUAGE_KEY",
    "SPEECH_KEY",
    "SPEECH_REGION"
]

print("AZURE SECURITY CHECK")

for variable in required_variables:

    value = os.getenv(variable)

    if value:
        print(f"{variable}: Configured")
    else:
        print(f"{variable}: Not configured")

print("\nSecurity Rules:")
print("1. Never hardcode API keys.")
print("2. Never upload secrets to GitHub.")
print("3. Use environment variables.")
print("4. Give access only to authorized users.")
print("5. Rotate exposed credentials.")