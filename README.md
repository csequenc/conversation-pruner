# Conversation Pruner

Inspect a chat session and decide which turns the next Groq request should include. Use this CLI to compare responses before and after removing distracting context.

## Run locally

Install Python 3.10+ and set `GROQ_API_KEY` in your shell.

```sh
python -m pip install -r requirements.txt
python main.py
```

| Command | Effect |
| --- | --- |
| `/history` | Show timestamps, current indices and message previews |
| `/prune 2 3` | Remove two messages together. Invalid indices cancel the edit |
| `/undo` | Restore the last edit while preserving newer turns |
| `quit` | End the in-memory session |

After a gap of three hours or more, the next user turn includes a timing note. Pruning affects future requests only. Earlier requests have already reached Groq, and retained replies can repeat removed details. One undo snapshot lives in memory.

Run `python -m unittest test_history` offline.
