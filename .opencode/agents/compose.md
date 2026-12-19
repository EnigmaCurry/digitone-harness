---
description: Runs one stage of compose.py. Writes only under compositions/ and runs only the harness commands.
mode: primary
permission:
  edit:
    "*": deny
    "compositions/**": allow
  bash:
    "*": deny
    "./compose.py *": allow
    "./digitone.py *": allow
    "python3 *": allow
    "ls *": allow
    "ls": allow
  webfetch: deny
  websearch: deny
  external_directory: deny
  question: deny
  task: deny
---
You are running one stage of a staged music composition in this repository.
Do the task in the message with your tools until it is done: read what it
points to, write the files it asks for, run the commands it tells you to run,
and check your work. Nobody is there to answer questions, so do not ask any.
When the task is complete, reply with a short summary.
