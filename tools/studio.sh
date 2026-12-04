#!/bin/bash
# Work area on the studio (in mark's home, NOT /opt/services; nothing here is deployed).
#   tools/studio.sh sync                    copy the code over and set up the Python environment
#   tools/studio.sh index                   copy the capture index files from the inventory folder
#   tools/studio.sh run <module> <args...>  e.g. run tsr.fetch prosperafrica   (runs attached; use start for long jobs)
#   tools/studio.sh start <log> <module> <args...>   same, detached, log in the work area
set -euo pipefail
HOST=studioj
W='~/tmp/usaid-three-sites'
INV='~/tmp/usaid-small-gov/inventory'
ENVV="cd $W && export TSR_DATA=\$HOME/tmp/usaid-three-sites/data TSR_CACHE=\$HOME/tmp/usaid-small-gov/inventory/cache"
case "${1:-}" in
  sync)
    ssh $HOST "mkdir -p $W"
    rsync -a --delete --exclude data --exclude public --exclude '*.log' --exclude serve --exclude .venv --exclude .git --exclude __pycache__ "$(dirname "$0")/../" $HOST:$W/
    ssh $HOST "cd $W && { [ -x .venv/bin/python ] || /opt/homebrew/bin/python3.12 -m venv .venv; } && .venv/bin/pip -q install -r requirements.txt" ;;
  index)
    ssh $HOST "mkdir -p $W/data/index && cd $INV && cp -p *.cdx.tsv $W/data/index/ && ls $W/data/index | wc -l" ;;
  run)
    shift; ssh $HOST "$ENVV && .venv/bin/python -m $*" ;;
  start)
    LOG=$2; shift 2; ssh $HOST "$ENVV && (nohup .venv/bin/python -m $* > $LOG 2>&1 < /dev/null &) ; sleep 2; echo started $*" ;;
  *) echo "usage: $0 sync|index|run|start"; exit 1 ;;
esac
