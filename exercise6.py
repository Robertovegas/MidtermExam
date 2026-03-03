def is_valid_url(url):
    """
    Checks if the passed parameter is a valid URL or not.
    """

    # Check if url is empty
    if url == "":
        return False

    # Check if it starts with http:// or https://
    if not (url.startswith("http://") or url.startswith("https://")):
        return False

    # Remove the protocol (http:// or https://)
    if url.startswith("https://"):
        domain = url[8:]  # Remove "https://"
    else:
        domain = url[7:]  # Remove "http://"

    # Check if domain is empty
    if domain == "":
        return False

    # Check if domain contains a space
    if " " in domain:
        return False

    # Check if domain has at least one dot
    if "." not in domain:
        return False

    # Split by dot to check the parts
    parts = domain.split(".")

    # Must have at least 2 parts (like "google.com")
    if len(parts) < 2:
        return False

    # Check each part is not empty
    for part in parts:
        if part == "":
            return False

    # Check if the last part (extension like .com) has at least 2 characters
    last_part = parts[len(parts) - 1]
    if len(last_part) < 2:
        return False

    # If all checks pass, it's a valid URL
    return True

# Test cases
test_urls = [
    "https://www.google.com",
    "http://github.com",
    "https://robertovegas.github.io",
    "www.google.com",
    "https://",
]

for url in test_urls:
    result = is_valid_url(url)
    status = "VALID" if result else "INVALID"
    print(f"{status}: {url}")
