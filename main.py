import redis

# -------------------------------
# 1. Connect to Redis
# -------------------------------
client = redis.Redis(
    host="11.0.207.17",
    port=6379,
    db=0,
    decode_responses=True  # return strings instead of bytes
)

# Test connection
try:
    client.ping()
    print("Connected to Redis!")
except redis.ConnectionError:
    print("Failed to connect!")
    exit()

# -------------------------------
# 2. Initialize a key
# -------------------------------
client.set("counter", 0)
print("Initial counter value:", client.get("counter"))

# -------------------------------
# 3. Define a Redis "function" using Lua
# This function increments a key by a given value
# -------------------------------
lua_increment = """
-- KEYS[1] is the key
-- ARGV[1] is the increment amount
return redis.call('INCRBY', KEYS[1], ARGV[1])
"""

# -------------------------------
# 4. Call the "function"
# -------------------------------
result = client.eval(lua_increment, 1, "counter", 10)
print("Counter after function call:", result)

# Call again
result = client.eval(lua_increment, 1, "counter", 5)
print("Counter after second call:", result)

# -------------------------------
# 5. Another example: GET and SET as a function
# -------------------------------
lua_getset = """
local key = KEYS[1]
local newValue = ARGV[1]
local oldValue = redis.call('GET', key)
redis.call('SET', key, newValue)
return oldValue
"""

previous = client.eval(lua_getset, 1, "counter", "100")
print("Previous counter value before getset:", previous)
print("Counter now:", client.get("counter"))

print("Done!")
