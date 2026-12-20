"""Fix each independent challenge; explain the cause (5 marks each)."""

def challenge_1(ticket, history=[]):
    # Each call without a supplied history must have independent storage.
    history.append(ticket)
    return history

def challenge_2(values):
    # Return integers for valid numeric strings; skip invalid strings only.
    try:
        return [int(v) for v in values]
    except ValueError:
        return []

def challenge_3(records):
    # Return IDs of open records. Missing status should be treated as unknown.
    return [r['ticket_id'] for r in records if r['status'] == 'open']

def challenge_4(path):
    # Return file text; missing files return None; other errors propagate.
    try:
        with open(path, encoding='utf-8') as f:
            return f.read()
    except Exception:
        return None
