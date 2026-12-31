---
title: How to search a PST file on Windows without Outlook, offline (2026)
description: Free download that searches every email in an Outlook PST or OST file on Windows 10 or 11, the text included. No Outlook, no installation, no Python, nothing uploaded.
---
# How to search a PST file on Windows without Outlook, offline

[Download the ZIP for Windows](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.0/pst-mbox-viewer-windows-x64.zip), unpack it, and drag your PST onto **Search a mail file**. Type the words you are looking for. It lists every email that contains them, and you type an email's number to read it.

It is free and open source. It needs no Outlook, no installation and no Python, and it works without internet. Your PST is only read, never changed or uploaded.

## What it searches

Sender, recipients, subject, the text of every email and the names of attachments, in all folders at once, Deleted Items included. It does not look inside attached files.

| | |
|---|---|
| Opens | Outlook PST and OST, MBOX, Google Takeout ZIP and TGZ |
| Windows | 10 and 11, 64-bit |
| Free disk space for a PST | One and a half times the file: 30 GB for a 20 GB PST |
| First search | Unpacks the emails into a folder beside the PST and builds an index. On a 2.4 GB PST with 200,000 emails that took 137 seconds on a Linux computer |
| Every later search | Under a second in the same test |

## With commands, or in a script

```bat
pst-mbox-viewer.cmd --search "invoice acme" C:\mail\archive.pst
pst-mbox-viewer.cmd --from anna --since 2019-01-01 --until 2019-12-31 C:\mail\archive.pst
pst-mbox-viewer.cmd --show 5017 C:\mail\archive.pst
pst-mbox-viewer.cmd --save 5017 --out C:\mail C:\mail\archive.pst
```

`--save` writes the email with its attachments as an `.eml` file. `--json` prints one JSON object for each email.

## readpst.exe for Windows

The ZIP also holds `readpst\readpst.exe`, the converter from [libpst](https://github.com/pst-format/libpst), built from its source for 64-bit Windows. It turns a PST into MBOX files for Thunderbird or Apple Mail:

```bat
mkdir out
readpst\readpst.exe -r -D -o out C:\mail\archive.pst
```

It has [one repair](https://github.com/kallehiitola/pst-mbox-viewer/blob/main/windows/readpst.patch). Outlook allows folder names with characters that Windows refuses, such as `?`, and the unchanged program stops at the first one. Keep the `-D`: without it readpst [leaves out Deleted Items](readpst-deleted-items-missing.md) and doesn't say so.

## Good to know

- **Windows may ask whether you trust the file**, because the small file that starts the search is not signed. The Python inside is the signed one from python.org. The whole download is [built in public](https://github.com/kallehiitola/pst-mbox-viewer/actions/workflows/windows.yml) from the source.
- **Close Outlook first** if the PST is open there. Outlook locks it.
- **Delete the folder `archive.pst.mail`** when you are done. It holds a copy of your emails.
- **Only want to read a few emails?** The [free PST viewer for Windows](https://www.evermail.ai/formats/pst-viewer-windows) opens the file in Edge or Chrome, with folders and a search by sender or subject.
- **Several people, or years of searching?** [Evermail](https://www.evermail.ai/guides/open-large-pst-file) keeps the PST searchable in the browser. For that you upload the file; it is processed on servers in the EU.

More: [a 20 GB PST without Outlook](search-large-pst-without-outlook.md), [large MBOX files](open-large-mbox-file.md), [damaged PST files](damaged-pst-recovery-test.md).
