---
title: How to open and search a 20 GB PST file without Outlook (2026)
description: Search every email in a very large PST offline with one free command, or read it in the browser. What each way needs, and what to avoid with a big file.
---
# How to open and search a 20 GB PST file without Outlook

On Windows, [download our free search program](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.1/pst-mbox-viewer-windows-x64.zip), unpack it and drag the PST onto it. On a Mac, download [Evermail for Mac](https://www.evermail.ai/download), a free app, or run one command: `pst-mbox-viewer --search "invoice" archive.pst`. Each of them searches every email in the PST on your own computer, with no Outlook and nothing uploaded. A browser viewer opens the same file with nothing to install and finds emails by sender or subject.

## Search it offline

**Windows 10 and 11:** unpack [the ZIP](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.1/pst-mbox-viewer-windows-x64.zip), drag the PST onto **Search a mail file** and type the words to find. Details: [search a PST on Windows](search-pst-on-windows.md).

**Mac, in a window:** [download Evermail for Mac](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/mac-1.1/Evermail-PST-MBOX-Viewer.dmg), open the PST and type a word in the search box. Nothing is unpacked beside the file. In Terminal:

```sh
# macOS
brew install kallehiitola/evermail/pst-mbox-viewer

# find the emails, then read one, then save it with its attachments
pst-mbox-viewer --search "invoice acme" archive.pst
pst-mbox-viewer --show 5017 archive.pst
pst-mbox-viewer --save 5017 --out ~/Desktop archive.pst
```

The first search unpacks the PST once, into a folder beside it, and builds an index. On a 2.4 GB PST with 200,000 emails that took 137 seconds. Every search after it took less than one second (30 December 2026).

## What a large PST needs

| | Need |
|---|---|
| Free disk space | One and a half times the PST: 30 GB for a 20 GB file |
| Memory | A few hundred MB. Emails are read one at a time (243 MB with 200,000 emails) |
| Outlook or Microsoft 365 | Not needed |
| Your original file | Only read, never changed |

## The other ways, and when they fit

| Way | Searches | Uploads the file | Fits |
|---|---|---|---|
| This program | Sender, subject, text, attachment names, from an index | No | Finding emails yourself, offline, again and again |
| [Evermail for Mac](https://www.evermail.ai/download), a free app | Sender, recipients, subject, text | No | Finding emails in a window on a Mac, offline |
| [Evermail Viewer](https://www.evermail.ai/download) for Windows and Linux | Sender, recipients, subject | No | Opening the PST in a window, also without internet |
| [Free PST viewer in the browser](https://www.evermail.ai/formats/pst) | Sender, recipients, subject | No | Reading folders and finding an email right away |
| [Evermail](https://www.evermail.ai/guides/open-large-pst-file) | Everything in the emails, indexed for quick searches | Yes, to servers in the EU | Searching again and again, or with colleagues |
| readpst, then Thunderbird or Apple Mail | Everything, in the mail program | No | Moving the mail into a mail program |

## Two things that go wrong with big files

1. **readpst leaves out Deleted Items** and doesn't say so, unless you add `-D`. [Our test](readpst-deleted-items-missing.md) lost 6,000 of 200,000 emails that way. This program adds it for you.
2. **Work on a copy if the PST is still in use.** Outlook locks a file it has open.

More: [free PST viewers compared](https://www.evermail.ai/compare/free-pst-viewers), [search a PST on Windows](search-pst-on-windows.md), [open a PST on a Mac](open-pst-on-mac.md), [size limits of PST and OST files](outlook-pst-ost-limits-and-orphaned-ost.md).
