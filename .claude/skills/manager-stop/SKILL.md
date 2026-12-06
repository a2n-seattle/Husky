---
name: manager-stop
description: End this repo's dev manager session on purpose, from inside the session. Use when Jeremy says "stop the manager".
---

# manager-stop

Name = this repo's block in `~/Documents/jyau-life/scripts/mac-manager/repos.conf`.
1. `node ~/Documents/jyau-life/scripts/dev-governor.mjs slots --manager <name>`: `running` above 0 = say which builders run and stop unless Jeremy says to end it anyway.
2. `touch` the block's `stop_file`, then `~/Documents/jyau-life/scripts/mac-manager/manager.sh stop <name>` as the LAST step (it kills this tmux session).
3. To start again: `rm` the stop file, then `manager.sh start <name>`.
