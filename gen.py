#!/usr/bin/env python3
# Builds the OverTheWire Bandit write-up repo. No passwords anywhere (OverTheWire rules).
# Each page: the idea (for beginners), how we think about it, steps, what you see, why, takeaway.
import pathlib, re
ROOT = pathlib.Path(__file__).parent
(ROOT/"levels").mkdir(exist_ok=True)

PLAYLIST = "https://www.youtube.com/playlist?list=PLGVLDzSZj9Hc"
CHECKED = "29 December 2026"   # the day every page was last run on the live server
VIDEOS = {0: "eYjpBfRGic0", 1: "o9JVEPelHhc", 2: "SlBd9O-ALWY", 3: "MNIk5XHxroA", 4: "WQpX07-FXE8", 5: "fwsQoxoXEk4"}   # level -> YouTube id, filled as each video goes live

CREDIT = ("> Game by **OverTheWire** — https://overthewire.org/wargames/bandit/ . "
          "Passwords are intentionally left out, as the [OverTheWire rules](https://overthewire.org/rules/) ask. "
          "If these notes help you and you can, [donate to OverTheWire](https://overthewire.org/information/donate.html).\n"
          f"> Checked on the live server on {CHECKED}. If your screen shows a different file name, line number or port, the game has changed since then. The method stays the same.")

