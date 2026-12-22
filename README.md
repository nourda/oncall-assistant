# On-call Assistant

# Python application, which after receiving an alert, reads the logs and searches the runbooks, suggest fixes and waits for an approval from a person on web.

# in development...

## Setup


### go to ~/projects
```bash
mkdir -p ~/projects/ && cd ~/projects/
```

### clone repo 
```bash
git clone https://github.com/nourda/oncall-assistant.git
```

### cd into the folder

```bash
cd ~/projects/oncall-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .

# check it, it should with .venv/bin/python
which python

```
