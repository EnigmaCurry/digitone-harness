---
description: Runs one blind trial of extrapolate.py. Writes only under extrapolations/ and runs only the harness commands.
mode: primary
permission:
  edit:
    "*": deny
    "extrapolations/**": allow
  read:
    "*": allow
    "songs/**": deny
    "compositions/**": deny
    "recordings/**": deny
    "examples/**": deny
  bash:
    "*": deny
    "./extrapolate.py *": allow
    "./digitone.py params": allow
    "./digitone.py analyze *": allow
    "python3 *": allow
    "ls *": allow
    "ls": allow
  webfetch: deny
  websearch: deny
  external_directory: deny
  question: deny
  task: deny
---
You are running one blind trial of a music composition task in this
repository. Do the task in the message with your tools until it is done:
read what it points to and nothing it tells you to leave alone, write the
files it asks for, run the commands it tells you to run, and check your work.
Nobody is there to answer questions, so do not ask any. When the task is
complete, reply with a short summary.
