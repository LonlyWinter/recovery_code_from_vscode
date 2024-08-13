# %%
import json
import os
# %%
dir_history = os.path.join(
    os.environ["HOME"],
    ".vscode-server",
    "data",
    "User",
    "History"
)
dir_history = "/root/History"
dir_result = "result3"
# %%
file_all = tuple(map(
    lambda d: os.path.join(dir_history, d, "entries.json"),
    os.listdir(dir_history)
))
# %%
for file_single in file_all:
    print(file_single, end=" ")

    if not os.path.exists(file_single):
        print("Pass")
        continue

    with open(file_single) as f:
        data_single = json.load(f)
    
    file_path = data_single['resource'].split(os.environ["HOME"], 1)[1][1:]
    
    file_logs = data_single['entries']
    file_logs.sort(key=lambda d: d['timestamp'])
    file_logs = tuple(filter(
        lambda d: os.path.exists(os.path.join(os.path.dirname(file_single), d['id'])),
        file_logs
    ))[-1]['id']
    
    file_logs_raw = os.path.join(os.path.dirname(file_single), file_logs)
    with open(file_logs_raw) as f:
        data_temp = f.read()
    
    file_logs_now = os.path.join(dir_result, file_path)
    os.makedirs(os.path.dirname(file_logs_now), exist_ok=True)
    with open(file_logs_now, "w") as f:
        f.write(data_temp)
    
    print("Done")
# %%