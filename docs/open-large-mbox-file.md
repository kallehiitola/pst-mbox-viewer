---
title: What opens a large MBOX file? (2026)
description: Search a Gmail Takeout or Thunderbird MBOX of many gigabytes offline with one free command, read it in the browser, or import it into Thunderbird up to 50 GB.
---
# What opens a large MBOX file?

`pst-mbox-viewer` searches a large MBOX file in one command, on macOS, Linux and Windows: `pst-mbox-viewer --search "invoice" mail.mbox`. It reads one email at a time, so the file can be far larger than your computer's memory. It is free and open source, and nothing is uploaded.

| Tool | Large files | Searches | Needs |
|---|---|---|---|
| pst-mbox-viewer (this one) | No limit of its own | Sender, recipients, subject, text, attachment names | A terminal |
| [Free MBOX viewer in the browser](https://www.evermail.ai/formats/mbox) | Opens files of many gigabytes | See the page | Only a browser. The file is not uploaded |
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

A search from start to end takes longer the larger the file is. If you search the same mail often, or with colleagues, let a program index it once: [search a large MBOX file online](https://www.evermail.ai/guides/open-large-mbox-file).

Tested: [MBOX files over 4 GB and over 50 GB in Thunderbird](thunderbird-large-mbox-test.md).
