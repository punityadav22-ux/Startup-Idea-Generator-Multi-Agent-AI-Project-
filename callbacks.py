# callbacks.py
import os, time, json
LOG_PATH = os.path.join('logs', 'agent.log')
os.makedirs('logs', exist_ok=True)

def log_event(agent: str, event: str, payload=None, level='INFO'):
    record = {'ts': time.strftime('%Y-%m-%d %H:%M:%S'), 'level': level, 'agent': agent, 'event': event, 'payload': payload}
    with open(LOG_PATH, 'a', encoding='utf-8') as f:
        f.write(json.dumps(record, ensure_ascii=False) + '\n')

def a2a_message(sender: str, receiver: str, mtype: str, content: dict):
    msg = {'sender': sender, 'receiver': receiver, 'type': mtype, 'content': content}
    log_event('A2A', f'{sender} -> {receiver} [{mtype}]', msg)
    return msg
