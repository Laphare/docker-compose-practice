def clean_names(names):
    cleaned = []
    for name in names:
        cleaned.append(name.strip().title())
    return cleaned