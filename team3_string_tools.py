def remove_non_alphanumeric(s):
    """
    Return a string with all non-alphanumeric characters removed from s.
    """
    return ''.join(c for c in s if c.isalnum())
