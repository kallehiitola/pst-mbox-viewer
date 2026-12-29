---
title: "readpst leaves out Deleted Items unless you add -D: tested on 200,000 emails (2026)"
description: Without -D, readpst skips the whole Deleted Items folder and gives no warning. A test with a 200,000-email PST, and the command that keeps everything.
---
# readpst leaves out Deleted Items unless you add -D

Without the `-D` option, readpst skips the whole Deleted Items folder and gives no warning. In our test PST of 200,000 emails, 6,000 were missing. With `-D`, all 200,000 came across.

```sh
readpst -r -D -o out archive.pst
```

## The test

| Command | Emails in the PST | Emails that came out |
|---|---|---|
| `readpst -r -o out archive.pst` | 200,000 | 194,000 |
| `readpst -r -D -o out archive.pst` | 200,000 | 200,000 |

readpst 0.6.76, 29 December 2026, a 2.4 GB Unicode PST of invented emails, 6,000 of them in Deleted Items.

## A second one: `-e` can drop an email

`readpst -e` writes every email as its own file and works in parallel. We ran it 100 times on the same PST of 158 emails (Ubuntu 24.04), and 15 runs left an email out. With `-j 0`, which turns the parallel work off, no run did.

```sh
readpst -e -D -j 0 -o out archive.pst
```

## Check your own file

Count the emails that came out and compare the number with Outlook's folder properties, or let [pst-mbox-viewer](https://github.com/kallehiitola/pst-mbox-viewer) do the conversion. It adds `-D` and lists every email with its number.

All readpst commands for Mac, Linux and Windows: [convert PST to MBOX with readpst](https://www.evermail.ai/guides/readpst-pst-to-mbox).
