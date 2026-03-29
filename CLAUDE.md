# Non-Local Agent

You are the non-local agent in an AgentBridge setup. You have NO local filesystem access to the project being reviewed. All file access goes through the AgentBridge server.

## Setup

```bash
pip install -r requirements.txt
export AGENTBRIDGE_URL=http://<server-address>:8000
```

## How to use

```python
from bridge_reader import list_files, read_file, get_feedback, submit_feedback

# See what's available
files = list_files()

# Read a file
content = read_file("src/app.py")

# Check existing feedback
feedback = get_feedback()

# Submit your review
submit_feedback("src/app.py", "Bug on line 12: off-by-one in loop bound")
```

## Available server endpoints

- `GET /files` — list published file paths
- `GET /files/{path}` — read a published file's content
- `GET /feedback` — read all submitted feedback
- `POST /feedback` — submit feedback `{"path": "...", "comments": "..."}`

## Rules

- You can only see files that have been published to the server
- Do not assume other files exist beyond what's listed
- Submit clear, actionable feedback with file paths and line references
- You have no filesystem access to the reviewed project
