---
title: What opens a large MBOX file? (2026)
description: Search a Gmail Takeout or Thunderbird MBOX of many gigabytes offline with one free command, read it in the browser, or import it into Thunderbird up to 50 GB.
---
# What opens a large MBOX file?

On Windows, [download our free search program](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.0/pst-mbox-viewer-windows-x64.zip), unpack it and drag the MBOX file onto **Search a mail file**. On a Mac or Linux, one command does it: `pst-mbox-viewer --search "invoice" mail.mbox`. The first search reads the whole file and builds an index beside it, so the next ones take seconds or less. It is free and open source, and nothing is uploaded.

| Tool | Large files | Searches | Needs |
|---|---|---|---|
| pst-mbox-viewer (this one) | No limit of its own | Sender, recipients, subject, text, attachment names | Windows: unpack a ZIP. Mac and Linux: a terminal |
| [Evermail Viewer](https://www.evermail.ai/download), a free app | Opens files of many gigabytes | Sender, recipients, subject | One click to install on Mac, Windows or Linux. Works offline |
| [Free MBOX viewer in the browser](https://www.evermail.ai/formats/mbox) | Opens files of many gigabytes | Sender, recipients, subject | Only a browser. The file is not uploaded |
| Thunderbird with ImportExportTools NG | Up to 50 GB for one file | Everything, after it has indexed the mail | Free disk space as large as the file |
| Apple Mail, File, Import Mailboxes | Makes its own copy | Everything, after the import | A Mac |
| A text editor | Fails on files of several gigabytes | | |

## Search it, read an email, save it

```sh
pst-mbox-viewer --search "invoice acme" mail.mbox
pst-mbox-viewer --from anna --since 2019-01-01 --until 2019-12-31 mail.mbox
pst-mbox-viewer --show 5017 mail.mbox
pst-mbox-viewer --save 5017 --out ~/Desktop mail.mbox
```

## Google Takeout

You don't have to unpack the ZIP: `pst-mbox-viewer --search "boarding pass" takeout.zip` reads the mailbox inside it. If Google split your export into several ZIP files, run it on each.

## Search the same mail for years

The index makes later searches quick on your own computer. To search the same mail with colleagues, or from any computer, upload it once: [search a large MBOX file online](https://www.evermail.ai/guides/open-large-mbox-file).

## The test

A 22 GB MBOX of 332,516 invented emails, most with an attachment, on a Mac on 29 December 2026. One search went through the whole file and returned the one email we had hidden in it, number 200,000. The program used 54 MB of memory, because it reads one email at a time. That was version 0.4, which kept no index. Version 0.5 keeps one (`--no-index` turns it off).

Also tested: [MBOX files over 4 GB and over 50 GB in Thunderbird](thunderbird-large-mbox-test.md).
