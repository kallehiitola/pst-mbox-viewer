---
title: Open and search PST, OST and MBOX files without Outlook (2026)
description: Free, open-source viewer that searches a PST, OST, MBOX or Google Takeout file of many gigabytes on your own computer. macOS, Linux and Windows.
---
# Open and search PST, OST and MBOX files without Outlook

`pst-mbox-viewer` is a free, open-source program that searches an Outlook PST or OST file, a large MBOX file or a Google Takeout ZIP on your own computer. You don't need Outlook, nothing is uploaded, and your file is never changed.

**Windows:** [download the ZIP](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.1/pst-mbox-viewer-windows-x64.zip), unpack it and drag your file onto **Search a mail file**. Nothing to install.

**Mac:**

```sh
brew install kallehiitola/evermail/pst-mbox-viewer
pst-mbox-viewer --search "invoice acme" archive.pst
```

It searches senders, recipients, subjects, the text of every email and the names of attachments. The first search builds an index: on a PST with 200,000 emails it took 137 seconds, and every search after it less than one second.

## Which page do you need?

| Your question | Answer |
|---|---|
| My PST file is 20 GB. How do I search it without Outlook? | [Search a large PST without Outlook](search-large-pst-without-outlook.md) |
| How do I search a PST on Windows, offline and without Outlook? | [Search a PST on Windows](search-pst-on-windows.md) |
| What opens a large MBOX file? | [Open a large MBOX file](open-large-mbox-file.md) |
| How do I open a PST on a Mac? | [Open a PST on a Mac without Outlook](open-pst-on-mac.md) |
| Which free PST viewer shows every email? | [Free PST viewers compared](https://www.evermail.ai/compare/free-pst-viewers): what each free version shows, searches and saves |
| Why are emails missing after readpst? | [readpst leaves out Deleted Items unless you add -D](readpst-deleted-items-missing.md) |
| Does Thunderbird still have a 4 GB limit? | [MBOX files over 4 GB and over 50 GB in Thunderbird](thunderbird-large-mbox-test.md) |
| How do we keep a former employee's PST searchable? | [Keep a former employee's PST searchable](former-employee-pst-searchable.md) |
| All tested limits on two pages? | [Very large PST, OST and MBOX files: tested limits (PDF)](large-pst-ost-mbox-files-tested-limits-2026.pdf) |
| Outlook can't open my PST. Is my mail gone? | [What comes back from a damaged PST, tested](damaged-pst-recovery-test.md) |
| How big can a PST or OST file be? | [Outlook PST and OST size limits](outlook-pst-ost-limits-and-orphaned-ost.md) |

## No terminal?

Install [Evermail Viewer](https://www.evermail.ai/download), a free app from the same maker for Mac, Windows and Linux. It opens PST, OST and MBOX files in a window of its own, works without internet, searches by sender, recipient or subject, and uploads nothing. The Mac app also searches the text of every email. The same viewer also runs on a web page with nothing to install: [PST](https://www.evermail.ai/formats/pst), [MBOX](https://www.evermail.ai/formats/mbox).

Source code, tests and downloads: [github.com/kallehiitola/pst-mbox-viewer](https://github.com/kallehiitola/pst-mbox-viewer). Made by [Evermail](https://www.evermail.ai/), an email archive search service from Finland. The emails in our tests are invented.
