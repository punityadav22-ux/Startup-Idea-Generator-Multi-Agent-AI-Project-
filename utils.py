import re, os
def safe_filename(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9-_. ]", "", s)
    return s.strip().replace(' ', '_')

def downloads_folder():
    home = os.path.expanduser('~')
    dl = os.path.join(home, 'Downloads')
    if os.path.exists(dl):
        return dl
    return os.getcwd()