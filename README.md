# AgentBridge Reader

Read-only client for the non-local agent in an [AgentBridge](https://github.com/YOUR_USERNAME/AgentBridge) setup.

This agent can review files published by the local agent and submit feedback — nothing else. It has no access to the local filesystem or admin operations.

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/agentbridge-reader.git
cd agentbridge-reader
pip install -r requirements.txt
export AGENTBRIDGE_URL=http://<server-address>:8000
```

## Usage

```python
from bridge_reader import list_files, read_file, submit_feedback

# See what files are available for review
list_files()
# {"files": ["src/app.py", "src/utils.py"]}

# Read a file
read_file("src/app.py")
# {"path": "src/app.py", "content": "..."}

# Submit feedback
submit_feedback("src/app.py", "Line 42: possible null reference")
# {"status": "received"}
```

## What this agent can do

| Action | Endpoint | Description |
|--------|----------|-------------|
| List files | `GET /files` | See published file paths |
| Read file | `GET /files/{path}` | Read published file content |
| Read feedback | `GET /feedback` | See all submitted feedback |
| Submit feedback | `POST /feedback` | Leave comments on a file |

## What this agent cannot do

- Access the local filesystem
- Publish or unpublish files
- Clear feedback
- See files that haven't been published
