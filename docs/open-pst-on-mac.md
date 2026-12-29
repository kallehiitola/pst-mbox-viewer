---
title: How to open a large PST file on a Mac without Outlook (2026)
description: Three free ways to open a PST on a Mac without Outlook. Search it in Terminal, read it in Safari, or bring it into Apple Mail.
---
# How to open a large PST file on a Mac without Outlook

Install one free program and search the PST in Terminal: `pst-mbox-viewer --search "invoice" archive.pst`. It works on Apple Silicon and Intel Macs, needs no Outlook and uploads nothing. Apple Mail can't open a PST by itself.

## 1. Search it in Terminal

```sh
brew install kallehiitola/evermail/pst-mbox-viewer
pst-mbox-viewer --search "invoice" ~/Desktop/archive.pst
```

The number at the start of each line opens that email: `pst-mbox-viewer --show 5017 ~/Desktop/archive.pst`.

## 2. Read it in Safari or Chrome

Open the [free PST viewer for Mac](https://www.evermail.ai/formats/pst-viewer-mac) and drop the file on it. Your folders and emails show up in the browser, a search box finds them by sender, recipient or subject, and the file is not uploaded.

## 3. Bring it into Apple Mail

After the first search there is a folder beside your PST, `archive.pst.mail`, with one MBOX file for each Outlook folder. In Apple Mail choose **File, Import Mailboxes, Files in mbox format** and pick that folder. Mail makes its own copy, so have the space for it.

## Which one?

| You want to | Use |
|---|---|
| Find one email in a big file | 1 |
| Look around in the folders | 2 |
| Keep using the mail in a mail program | 3 |
| Search it for years, or share it with colleagues | [Upload it once](https://www.evermail.ai/guides/open-pst-file-on-mac) |
