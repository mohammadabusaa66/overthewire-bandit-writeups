# OverTheWire Bandit write-ups (Levels 0–33)

Step-by-step notes for all 34 levels of [Bandit](https://overthewire.org/wargames/bandit/), the free OverTheWire game that teaches the Linux command line. Written for complete beginners. **No passwords inside.**

> [!NOTE]
> **Status:** all 34 pages are finished. Each level was solved on the live game server, and its page was checked against the real output, on 29 December 2026. Videos exist for Levels 0 to 5 so far.

## Why these notes

A command alone does not teach much. So each page gives you six things:

1. **The goal**, in one sentence.
2. **The idea**, in plain words, for someone who has never used Linux.
3. **How we think about it**: the reasoning, step by step.
4. **The commands**, ready to copy.
5. **What you see** on the screen when it works.
6. **Why it works**, and the one thing to remember.

## Start here

You need a terminal with the `ssh` command. macOS and most Linux systems have it already. On Windows 10 or 11, open PowerShell and type `ssh`. If Windows cannot find the command, search the Start menu for "Optional features" and add **OpenSSH Client** ([Microsoft's guide](https://learn.microsoft.com/windows-server/administration/openssh/openssh_install_firstuse)).

```bash
ssh bandit0@bandit.labs.overthewire.org -p 2220
```

The first time, SSH asks `Are you sure you want to continue connecting (yes/no/[fingerprint])?`. Type `yes`. Then type the Level 0 password from the [official Level 0 page](https://overthewire.org/wargames/bandit/bandit0.html). Nothing shows while you type it. When you see `bandit0@bandit:~$`, you are in. Now open [Level 0](levels/00.md) and go on from there.

Each level gives you the password for the next one. Keep your passwords in your own notes: the game does not save them for you.

## Levels

| # | Level | Main tools | Video |
|---|-------|------------|-------|
| 0 | [Log in over SSH](levels/00.md) | `ssh` | [Watch](https://youtu.be/eYjpBfRGic0) |
| 1 | [A file called readme](levels/01.md) | `ls, cat` | [Watch](https://youtu.be/o9JVEPelHhc) |
| 2 | [A file named -](levels/02.md) | `cat` | [Watch](https://youtu.be/SlBd9O-ALWY) |
| 3 | [Spaces and dashes in a filename](levels/03.md) | `cat, quotes, ./` | [Watch](https://youtu.be/MNIk5XHxroA) |
| 4 | [A hidden file](levels/04.md) | `ls -a, cat` | [Watch](https://youtu.be/WQpX07-FXE8) |
| 5 | [The only readable file](levels/05.md) | `file, cat, *` | [Watch](https://youtu.be/fwsQoxoXEk4) |
| 6 | [Search by size and type](levels/06.md) | `find, file, cat` |  |
| 7 | [Search the whole server](levels/07.md) | `find, 2>/dev/null` |  |
| 8 | [A word inside a big file](levels/08.md) | `grep` |  |
| 9 | [The only line that is unique](levels/09.md) | `sort, uniq` |  |
| 10 | [A readable string after === signs](levels/10.md) | `strings, grep` |  |
| 11 | [Base64](levels/11.md) | `base64` |  |
| 12 | [ROT13](levels/12.md) | `tr` |  |
| 13 | [Many layers of compression](levels/13.md) | `xxd, file, gunzip, bunzip2, tar` |  |
| 14 | [Log in with an SSH key](levels/14.md) | `scp, chmod, ssh -i` |  |
| 15 | [Send text to a port](levels/15.md) | `nc` |  |
| 16 | [Send it over TLS](levels/16.md) | `openssl s_client` |  |
| 17 | [Find the right port](levels/17.md) | `nmap, openssl s_client` |  |
| 18 | [The only changed line](levels/18.md) | `diff` |  |
| 19 | [A shell that logs you out](levels/19.md) | `ssh with a command` |  |
| 20 | [A setuid helper](levels/20.md) | `setuid, ./` |  |
| 21 | [Talk to your own listener](levels/21.md) | `nc -l, &` |  |
| 22 | [A scheduled job writes a file](levels/22.md) | `cron` |  |
| 23 | [A job that names its file by a hash](levels/23.md) | `cron, md5sum, cut` |  |
| 24 | [Write your own script for a job](levels/24.md) | `cron, bash script, chmod` |  |
| 25 | [Brute-force a 4-digit PIN](levels/25.md) | `for loop, nc, grep` |  |
| 26 | [Break out of a pager](levels/26.md) | `ssh -i, more, vi` |  |
| 27 | [Another setuid helper](levels/27.md) | `setuid` |  |
| 28 | [Git: read the repository](levels/28.md) | `git clone` |  |
| 29 | [Git: read the history](levels/29.md) | `git log -p` |  |
| 30 | [Git: look at other branches](levels/30.md) | `git branch -a, git switch` |  |
| 31 | [Git: a hidden tag](levels/31.md) | `git tag, git show` |  |
| 32 | [Git: push a file](levels/32.md) | `git add -f, git commit, git push` |  |
| 33 | [Escape the uppercase shell](levels/33.md) | `$0` |  |

All videos in order: [OverTheWire Bandit playlist](https://www.youtube.com/playlist?list=PLGVLDzSZj9Hc) on the channel [Ping & Protect](https://www.youtube.com/@pingandprotect).

## How to think about any level

A simple routine works for almost every level:

1. **Read the goal slowly.** It usually names the file, the property, or the trick.
2. **Note what you're given**: a filename, a size, a port, a key, a repo.
3. **Match it to a tool.** "inside a file" → `grep`; "which type" → `file`; "search everywhere" → `find`; "a port" → `nc`; "encrypted port" → `openssl s_client`; "a repo" → `git`.
4. **Run it, then check** that the output makes sense before you use it.
5. **Keep your own notes.** The game does not save your passwords, and they change from time to time.

## What is not here

- **No passwords and no keys.** The [OverTheWire rules](https://overthewire.org/rules/) allow write-ups but ask everyone to leave the credentials out. You run the commands and get your own.
- **Nothing after Level 33.** It is the last level that exists today.
- **Not official.** These are learning notes. The game belongs to OverTheWire.

> [!TIP]
> If your screen shows something different (another file name such as `-file07`, another line number such as `42c42`, another port), the game has changed since 29 December 2026. The method on the page still works: read your own output and use the name or number that you see.

## Other series

- [CTFlearn writeups](https://github.com/pingandprotect/ctflearn-writeups): easy forensics, steganography and web challenges, solved step by step.
- [DVWA writeups](https://github.com/pingandprotect/dvwa-writeups): the Damn Vulnerable Web Application, solved level by level with the secure fix for each.
- [LLM Red-Teaming CTF writeups](https://github.com/pingandprotect/llm-red-teaming-ctf-writeups): 20 levels of prompt injection against AI models, for beginners.

## Credit

The game is made by [OverTheWire](https://overthewire.org/) and it is free. If it helps you, please [donate to them](https://overthewire.org/information/donate.html).

The notes in this repository are under the [MIT licence](LICENSE).
