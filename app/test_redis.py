from memory import client

client.set("test", "Hello Redis")

print(client.get("test"))