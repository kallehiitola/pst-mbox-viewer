Evermail PST & MBOX Viewer for Windows

Search an Outlook PST or OST file, an MBOX file or a Google Takeout ZIP on this computer.
No Outlook, no installation, nothing uploaded, and your file is never changed.

WITHOUT COMMANDS
Drag your mail file onto "Search a mail file". Type words to find, or the number of an email to read it.

IN A TERMINAL
pst-mbox-viewer.cmd --search "invoice acme" C:\mail\archive.pst
pst-mbox-viewer.cmd --show 5017 C:\mail\archive.pst
pst-mbox-viewer.cmd --help

The first search of a PST unpacks its emails into a folder beside it, archive.pst.mail. Have free disk space
of one and a half times the file, and delete that folder when you are done.

Source code and help: https://github.com/kallehiitola/pst-mbox-viewer
The viewer is MIT licensed. It runs readpst (GPL) and Python. The licences are in the folder "licences",
and the source of readpst is beside this download on the same page.
