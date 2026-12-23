import redis
import json
client=redis.Redis(
  host="localhost",
  port=6379,
  decode_responses=True
)
def get_history(session_id):
  history=client.get(session_id)
  if history:
    return json.loads(history)
  return []

def save_message(session_id,role,message):
  history=get_history(session_id)
  history.append({
    "role":role,
    "content":message
  })
  client.set(
    session_id,
    json.dumps(history),
    ex=86400
  )