# n: dict(title, goal, tools, idea, think[list], steps[list of (comment,command)], output, why, learned)
L = {
0: dict(title="Log in over SSH",
  goal="Log in to the game server as bandit0.",
  tools="ssh",
  idea=("A *server* is just a computer you reach over the internet. **SSH** (\"Secure Shell\") is the normal, "
        "encrypted way to log into one and type commands on it, as if you were sitting in front of it. "
        "You tell it three things: your **username**, the server's **address**, and a **port** — a numbered door. "
        "Most SSH uses port 22, but this game listens on port **2220**."),
  think=["Read the goal: it literally says \"log in over SSH\" and hands us the host, port, username and password. So this isn't a puzzle yet — it's learning the shape of one command.",
         "The shape is `ssh username@host -p port`. The `-p` picks the non-standard port.",
         "The first time only, SSH says it can't confirm the server's identity and asks `Are you sure you want to continue connecting (yes/no/[fingerprint])?`. That's normal for a server you've never visited: type `yes` and press Enter.",
         "When it asks for the password, nothing appears as you type. That's normal in a terminal — it's hiding it, not frozen."],
  steps=[("Connect on port 2220 (not the default 22)","ssh bandit0@bandit.labs.overthewire.org -p 2220"),
         ("When you're done with a level, leave the server","exit")],
  output="A long welcome text, then a shell prompt: `bandit0@bandit:~$`. You are now typing commands on the server.",
  why="SSH logs you into a remote machine over an encrypted connection. `-p` chooses the port. The bandit0 password is printed on the official Level 0 page.",
  learned="How to open a remote shell with `ssh`, and that ports are numbered doors on a machine."),

1: dict(title="A file called readme",
  goal="The password for the next level is in a file called `readme` in the home directory.",
  tools="ls, cat",
  idea=("When you log in you land in your **home directory** — your own folder on the server. "
        "Everything is a file. Two commands do almost everything here: **`ls`** *lists* what's in a folder, "
        "and **`cat`** *prints* a file's contents to the screen."),
  think=["First rule when you arrive somewhere new: look around. Run `ls` to see what files exist.",
         "The goal names the file: `readme`. So once we see it, we just read it with `cat readme`.",
         "The file prints a few lines of text. The password is at the end of the last line. We copy it to log in to the next level."],
  steps=[("See what is here","ls"),("Read the file","cat readme")],
  output="`ls` shows one file, `readme`. `cat readme` prints a short welcome text and a reminder to read the OverTheWire rules. The last line says `The password you are looking for is:` and then the password.",
  why="`ls` shows you what exists, `cat` shows you what's inside a file. These two are the foundation of everything else.",
  learned="`ls` to look, `cat` to read. Always look around first."),

2: dict(title="A file named -",
  goal="The password is in a file simply called `-`.",
  tools="cat",
  idea=("A filename can be almost any text — even a single dash `-`. The catch: many commands treat a lone `-` "
        "as a special instruction meaning \"read from the keyboard\" instead of \"open this file\"."),
  think=["If we try `cat -`, the terminal just sits there waiting — that's the clue (press **Ctrl+C** to get out). `cat` thinks `-` means \"type your input now\", not a filename.",
         "So we must make it unmistakably a *path* to a file. `./` means \"in this folder\".",
         "Therefore `./-` clearly points at the file named `-`, and `cat` reads it."],
  steps=[("A lone dash confuses commands, so give it a path","cat ./-")],
  output="`cat` prints the file's contents.",
  why="`cat` gives a lone `-` a special meaning. `./-` is a path, so `cat` can only read it as a file in the current directory.",
  learned="Use `./name` whenever a filename could be mistaken for a command option."),

3: dict(title="Spaces and dashes in a filename",
  goal="The password is in a file called `--spaces in this filename--`.",
  tools="cat, quotes, ./",
  idea=("This name has **two** problems. First, on the command line **spaces separate words**, so a name with spaces "
        "looks like several separate arguments. Second, the name **starts with dashes**, and commands read a word that "
        "starts with a dash as an *option* (like the `-l` in `ls -l`), not as a filename."),
  think=["If we type the name raw, the shell cuts it at every space. `cat` gets four pieces: `--spaces`, `in`, `this` and `filename--`. None of them is our file.",
         "Quotes fix the spaces: everything inside them stays one piece.",
         "But quotes alone aren't enough. The piece still starts with `--`, so `cat` complains about an unknown option. Putting `./` (\"in this folder\") in front turns it into a path, and the dashes are no longer at the start.",
         "Shortcut: type `cat ./--` and press **Tab**. The shell completes the name and adds the backslashes for you."],
  steps=[("See the name","ls"),
         ("Quote the whole name, and start it with ./","cat \"./--spaces in this filename--\"")],
  output="`cat` prints the file.",
  why="The quotes tell the shell \"this is one single argument\", spaces and all. The `./` tells `cat` \"this is a file\", not an option.",
  learned="Quote (or Tab-complete) names with spaces, and use `./` for names that start with a dash."),

4: dict(title="A hidden file",
  goal="The password is in a hidden file in the `inhere` directory.",
  tools="ls -a, cat",
  idea=("A file whose name starts with a dot (like `.bashrc`) is **hidden**: a plain `ls` skips it on purpose, "
        "to keep the list clean. That's where settings and config files usually live."),
  think=["The goal says \"hidden file\", which is a hint that a normal `ls` won't show it.",
         "We add the `-a` flag (\"all\") to reveal the dotfiles, and `-l` to see details.",
         "Then we just `cat` the hidden file that appears."],
  steps=[("Show hidden files (they start with a dot)","ls -la inhere"),("Read the hidden one","cat inhere/...Hiding-From-You")],
  output="A plain `ls inhere` shows nothing. `ls -la inhere` shows three names: `.`, `..` and `...Hiding-From-You`. `cat` reads it. (`ls -a inhere` shows the same names without the details. The video uses that short form.)",
  why="The dot-prefix is only a display convention. `-a` turns off the hiding.",
  learned="`ls -a` shows hidden (dot) files."),

5: dict(title="The only readable file",
  goal="One file in `inhere` is human-readable; the rest are data.",
  tools="file, cat, *",
  idea=("Not every file is text you can read. Some are **binary data** (programs, images, raw bytes). "
        "The **`file`** command looks inside a file and tells you what kind of data it holds, for example \"ASCII text\" or just \"data\". "
        "And a **`*`** (a *wildcard*) means \"every name here\"."),
  think=["There are ten files, `-file00` to `-file09`, and only one is readable text. Opening each by hand would fill the screen with garbage.",
         "Better: ask the computer. `file inhere/*` reports the type of every file at once.",
         "We look for the one that says \"ASCII text\" and read only that one.",
         "The names start with a dash, but we write them with the folder in front (`inhere/-file07`), so `cat` sees a path and not an option."],
  steps=[("Check the type of every file","file inhere/*"),
         ("Read the one that is ASCII text","cat inhere/-file07")],
  output="Nine files are `data`. One, `inhere/-file07`, is `ASCII text`. (If yours is a different one, read that one.) The video does the same from inside the folder: `cd inhere`, then `file ./*` and `cat ./-file07`.",
  why="`file` looks at the content, not at the name, and compares it with patterns it knows. So you find the text file without opening the others.",
  learned="Use `file` to tell text from binary, and `*` to check many files at once."),

6: dict(title="Search by size and type",
  goal="The file is somewhere under `inhere`: human-readable, 1033 bytes in size, and not executable.",
  tools="find, file, cat",
  idea=("Every file has **properties**: a size in bytes, an owner, a group, and permissions (such as "
        "\"executable\", which means it can be run as a program). **`find`** searches a folder and everything below it, and can filter on all of these."),
  think=["`ls inhere` shows 20 folders, `maybehere00` to `maybehere19`. Together they hold 180 files, some hidden, some with spaces or dashes in the name. Checking by hand is hopeless.",
         "But we have an exact description. The size is the best clue: exactly 1033 bytes.",
         "So we describe the file to `find`: `-type f` (a file, not a folder), `-size 1033c` (`c` means bytes), `! -executable` (`!` means *not*).",
         "`find` gives us one path. We check it with `file`, then read it with `cat`."],
  steps=[("Search the whole tree with those exact properties","find inhere -type f -size 1033c ! -executable"),
         ("Is it human-readable?","file inhere/maybehere07/.file2"),
         ("Read it","cat inhere/maybehere07/.file2")],
  output="`find` prints one path: `inhere/maybehere07/.file2`. It's even a hidden file, so a plain `ls` would not show it. `file` says `ASCII text, with very long lines (1000)`. `cat` prints the password, followed by a lot of empty space.",
  why="`find` combines the filters (type, size, permission) in one search. Don't forget the `c`: without it, `find` counts in blocks of 512 bytes and finds nothing.",
  learned="`find` can search by size, type and permissions. `c` means bytes, `!` means not."),

7: dict(title="Search the whole server",
  goal="The file is somewhere on the server: owned by user bandit7, owned by group bandit6, and 33 bytes in size.",
  tools="find, 2>/dev/null",
  idea=("Every file belongs to a **user** and to a **group**. This time the file can be *anywhere* on the machine. "
        "`find /` starts at **`/`**, the very top of all folders. On the way it meets folders you aren't allowed to open, "
        "and prints an error for each one. We can hide those errors."),
  think=["The home folder is empty, so there's nothing to look at here. But we have three clues: the user, the group and the size.",
         "We search from the top: `find / -user bandit7 -group bandit6 -size 33c`.",
         "It works, but the screen fills with more than 100 lines like `Permission denied`. The real answer is lost in the middle.",
         "Programs print results and errors on two separate channels. Channel **2** is for errors. `2>/dev/null` sends only the errors to `/dev/null`, a place where everything disappears."],
  steps=[("Search from the top, and hide the errors","find / -user bandit7 -group bandit6 -size 33c 2>/dev/null"),
         ("Read the file it found","cat /var/lib/dpkg/info/bandit7.password")],
  output="With the errors hidden, only one line is left: `/var/lib/dpkg/info/bandit7.password`.",
  why="`-user` and `-group` filter by owner. `2>/dev/null` throws away the error messages, so only the useful line remains. You can read the file because it belongs to the group bandit6, and you are bandit6.",
  learned="`find /` searches the whole system, and `2>/dev/null` hides the errors."),

8: dict(title="A word inside a big file",
  goal="The password sits next to the word `millionth` in `data.txt`.",
  tools="grep",
  idea=("**`grep`** finds the lines in a file that contain a word or pattern. On a file with thousands of lines, "
        "this is much faster than reading it yourself."),
  think=["The file has 98,567 lines (`wc -l data.txt` counts them), but we have one clue: the word `millionth`.",
         "So we don't read the file — we ask grep to print only the line that contains that word.",
         "The password is right there on that line."],
  steps=[("Search for the line with that word","grep millionth data.txt")],
  output="`grep` prints the one matching line, with the password next to the word.",
  why="`grep` scans a file line by line and prints only matches — the quickest way to search inside text.",
  learned="`grep` searches *inside* files for a word or pattern."),

9: dict(title="The only line that is unique",
  goal="The password is the only line in `data.txt` that appears exactly once.",
  tools="sort, uniq",
  idea=("**`sort`** puts lines in order. **`uniq`** filters repeated lines — but it only compares lines that are "
        "*next to each other*, so you almost always `sort` first. A **pipe** `|` sends one command's output into the next."),
  think=["The file has 1,001 lines. 100 different lines appear 10 times each, and one line appears only once.",
         "\"Occurs only once\" is exactly what `uniq -u` finds (u = unique).",
         "But uniq only notices duplicates when they're adjacent, so we must `sort` the file first to line the copies up.",
         "We chain them with a pipe: `sort data.txt | uniq -u`."],
  steps=[("Sort first, then keep only the non-repeated line","sort data.txt | uniq -u")],
  output="Every repeated line is dropped; the single unique line (the password) remains.",
  why="Sorting groups identical lines together so `uniq` can spot them; `-u` keeps the ones that appear exactly once.",
  learned="`sort | uniq -u` finds a one-off line; pipes chain commands together."),

10: dict(title="A readable string after === signs",
  goal="The password is in `data.txt`, in one of the few human-readable strings, preceded by several `=` characters.",
  tools="strings, grep",
  idea=("A file that is mostly binary can still contain readable pieces of text. **`strings`** pulls those "
        "readable pieces out so you can look at them."),
  think=["`file data.txt` says `data`, so it's not a text file. `cat` would print garbage.",
         "`grep` alone doesn't help either: it only says `binary file matches`.",
         "So first we take out the readable pieces with `strings`. There are still 246 of them.",
         "Then we use the clue: several `=` signs. We send the output of `strings` into `grep` with a pipe."],
  steps=[("Take out the readable text, then keep the lines with ===","strings data.txt | grep ===")],
  output="Four lines are left. They read `the`, `password`, `is`, and the last one is the password.",
  why="`strings` prints every run of four or more readable characters it finds in a file, binary or not. `grep` then filters that list.",
  learned="`strings` takes readable text out of a binary file."),

11: dict(title="Base64",
  goal="`data.txt` is Base64-encoded.",
  tools="base64",
  idea=("**Base64** is a way to write any data using only letters, digits, `+` and `/` (often ending in `=`). "
        "It is *encoding*, not *encryption* — there is no secret key, so anyone can reverse it."),
  think=["The file is a block of letters and digits with maybe a `=` at the end — the tell-tale look of Base64.",
         "Since it's just encoding, we decode it straight back with `base64 -d`.",
         "Out comes a plain sentence with the password."],
  steps=[("Decode it","base64 -d data.txt")],
  output="The decoded text reads like \"The password is ...\".",
  why="Base64 maps binary to safe text; `-d` maps it back. Encoding hides nothing by itself.",
  learned="`base64 -d` decodes; remember that encoding is not the same as security."),

12: dict(title="ROT13",
  goal="Every letter in `data.txt` has been rotated by 13 places.",
  tools="tr",
  idea=("**ROT13** shifts each letter 13 positions along the alphabet (A→N, B→O …). It's a toy cipher: because the "
        "alphabet has 26 letters, shifting 13 again brings you right back."),
  think=["The text is scrambled but the clue says \"rotated by 13\", so it's ROT13.",
         "**`tr`** translates one set of characters into another. We map A–Z to N–M (and a–z the same) to shift every letter back by 13.",
         "The result is the plain password."],
  steps=[("Shift the letters back by 13","cat data.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m'")],
  output="`tr` unscrambles the text into a readable sentence.",
  why="`tr` swaps characters one-for-one. Mapping the alphabet 13 forward undoes a 13-place rotation.",
  learned="`tr` translates characters; ROT13 is its own inverse."),

13: dict(title="Many layers of compression",
  goal="`data.txt` is a hexdump of a file that has been repeatedly compressed.",
  tools="xxd, file, gunzip, bunzip2, tar",
  idea=("**Compression** makes files smaller (gzip, bzip2), and **tar** packs files into one. Here one file was packed "
        "again and again, and then written as a **hexdump**: text that spells out the raw bytes. `xxd` makes a hexdump, "
        "and `xxd -r` turns it back into the real file."),
  think=["You can't create files in the home folder, so we make our own folder with `mktemp -d` and work there.",
         "First we undo the hexdump with `xxd -r`.",
         "Then it's always the same loop: ask `file` what we have, give it the right ending, undo that one layer, and ask again.",
         "The ending matters: `gunzip` refuses a file that doesn't end in `.gz` (`unknown suffix -- ignored`). That's why we rename with `mv` first.",
         "There are 8 layers. When `file` says `ASCII text`, we're done."],
  steps=[("Make a private folder and copy the file there","cd $(mktemp -d)\ncp ~/data.txt ."),
         ("Turn the hexdump back into a real file","xxd -r data.txt data\nfile data"),
         ("If it says gzip","mv data data.gz\ngunzip data.gz\nfile data"),
         ("If it says bzip2","mv data data.bz2\nbunzip2 data.bz2\nfile data"),
         ("If it says tar archive (tar prints the name of the file it takes out; continue with that one)","tar xvf data\nmv data5.bin data\nfile data"),
         ("Repeat until it says ASCII text","cat data")],
  output="The layers are, in order: gzip, bzip2, gzip, tar, tar, bzip2, tar, gzip. Then `file` says `ASCII text`, and `cat` prints the sentence with the password.",
  why="`file` tells you which tool you need next, so you never guess. You remove exactly one layer each time.",
  learned="Let `file` guide you, and undo nested compression one layer at a time."),

14: dict(title="Log in with an SSH key",
  goal="You don't get a password this time. You get a private SSH key that logs you in as bandit14, who can read `/etc/bandit_pass/bandit14`.",
  tools="scp, chmod, ssh -i",
  idea=("Besides passwords, SSH can use **keys**. A *private key* is a file that proves who you are, like a real key opens a door. "
        "Whoever has the file can log in, so you keep it secret. "
        "Also useful to know: each level's password is stored in `/etc/bandit_pass/`, readable only by that level's user."),
  think=["`ls` shows a file called `sshkey.private`. That's bandit14's key.",
         "Older guides tell you to use it right there, with `ssh -i sshkey.private bandit14@localhost`. That no longer works: the server answers `Connecting from/to localhost is blocked`. The `HINT` file in the home folder says the same.",
         "So we copy the key to our own computer and log in from there. `scp` copies files over SSH (careful: its port option is a **capital** `-P`).",
         "SSH refuses a key that other people could read (`UNPROTECTED PRIVATE KEY FILE!`). `chmod 600` makes it private."],
  steps=[("Log out first. Then, on your own computer, copy the key","scp -P 2220 bandit13@bandit.labs.overthewire.org:sshkey.private ."),
         ("Make the key private","chmod 600 sshkey.private"),
         ("Log in with the key instead of a password","ssh -i sshkey.private bandit14@bandit.labs.overthewire.org -p 2220"),
         ("You're bandit14 now, so you can read its password","cat /etc/bandit_pass/bandit14")],
  output="No password question this time: the key lets you in. Then `cat` prints the password of bandit14.",
  why="`-i` tells SSH which key to use. The server knows the matching public key, so the key proves who you are without a password.",
  learned="`ssh -i` logs in with a key, `scp` copies files over SSH, and a private key needs `chmod 600`."),

15: dict(title="Send text to a port",
  goal="Submit the current password to port 30000 on localhost.",
  tools="nc",
  idea=("Programs on a machine listen on numbered **ports**. **`nc`** (netcat) opens a raw connection to a port and "
        "sends whatever you give it, then shows the reply. `localhost` means \"this same machine\"."),
  think=["The goal: hand the current password to a service on port 30000.",
         "`nc` is the simplest way to speak to a plain (unencrypted) port.",
         "So we pipe the password into `nc localhost 30000` and read what comes back."],
  steps=[("Pipe the password into the port","cat /etc/bandit_pass/bandit14 | nc localhost 30000")],
  output="The service answers `Correct!` and then the next password.",
  why="`nc` is a raw TCP pipe: whatever you send, the listening program receives, and its reply comes back to you.",
  learned="`nc` talks to a network port in plain text."),

16: dict(title="Send it over TLS",
  goal="Submit the password to port 30001, which requires TLS.",
  tools="openssl s_client",
  idea=("Some ports only accept **TLS** — the same encryption as the padlock in your browser. Plain `nc` can't do the "
        "encrypted handshake, but **`openssl s_client`** can: think of it as \"nc, but with TLS\"."),
  think=["Same task as level 15, but the port is encrypted, so `nc` won't work.",
         "We swap in `openssl s_client -connect host:port`, which does the TLS handshake for us.",
         "`-quiet` hides the long certificate output. It also keeps the connection open until the server has answered."],
  steps=[("Connect with TLS and send the password","cat /etc/bandit_pass/bandit15 | openssl s_client -connect localhost:30001 -quiet")],
  output="The service answers `Correct!` and then the next password. A message about a *self-signed certificate* is normal here.",
  why="A TLS port doesn't understand plain text. `openssl s_client` sets up the encryption first, then sends your text through it.",
  learned="`openssl s_client` is `nc` for encrypted (TLS) ports."),

17: dict(title="Find the right port",
  goal="Somewhere between port 31000 and 32000 on localhost, one server gives you the next credentials. Find it, and send it the current password.",
  tools="nmap, openssl s_client",
  idea=("When you don't know where a service is, you **scan**: **`nmap`** knocks on every port in a range and lists the open ones. "
        "Then you test each open port."),
  think=["The page gives us the plan: which ports are open? which of them speak TLS? which one gives the credentials? The others only send back what you send.",
         "`nmap -p 31000-32000 localhost` finds five open ports.",
         "We send a test word to each one with `openssl s_client`. Three give a TLS error, so they don't speak TLS. One sends our word back. And one says `Wrong! Please enter the correct current password.` That's the one.",
         "The port that sends our word back keeps the connection open, so the command seems to hang. That is normal: **Ctrl+C** stops it.",
         "We send the real password to the right port."],
  steps=[("Find the open ports","nmap -p 31000-32000 localhost"),
         ("Test each open port with a word (try 31046, 31518, 31691, 31790, 31960)","echo hello | openssl s_client -connect localhost:31790 -quiet"),
         ("One port repeats your word and then waits. It does not come back to the prompt. Press **Ctrl+C** and try the next port",""),
         ("Send the password to the one that answers \"Wrong!\"","cat /etc/bandit_pass/bandit16 | openssl s_client -connect localhost:31790 -quiet"),
         ("The answer is a private key. Save it in a file on your own computer (from BEGIN to END), then use it like in Level 14","chmod 600 key17\nssh -i key17 bandit17@bandit.labs.overthewire.org -p 2220")],
  output="`Correct!` and then a private SSH key, not a password.",
  why="Scanning shows which ports are open. Sending a harmless test word shows how each one behaves, before you send the real password.",
  learned="Scan first, then test each open port. An echo just repeats you; the real service reacts."),

18: dict(title="The only changed line",
  goal="There are two files, `passwords.old` and `passwords.new`. The password is the only line that changed, and it's in `passwords.new`.",
  tools="diff",
  idea=("**`diff`** compares two files line by line and shows you *only what changed*."),
  think=["Both files have 100 lines, and 99 of them are the same. Comparing by eye would take a while.",
         "`diff` does it in one command. The order matters: old file first, new file second.",
         "Lines with `<` come from the first file, lines with `>` from the second. We want the new one, so we take the line with `>`."],
  steps=[("Compare the old file with the new one","diff passwords.old passwords.new")],
  output="`42c42` (line 42 changed), then the old line with `<`, then the new line with `>`. The one with `>` is the password.",
  why="`diff` leaves out everything that is equal, so only the changed line remains.",
  learned="`diff old new` shows what changed: `<` is the old line, `>` is the new one. (When you log in as bandit18 and see `Byebye !`, that's not an error. It's the next level.)"),

19: dict(title="A shell that logs you out",
  goal="The password is in a file `readme` in the home folder, but `.bashrc` was changed to log you out as soon as you log in.",
  tools="ssh with a command",
  idea=("The file **`.bashrc`** runs every time an interactive shell starts. Here somebody added `exit` at the end, "
        "so you're thrown out at once. But SSH can also run **one single command** on the server, without giving you an interactive shell."),
  think=["We log in, the welcome text appears, then `Byebye !`, and the connection closes. There's no time to type anything.",
         "But we don't need a shell. We only need the output of one command: `cat readme`.",
         "So we put that command at the end of our normal `ssh` line. SSH logs in, runs it, shows the output and leaves."],
  steps=[("From your own computer: the normal login, plus the command","ssh bandit18@bandit.labs.overthewire.org -p 2220 cat readme")],
  output="After you enter the password of bandit18, the text of `readme` is printed: the next password.",
  why="The first lines of `.bashrc` say: if this is not an interactive shell, stop here. With a command at the end of the `ssh` line the shell is not interactive, so the `exit` at the bottom never runs.",
  learned="`ssh user@host command` runs one command and gives you its output."),

20: dict(title="A setuid helper",
  goal="Use the setuid program in the home folder to read the next password in `/etc/bandit_pass`.",
  tools="setuid, ./",
  idea=("Normally a program runs with *your* rights. A **setuid** program runs with the rights of *its owner*. "
        "You can spot it in `ls -l`: there's an **`s`** where the `x` should be (`-rwsr-x---`). (`./` means \"the program here in this folder\".)"),
  think=["`ls -l` shows a program called `bandit20-do`. Its owner is bandit20, and it has the `s`.",
         "The page says: run it without arguments to learn how it works. It answers `Run a command as another user.`",
         "We can't read the next password ourselves: `cat /etc/bandit_pass/bandit20` says `Permission denied`.",
         "But `bandit20-do` runs commands as bandit20. So we let it run the same `cat` for us."],
  steps=[("Look at the program and ask it for help","ls -l\n./bandit20-do"),
         ("Let it read the file with its owner's rights","./bandit20-do cat /etc/bandit_pass/bandit20")],
  output="The same command that said `Permission denied` now prints the password.",
  why="The `s` tells Linux to run the program with the rights of its owner, bandit20. And bandit20 may read that file.",
  learned="An `s` in the permissions means setuid: the program runs as its owner, not as you."),

21: dict(title="Talk to your own listener",
  goal="The setuid program `suconnect` connects to a port you choose on localhost. If it receives the password of bandit20 there, it sends back the next one.",
  tools="nc -l, &",
  idea=("For a connection you need two sides: one **listens** and one **connects**. `suconnect` only connects, so we must be the one who listens. "
        "An **`&`** at the end of a command runs it in the background, so you can keep typing in the same terminal."),
  think=["`./suconnect` without arguments explains itself: it connects to a port, reads a password, and answers with the next one.",
         "So we open a port ourselves with `nc -l` (`l` = listen), and give it the current password to send.",
         "`nc` would block our terminal while it waits, so we put an `&` at the end.",
         "Then we point `suconnect` at the same port. Any free port above 1024 is fine, for example 12345."],
  steps=[("Listen on a port, with the password ready to send","cat /etc/bandit_pass/bandit20 | nc -l -p 12345 &"),
         ("Let suconnect connect to it","./suconnect 12345")],
  output="`suconnect` prints what it read and `Password matches, sending next password`. The next password appears from your `nc`.",
  why="`nc` sends the password to whoever connects. `suconnect` checks it, and sends the next one back over the same connection.",
  learned="`nc -l` opens a port, and `&` runs a command in the background."),

22: dict(title="A scheduled job writes a file",
  goal="A cron job copies the password into a file in `/tmp`.",
  tools="cron",
  idea=("**`cron`** runs jobs automatically on a schedule. The schedules live in **`/etc/cron.d/`**. Reading a job's "
        "entry and the script it runs tells you *exactly* what it does and where it writes."),
  think=["`ls /etc/cron.d` shows a file called `cronjob_bandit22`.",
         "Its line starts with five stars: `* * * * *` means every minute. Then comes the user (bandit22) and the script it runs.",
                  "We read that script. It copies the password of bandit22 into a file in `/tmp`, and `chmod 644` makes that file readable for everyone. So we simply read it."],
  steps=[("Read the scheduled job","cat /etc/cron.d/cronjob_bandit22"),
         ("Read the script it runs to learn the file name","cat /usr/bin/cronjob_bandit22.sh"),
         ("Read that file","cat /tmp/<the file the script names>")],
  output="The script reveals a `/tmp` file holding the password.",
  why="A cron job is just a script on a timer. Read the script and you know what it does and where it puts things.",
  learned="Read cron jobs in `/etc/cron.d/` to see what runs and where it writes."),

23: dict(title="A job that names its file by a hash",
  goal="Another cron job. Its script builds the file name from the username, using an md5 hash.",
  tools="cron, md5sum, cut",
  idea=("A **hash** turns any text into a fixed code of letters and digits. The same text always gives the same code. "
        "Here a script uses **md5** to make a file name. If you know the text, you can compute the same name."),
  think=["We read the job and its script `/usr/bin/cronjob_bandit23.sh`.",
         "`myname=$(whoami)` stores the name of the user who runs the script. The cron job runs it as **bandit23**.",
         "Then it takes the text `I am user bandit23`, makes an md5 hash of it, and uses that as the file name in `/tmp`.",
         "If we run the script ourselves, we are bandit22, so we get the wrong file. Instead, we do the same calculation with the name bandit23."],
  steps=[("Read the script to see how it names the file","cat /usr/bin/cronjob_bandit23.sh"),
         ("Do the same calculation for bandit23","echo I am user bandit23 | md5sum | cut -d ' ' -f 1"),
         ("Read that file","cat /tmp/<the code you just got>")],
  output="The second command prints a code of 32 characters. The file with that name in `/tmp` holds the password.",
  why="Same text, same hash. So you can work out the file name without waiting for the job or having its rights.",
  learned="Read a script line by line and you can repeat what it does."),

24: dict(title="Write your own script for a job",
  goal="A cron job runs your scripts as bandit24. Write your first shell script and let it fetch the password.",
  tools="cron, bash script, chmod",
  idea=("A **shell script** is just a text file with commands. The first line `#!/bin/bash` says which program runs it. "
        "This cron job runs every script that bandit23 puts into one folder, with the rights of bandit24, and then deletes it."),
  think=["We read `/usr/bin/cronjob_bandit24.sh`. Every minute it goes to `/var/spool/bandit24/foo`, runs each script that belongs to bandit23, and deletes it.",
         "bandit23 is us. So our script will run as bandit24, and bandit24 may read its own password.",
         "Our script needs a place to write the result. We make a folder with `mktemp -d`. That folder is private, so we open it with `chmod 777`, otherwise bandit24 can't write there.",
         "The script must be executable (`chmod +x`). Without it, the job deletes the script but never runs it."],
  steps=[("Make a work folder that bandit24 can write to","cd $(mktemp -d)\nchmod 777 .\npwd"),
         ("Write the script (use the folder that pwd printed)","nano go.sh\n\n#!/bin/bash\ncat /etc/bandit_pass/bandit24 > /tmp/tmp.XXXXXXXXXX/pass.txt"),
         ("Make it executable and put a copy in the job's folder","chmod +x go.sh\ncp go.sh /var/spool/bandit24/foo/"),
         ("Wait up to one minute, then read the result","cat pass.txt"),
         ("Clean up after yourself","cd\nrm -r /tmp/tmp.XXXXXXXXXX")],
  output="After at most a minute there's a new file `pass.txt`, written by bandit24, with the password in it.",
  why="The job runs your script with bandit24's rights. So your script can read a file that you can't.",
  learned="A script is a text file with commands, plus `chmod +x`. If someone runs your script, it runs with *their* rights."),

25: dict(title="Brute-force a 4-digit PIN",
  goal="A program on port 30002 gives you the next password if you send it the password of bandit24 and a secret 4-digit pincode.",
  tools="for loop, nc, grep",
  idea=("**Brute force** means trying every possibility. A 4-digit PIN has only 10,000 of them, from 0000 to 9999. "
        "That's a lot for a person, but nothing for a computer."),
  think=["The program wants one line: the password, a space, and the PIN.",
         "A `for` loop can print all 10,000 lines. `seq -w 0 9999` counts from 0000 to 9999 (`-w` keeps the zeros at the front).",
         "The page says we don't need a new connection for each try. So we send all lines through one `nc`.",
         "That gives thousands of `Wrong!` answers. `grep -v Wrong` hides them (`-v` = everything that does *not* match)."],
  steps=[("Keep the current password in a variable","pass=$(cat /etc/bandit_pass/bandit24)"),
         ("Send every PIN through one connection, and hide the wrong answers",
          "for i in $(seq -w 0 9999); do echo \"$pass $i\"; done | nc localhost 30002 | grep -v Wrong")],
  output="`Correct!` and `The password of user bandit25 is ...`.",
  why="The secret is very short, and the program lets you try as often as you like. That's why real systems lock you out after a few wrong tries.",
  learned="Short secrets can be brute-forced. A loop plus a pipe does the work."),

26: dict(title="Break out of a pager",
  goal="Logging in to bandit26 is easy, but its shell is not `/bin/bash`. Find out what it is, and break out of it.",
  tools="ssh -i, more, vi",
  idea=("The **login shell** is the program that starts when you log in. For bandit26 it's a small script that shows a text file with "
        "**`more`** and then ends. `more` is a *pager*: when a text is longer than your window, it stops and waits. "
        "While it waits, you can press **`v`** to open the text in the editor `vi`. And `vi` can start a real shell."),
  think=["As bandit25 we find a key: `bandit26.sshkey`. As in Level 14, we copy it to our own computer first, because `localhost` is blocked.",
         "When we log in, we see a big `bandit26` text and we're out again. `/etc/passwd` shows why: the shell is `/usr/bin/showtext`, and that script only runs `more ~/text.txt`.",
         "The text is just 6 lines, so `more` never stops. **Make the window smaller than the text**, for example 5 lines high. Now `more` stops at `--More--`.",
         "Press `v`, and `vi` opens. There we set the shell to bash and start it."],
  steps=[("On your own computer: copy the key and make it private","scp -P 2220 bandit25@bandit.labs.overthewire.org:bandit26.sshkey .\nchmod 600 bandit26.sshkey"),
         ("Make your terminal window very small (5 lines), then log in","ssh -i bandit26.sshkey bandit26@bandit.labs.overthewire.org -p 2220"),
         ("At --More-- press v. Then type these two commands in vi",":set shell=/bin/bash\n:shell"),
         ("You have a normal shell now. Make the window big again","cat /etc/bandit_pass/bandit26")],
  output="The prompt `bandit26@bandit:~$`. Don't log out: you need this shell for the next level.",
  why="The script only starts `more`. But `more` can start `vi`, and `vi` can start a shell. One harmless program opens the door to the next one.",
  learned="A restricted login is only as safe as the programs it starts."),

27: dict(title="Another setuid helper",
  goal="You have a shell as bandit26. Get the password of bandit27.",
  tools="setuid",
  idea=("The same idea as Level 20: a **setuid** program runs with the rights of its owner, not with yours."),
  think=["Stay in the shell from the last level. If you closed it, do the `more` and `vi` trick again.",
         "`ls` shows `bandit27-do`. The name is a hint: it works like `bandit20-do` from Level 20.",
         "So we let it read bandit27's password file for us."],
  steps=[("Look around","ls -l"),("Let the helper read the file as bandit27","./bandit27-do cat /etc/bandit_pass/bandit27")],
  output="The password of bandit27.",
  why="The program belongs to bandit27 and has the setuid `s`, so the `cat` runs with bandit27's rights.",
  learned="You already know this trick. Recognising a pattern again is half of hacking."),

28: dict(title="Git: read the repository",
  goal="There is a git repository at `ssh://bandit27-git@bandit.labs.overthewire.org/home/bandit27-git/repo`, port 2220. Clone it to your own computer and find the password.",
  tools="git clone",
  idea=("**Git** saves a project together with its whole history. A project in git is called a **repository** (repo). "
        "**Cloning** a repo means copying all of it to your computer."),
  think=["The page says: do this from your own computer, not from the game server. So log out first, and make sure `git` is installed.",
         "The address has the port in it: put `:2220` after the server name.",
         "The password is the one of bandit27. Git asks for it because it uses SSH.",
         "Then we look into the new folder `repo`."],
  steps=[("On your own computer: clone the repo","git clone ssh://bandit27-git@bandit.labs.overthewire.org:2220/home/bandit27-git/repo"),
         ("Go in and read the file","cd repo\nls\ncat README")],
  output="One file, `README`, with the sentence `The password to the next level is: ...`.",
  why="A clone is a full copy, so you can read everything in it with normal commands.",
  learned="`git clone` copies a repository. A port goes after the host name: `host:2220`."),

29: dict(title="Git: read the history",
  goal="Same idea, with the repo of `bandit28-git`. This time the password is hidden in the file, but not in the history.",
  tools="git log -p",
  idea=("Every saved change in git is called a **commit**. Git keeps **all** of them. If somebody deletes a secret from a file, "
        "the old version is still in the history."),
  think=["`README.md` shows the username, but the password is `xxxxxxxxxx`. Somebody removed it.",
         "`git log` lists the commits. The newest one is called `fix info leak`. That sounds interesting!",
         "`git log -p` also shows what each commit changed: lines with `-` were removed, lines with `+` were added.",
         "In `fix info leak` we see the removed line, with the real password."],
  steps=[("Clone the repo and read the file","git clone ssh://bandit28-git@bandit.labs.overthewire.org:2220/home/bandit28-git/repo\ncd repo\ncat README.md"),
         ("Show every commit with its changes (press q to leave)","git log -p")],
  output="A line that starts with `- password:` and holds the real password, removed in the commit `fix info leak`.",
  why="A new commit doesn't delete the old ones. That's why a password that was ever committed must be changed, not just removed.",
  learned="`git log -p` shows the whole history, including things that were deleted later."),

30: dict(title="Git: look at other branches",
  goal="The repo of `bandit29-git`. The main version has no password, but there are other versions.",
  tools="git branch -a, git switch",
  idea=("A **branch** is a second version of the project that lives next to the main one. Developers use branches to try things "
        "before they go into the main version."),
  think=["`README.md` says: `password: <no passwords in production!>`. That's a hint. *Production* is the finished version. So maybe there's a *development* version.",
         "`git branch -a` lists all branches (`-a` = all, also the ones on the server). We see `master`, `dev` and `sploits-dev`.",
         "We switch to `dev` and read the same file again."],
  steps=[("Clone the repo and read the file","git clone ssh://bandit29-git@bandit.labs.overthewire.org:2220/home/bandit29-git/repo\ncd repo\ncat README.md"),
         ("List all branches","git branch -a"),
         ("Switch to dev and read the file again","git switch dev\ncat README.md")],
  output="On `dev`, the same `README.md` contains the real password.",
  why="Each branch has its own version of the files. A clone downloads all of them, but shows you only the main one at first.",
  learned="`git branch -a` lists all branches. Always look at more than the main one."),

31: dict(title="Git: a hidden tag",
  goal="The repo of `bandit30-git`. No password in the files, the history or the branches.",
  tools="git tag, git show",
  idea=("A **tag** is a name that you attach to something in git, usually to mark a release like `v1.0`. "
        "It's easy to forget that a tag can hold information too."),
  think=["`README.md` is only a joke. `git log` shows one commit, and `git branch -a` shows only `master`. Nothing there.",
         "What else can git store? Tags. `git tag` lists them, and there's one called `secret`.",
         "`git show` displays what is behind it."],
  steps=[("Clone the repo","git clone ssh://bandit30-git@bandit.labs.overthewire.org:2220/home/bandit30-git/repo\ncd repo"),
         ("List the tags","git tag"),
         ("Show the one called secret","git show secret")],
  output="`git show secret` prints the password.",
  why="Tags are not visible in the files or in `git log`, so people forget about them. But they are part of every clone.",
  learned="When you search a repo: files, history, branches **and tags**."),

32: dict(title="Git: push a file",
  goal="The repo of `bandit31-git`. This time you must send something to the server.",
  tools="git add -f, git commit, git push",
  idea=("Until now we only downloaded. **Pushing** sends your commits to the server. The server can check a push with a small script, called a **hook**. "
        "And a file called **`.gitignore`** lists files that git should ignore."),
  think=["`README.md` tells us exactly what to do: push a file `key.txt` with the text `May I come in?` to the branch `master`.",
         "We create the file and try `git add key.txt`. Git refuses: the file is ignored. `.gitignore` contains `*.txt`.",
         "`-f` (force) adds it anyway.",
         "Then we commit and push. The push is *rejected*, and that's fine: the answer we want is in the text that the server sends."],
  steps=[("Clone the repo","git clone ssh://bandit31-git@bandit.labs.overthewire.org:2220/home/bandit31-git/repo\ncd repo\ncat README.md"),
         ("Create the file and add it, even though it's ignored","echo 'May I come in?' > key.txt\ngit add -f key.txt"),
         ("Commit and push. (If git says \"Please tell me who you are\", set any name first: `git config user.name \"you\"` and `git config user.email \"you@example.com\"`)","git commit -m \"add key\"\ngit push")],
  output="Lines that start with `remote:`. One of them says `Well done! Here is the password for the next level:`. Then `[remote rejected]`, which you can ignore.",
  why="The hook on the server looks at your file before it accepts the push. It sends you the password and then declines, so the repo stays clean for the next player.",
  learned="add, commit, push: the three steps to send a change. And read the `remote:` lines, they come from the server."),

33: dict(title="Escape the uppercase shell",
  goal="After the git levels, another escape: bandit32's shell turns everything you type into uppercase letters.",
  tools="$0",
  idea=("Linux commands are lowercase, and `ls` is not the same as `LS`. bandit32's shell changes your text to **uppercase** before it runs it, "
        "so no normal command works. But the shell has special names without any letters. **`$0`** is one of them: it holds the name of the program that is running, here `sh`."),
  think=["The login says `WELCOME TO THE UPPERCASE SHELL`. We type `ls` and get `sh: 1: LS: Permission denied`.",
         "That error is useful: it starts with `sh`. So behind the scenes, our text is given to `sh`.",
         "We need something that uppercase can't change. `$0` has no letters.",
         "`sh` replaces `$0` with its own name, `sh`, and starts it. Now we have a normal shell."],
  steps=[("At the >> prompt","$0"),
         ("Now normal commands work. Who are we?","whoami"),
         ("Read the last password","cat /etc/bandit_pass/bandit33")],
  output="The prompt changes from `>>` to `$`. `whoami` says bandit33, because the uppercase shell is a setuid program that belongs to bandit33.",
  why="The uppercase filter only changes letters. `$0` has none, so it goes through unchanged, and `sh` turns it into a new shell.",
  learned="A filter only stops what it knows. (This is the last level for now. Log in as bandit33 and read `README.txt` for a nice message.)"),
}

