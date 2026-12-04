# Work on Princeton's Della cluster from this machine with one Duo prompt per session instead of one
# per command. Della requires Duo on every SSH login (an SSH key only replaces the password), and SSH
# multiplexing does not work under MSYS2 (no file-descriptor passing). So `connect` keeps one ordinary
# Duo-authenticated SSH session open whose stdin is a local command file: `run` appends a command, the
# remote shell runs it, and its output lands in a local log that `run` prints once the end marker
# arrives. Nothing is installed or left running on Della; it is one interactive session left open.
#
# Run it from the project root. Everything on Della lives under /scratch/gpfs/MARAVELIAS/Harshit (the
# user's rule; the script refuses any other location). The project maps to a folder there, in this
# order: $DELLA_REMOTE_DIR, a `.della` file in the project root holding the path, else
# <base>/<folder name, lower-case, spaces as dashes>. Each project has its own state in ~/.della/<name>/.
#   bash della.sh info                      # project, remote folder, state folder, session alive?
#   bash della.sh connect                   # in a visible terminal: answer Duo once, leave it running
#   bash della.sh status                    # session alive? plus your queue
#   bash della.sh run 'squeue -u $USER'     # any command, from the project folder on Della (login shell)
#   bash della.sh run 'module load anaconda3/2025.12 && conda activate myenv && python x.py'
#   bash della.sh jobs [ids]                # sacct: tally of your jobs over the last two days, or the ids
#   bash della.sh push                      # project files -> Della (not .git, venvs, outputs, results, logs)
#   bash della.sh pull outputs/summary      # small folders back; bulk transfers: scp/rsync with one Duo
#   bash della.sh disconnect
#   bash della.sh cleanup                  # stop this project's relay processes after its tab died
# `run` waits up to DELLA_TIMEOUT_S (default 600) seconds. A command with unbalanced quotes stalls the
# remote shell; recover with Ctrl-C in the connect window and `connect` again. The connect window shows
# each output line cut to 200 characters (a multi-megabyte line killed the terminal once); the full
# text is in the state folder's `output` file.
set -euo pipefail
REMOTE_HOST="della"
REMOTE_BASE="/scratch/gpfs/MARAVELIAS/Harshit"
PROJECT_DIR="$(pwd -P)"
PROJECT_NAME="$(basename "$PROJECT_DIR" | tr 'A-Z ' 'a-z-')"
if [ -n "${DELLA_REMOTE_DIR:-}" ]; then REMOTE_DIR="$DELLA_REMOTE_DIR"
elif [ -f .della ]; then REMOTE_DIR="$(head -n 1 .della)"
else REMOTE_DIR="$REMOTE_BASE/$PROJECT_NAME"; fi
case "$REMOTE_DIR" in
  "$REMOTE_BASE"/?*) ;;
  *) echo "della.sh: remote folder must be inside $REMOTE_BASE, got '$REMOTE_DIR'" >&2; exit 1 ;;
esac
STATE="$HOME/.della/$PROJECT_NAME"   # commands: stdin of the session; output: its stdout+stderr
COMMANDS="$STATE/commands"
OUTPUT="$STATE/output"
TIMEOUT_S="${DELLA_TIMEOUT_S:-600}"
PULL_LIMIT_MB=50   # the relay moves about 0.2 MB/s; above this, copy with scp in the terminal instead
PUSH_EXCLUDES=(.git .venv venv node_modules __pycache__ '*.egg-info' .pytest_cache outputs results slurm_logs)

acquire_lock() {  # one command at a time per session: the remote shell and the output log are shared
    local owner
    for _ in $(seq $((TIMEOUT_S * 2))); do
        if mkdir "$STATE/lock" 2>/dev/null; then echo $$ > "$STATE/lock/pid"; return 0; fi
        owner="$(cat "$STATE/lock/pid" 2>/dev/null || true)"
        if [ -n "$owner" ] && ! kill -0 "$owner" 2>/dev/null; then rm -rf "$STATE/lock"; continue; fi
        sleep 0.5
    done
    echo "della.sh: another della.sh command has held the session for $TIMEOUT_S s (lock $STATE/lock)" >&2
    return 125
}

send() {  # run "$1" in a subshell of the session; print its output; return its exit status
    local status
    [ -f "$STATE/connect.pid" ] && kill -0 "$(cat "$STATE/connect.pid")" 2>/dev/null \
        || { echo "della.sh: no session for $PROJECT_NAME (bash della.sh connect)" >&2; return 124; }
    acquire_lock || return
    relay "$1" && status=0 || status=$?
    rm -rf "$STATE/lock"
    return "$status"
}

