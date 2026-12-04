---
name: connect-della
description: Open or verify a Duo-authenticated SSH session to Princeton's Della cluster and then run commands, push code, submit, monitor, and collect SLURM jobs through it, for whatever project folder is open. Use this whenever the user wants anything run on Della or "the cluster", wants to submit, check, or cancel jobs, asks about the queue, wants files or results pulled back from scratch, or says /connect-della, even if they do not mention SSH or Duo. Also use it when a della.sh command times out, since that means the session is gone.
---

# Connect to Della and work there

Della demands a Duo approval on every SSH login, so the bundled `scripts/della.sh` keeps one
authenticated session open in a terminal tab and relays every later command through it (its header
explains the mechanism and lists the commands). Your job here: get that session up with exactly one
Duo prompt for the user, confirm it works, then do the cluster work they asked for.

Run every command below from the project root in the Bash tool, with
`DELLA="$HOME/.claude/skills/connect-della/scripts/della.sh"`. If the project has its own
`slurm/della.sh` with the same interface, prefer it: it may add project commands such as a `submit`
chain, and it keeps the session state where that project expects it. Run della.sh commands
one after another, never as parallel tool calls: they share one remote shell and one output log. The
script holds a lock per session so a second call waits for the first, but a parallel call still just
sits there until the first finishes or the timeout trips.

## 1. Check the network and the mapping

```bash
timeout 10 bash -c 'cat < /dev/null > /dev/tcp/della.princeton.edu/22' && echo reachable || echo unreachable
bash "$DELLA" info
```

`unreachable` means the laptop is off campus without GlobalProtect. Only the user can connect the VPN
(their credentials and Duo), so ask them to and stop until they confirm.

**Every project lives under `/scratch/gpfs/MARAVELIAS/Harshit` on Della.** This is the user's standing
rule: never create, push to, or work in a folder outside it (not the home directory, not another
group member's space), and the script refuses any other location. `info` prints the folder the project
maps to: a `.della` file in the project root naming a subfolder of that base, else
`<base>/<folder name, lower-case, spaces as dashes>`. For a project that has never been on Della,
confirm the subfolder name with the user before pushing; a one-line `.della` file pins it. (The script
also honours `DELLA_REMOTE_DIR`, but MSYS mangles POSIX paths in environment variables on Windows, so
prefer the file.)

## 2. Reuse a live session if there is one

`info` says `session: alive` or `none`, and whether this project's connect process is still running.
Alive: skip to step 4. None but a connect process running: its tab died or the remote shell stalled;
clear it with this project's own cleanup, which stops only the processes that connect recorded:

```bash
bash "$DELLA" cleanup
```

Never hunt for relay processes with `ps` and kill them by name: other projects may have live Della
sessions in other windows, and each one cost the user a Duo approval.

## 3. Open the session (the one Duo prompt)

The session must run in a real terminal the user can see, because the Duo login happens there. In the
Claude desktop app, open a terminal tab with `mcp__terminal__run_in_terminal`, title "della session",
in the project folder, with this command (forward slashes; the anaconda MSYS bash is required because
the Windows OpenSSH client cannot run the relay):

```
& 'C:\Users\hv0085\AppData\Local\anaconda3\Library\usr\bin\bash.exe' C:/Users/hv0085/.claude/skills/connect-della/scripts/della.sh connect
```

Without that tool (VS Code extension, plain CLI), do not start the relay as a background process:
give the user the same command prefixed with `cd "<project folder>";` to paste into their own
PowerShell terminal, and ask them to say when they have approved Duo. Then continue with the check
below exactly as if you had opened the tab yourself.

Tell the user in one line to approve the Duo push on their phone. The prompt text does not render in
the terminal; Della sends the push automatically and the session authenticates once it is approved.
Pushes expire after about a minute, so check promptly, up to three times:

```bash
sleep 15; DELLA_TIMEOUT_S=40 bash "$DELLA" status
```

If it never answers, the push probably expired: run `bash "$DELLA" cleanup`, close the tab you opened
with `mcp__terminal__stop_terminal_tab` (close: true), say so, and offer to open a fresh one.

## 4. Do the work

The session is a login shell in the project folder on Della. Report the login node and the queue, then:

| Task | Command |
|---|---|
| Project files to Della (skips .git, venvs, outputs, results, slurm_logs) | `DELLA_TIMEOUT_S=300 bash "$DELLA" push` |
| Any shell command there | `bash "$DELLA" run '<command>'` |
| Something needing modules or conda | `bash "$DELLA" run 'module load anaconda3/2025.12 && conda activate <env> && ...'` |
| Submit a job | `bash "$DELLA" run 'sbatch <script>.sbatch'` |
| Cancel a job or array | `bash "$DELLA" run 'scancel <id>'` |
| Your jobs over the last two days, or given ids | `bash "$DELLA" jobs [id,id,...]` |
| Small folders back to this machine | `bash "$DELLA" pull <path relative to the project>` |

Push before submitting, so the cluster runs the code the user is looking at, and report job ids after
every submission. SLURM can email the user at the end of a job with `--mail-type=END
--mail-user=$USER@princeton.edu`; delivery to the Princeton inbox is confirmed, but no connector here
can read that inbox, so completion is seen through `jobs` or when the user says the mail arrived.

Waiting for jobs: do not block in a loop. Schedule check-ins every 30 to 60 minutes, run `jobs` at
each one, and ask the app to keep the machine awake while a run is in progress. If a check-in finds
the session gone, the jobs are unaffected; tell the user and ask for one reconnect (step 3) when they
want results. Bulk transfers do not belong in the relay, which moves about 0.2 MB/s: `pull` refuses
anything over 50 MB and prints the `scp -r della:<remote path> <local folder>` command for the user
to run in a terminal (one more Duo approval; rsync is not installed on this laptop).

## Pitfalls

- Della compute nodes have no internet access; login nodes do. Login nodes are for light work only.
- `run` waits up to `DELLA_TIMEOUT_S` seconds (default 600); raise it for long foreground commands.
- A command with unbalanced quotes leaves the remote shell waiting and every later call times out.
  Recover with Ctrl-C in the tab (or `cleanup`) and reconnect.
- `pull` extracts relative to the project root and overwrites what is there; check the target first.
- The connect tab shows each output line cut to 200 characters; the full text is in
  `~/.della/<project>/output`.