def nav(n):
    parts = []
    if n > 0: parts.append(f"[← Level {n-1}]({n-1:02d}.md)")
    parts.append("[All levels](../README.md)")
    if n < max(L): parts.append(f"[Level {n+1} →]({n+1:02d}.md)")
    return " · ".join(parts)

def page(n):
    d = L[n]
    out = [f"# Bandit Level {n-1} → Level {n}" if n else "# Bandit Level 0", "", nav(n), ""]
    out += [f"**Goal.** {d['goal']}", "", f"**Tools.** `{d['tools']}`", "",
            f"Official page: https://overthewire.org/wargames/bandit/bandit{n}.html", ""]
    if n in VIDEOS:
        out += [f"▶ **Watch the video:** https://youtu.be/{VIDEOS[n]}", ""]
    out += ["## The idea (for beginners)", "", d["idea"], ""]
    out += ["## How we think about it", ""]
    for i, t in enumerate(d["think"], 1):
        out.append(f"{i}. {t}")
    out += ["", "## Steps", ""]
    for c, cmd in d["steps"]:
        if c: out.append(f"- {c}")
        if cmd: out += ["", "```bash", cmd, "```", ""]
    out += ["", "## What you see", "", d["output"], ""]
    out += ["## Why it works", "", d["why"], ""]
    out += ["## What you take away", "", f"- {d['learned']}", "", nav(n), "", "---", CREDIT, ""]
    text = "\n".join(out)
    while "\n\n\n" in text: text = text.replace("\n\n\n", "\n\n")
    (ROOT/"levels"/f"{n:02d}.md").write_text(text)