relay() {
    local id start marker
    id="$(date +%s%N)"
    start="$(wc -l < "$OUTPUT")"
    printf '( %s\n); printf "\n__DELLA_DONE__ %s %%s\n" "$?"\n' "$1" "$id" >> "$COMMANDS"
    for _ in $(seq $((TIMEOUT_S * 2))); do
        if marker="$(grep -a -n "^__DELLA_DONE__ $id " "$OUTPUT")"; then
            sed -n "$((start + 1)),$(( ${marker%%:*} - 1 ))p" "$OUTPUT"
            return "${marker##* }"
        fi
        sleep 0.5
    done
    echo "della.sh: no reply within $TIMEOUT_S s; is the session connected? (bash della.sh connect)" >&2
    return 124
}

case "${1:-}" in
  info)
    echo "project:   $PROJECT_DIR"
    echo "remote:    $REMOTE_HOST:$REMOTE_DIR"
    echo "state:     $STATE"
    if [ -f "$STATE/connect.pid" ] && kill -0 "$(cat "$STATE/connect.pid")" 2>/dev/null; then
        echo "connect:   process $(cat "$STATE/connect.pid") running"
    else
        echo "connect:   no process"
    fi
    if TIMEOUT_S=10 send 'hostname' >/dev/null 2>&1; then echo "session:   alive"; else echo "session:   none"; fi
    ;;
  connect)
    mkdir -p "$STATE"
    echo "$$" > "$STATE/connect.pid"   # this shell is the parent of the pipeline below; `cleanup` uses it
    echo "mkdir -p $REMOTE_DIR && cd $REMOTE_DIR" > "$COMMANDS"
    : > "$OUTPUT"
    echo "connecting to $REMOTE_HOST:$REMOTE_DIR: approve the Duo push, then leave this window open (Ctrl-C ends the session)"
    tail -n +1 -F "$COMMANDS" | ssh "$REMOTE_HOST" 'bash -ls 2>&1' | tee "$OUTPUT" | cut -c -200
    rm -f "$STATE/connect.pid"
    ;;
  cleanup)  # stop this project's relay processes, and only them, after its tab died or a command stalled
    [ -f "$STATE/connect.pid" ] || { echo "no connect process recorded for $STATE"; exit 0; }
    parent="$(cat "$STATE/connect.pid")"
    for winpid in $(ps -W | awk -v p="$parent" '{ if ($1 !~ /^[0-9]+$/) { $1 = ""; $0 = $0 } if ($1 == p || $2 == p) print $4 }'); do
        taskkill //PID "$winpid" //F >/dev/null 2>&1 && echo "stopped windows pid $winpid"
    done
    rm -f "$STATE/connect.pid"
    ;;
  disconnect)
    echo exit >> "$COMMANDS"
    echo "sent exit; press Ctrl-C in the connect window if it does not close"
    ;;
  status)
    TIMEOUT_S=20
    send 'hostname; squeue -u $USER'
    ;;
  run)
    shift; send "$*"
    ;;
  jobs)
    if [ -n "${2:-}" ]; then
        send "sacct -j '$2' -X -o JobID%16,JobName%18,State%14,Elapsed,ExitCode | head -60"
    else
        send 'sacct -u $USER -S now-2days -X -n -o JobName%18,State%22 | sort | uniq -c'
    fi
    ;;
  push)
    excludes=(); for e in "${PUSH_EXCLUDES[@]}"; do excludes+=(--exclude="$e"); done
    send "mkdir -p $REMOTE_DIR && base64 -d <<'__DELLA_TAR__' | tar -xzf - -C $REMOTE_DIR && echo pushed
$(tar "${excludes[@]}" -czf - . | base64 -w 76)
__DELLA_TAR__"
    ;;
  pull)
    shift
    [ $# -gt 0 ] || { echo "usage: bash della.sh pull <path relative to the project on Della>..."; exit 1; }
    size_mb="$(send "du -sm --total $* | tail -n 1 | cut -f 1" | tr -d '[:space:]')"
    if [ "${size_mb:-0}" -gt "$PULL_LIMIT_MB" ]; then
        echo "della.sh: $* is $size_mb MB, too much for the relay; copy it in the terminal instead (one Duo prompt):" >&2
        for path in "$@"; do echo "  scp -r $REMOTE_HOST:$REMOTE_DIR/$path \"$PROJECT_DIR/$(dirname "$path")\"" >&2; done
        exit 1
    fi
    send "set -o pipefail; tar -czf - $* | base64 -w 76" | tr -d '\r\n ' | base64 -d | tar -xzf - -C "$PROJECT_DIR"
    echo "pulled $* into $PROJECT_DIR"
    ;;
  *)
    echo "usage: bash della.sh info|connect|disconnect|cleanup|status|run <cmd>|jobs [ids]|push|pull <path>..."; exit 1
    ;;
esac