for n in L: page(n)

def vid(n):
    return f"[Watch](https://youtu.be/{VIDEOS[n]})" if n in VIDEOS else ""
rows = "\n".join(f"| {n} | [{L[n]['title']}](levels/{n:02d}.md) | `{L[n]['tools']}` | {vid(n)} |" for n in sorted(L))
have = sorted(VIDEOS)
readme = f"""# OverTheWire Bandit write-ups (Levels 0–33)

Step-by-step notes for all 34 levels of [Bandit](https://overthewire.org/wargames/bandit/), the free OverTheWire game that teaches the Linux command line. Written for complete beginners. **No passwords inside.**

> [!NOTE]
> **Status:** all 34 pages are finished. Each level was solved on the live game server, and its page was checked against the real output, on {CHECKED}. Videos exist for Levels {have[0]} to {have[-1]} so far.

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
{rows}

All videos in order: [OverTheWire Bandit playlist]({PLAYLIST}) on the channel [Ping & Protect](https://www.youtube.com/@pingandprotect).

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
> If your screen shows something different (another file name such as `-file07`, another line number such as `42c42`, another port), the game has changed since {CHECKED}. The method on the page still works: read your own output and use the name or number that you see.

## Other series

- [CTFlearn writeups](https://github.com/pingandprotect/ctflearn-writeups): easy forensics, steganography and web challenges, solved step by step.
- [DVWA writeups](https://github.com/pingandprotect/dvwa-writeups): the Damn Vulnerable Web Application, solved level by level with the secure fix for each.
- [LLM Red-Teaming CTF writeups](https://github.com/pingandprotect/llm-red-teaming-ctf-writeups): 20 levels of prompt injection against AI models, for beginners.

## Credit

The game is made by [OverTheWire](https://overthewire.org/) and it is free. If it helps you, please [donate to them](https://overthewire.org/information/donate.html).

The notes in this repository are under the [MIT licence](LICENSE).
"""
(ROOT/"README.md").write_text(readme)

print("level pages:", sum(1 for _ in (ROOT/'levels').glob('*.md')))
bad = []
for p in list((ROOT/'levels').glob('*.md')) + [ROOT/'README.md']:
    bad += [(p.name, m) for m in re.findall(r'[A-Za-z0-9]{32}', p.read_text())]
print("32-char tokens (must be 0):", len(bad), bad[:3])
