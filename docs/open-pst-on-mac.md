---
title: How to open a large PST file on a Mac without Outlook (2026)
description: Four free ways to open a PST on a Mac without Outlook. Install an app that opens it and searches every word offline, use Terminal, read it in Safari, or bring it into Apple Mail.
---
# How to open a large PST file on a Mac without Outlook

Install [Evermail for Mac](https://www.evermail.ai/download), a free app that opens the PST without internet, shows every email in your Outlook folders and searches every word of them. It has no limit on emails, files or file size. If you prefer Terminal, one command does the same. Both work on Apple Silicon and Intel Macs, need no Outlook and upload nothing. Apple Mail can't open a PST by itself.

## 1. Install an app that works offline

[Download Evermail for Mac](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/mac-1.1/Evermail-PST-MBOX-Viewer.dmg) (macOS 13 or later), open the file and drag Evermail to Applications. After that a double-click opens a PST. Type a word in the search box, and the app goes through the sender, the recipients, the subject and the text of every email in every folder. The app is signed and notarised by Apple, and it also saves and prints an email. With Homebrew: `brew install --cask kallehiitola/evermail/evermail-viewer`.

Prefer not to download anything? Open the [viewer page](https://www.evermail.ai/download) in Safari, press Get Evermail Viewer, then choose **File, Add to Dock** (macOS Sonoma 14 or later). In Chrome or Edge press **Install on this computer**; after that a PST also opens from Finder with **Open With**. Start it once with internet. From then on it opens without.

## 2. Search it in Terminal

For scripts, and for a search by date or attachment name:

```sh
brew install kallehiitola/evermail/pst-mbox-viewer
pst-mbox-viewer --search "invoice" ~/Desktop/archive.pst
```

The number at the start of each line opens that email: `pst-mbox-viewer --show 5017 ~/Desktop/archive.pst`.

## 3. Read it in Safari or Chrome

Open the [free PST viewer for Mac](https://www.evermail.ai/formats/pst-viewer-mac) and drop the file on it. Your folders and emails show up in the browser, a search box finds them by sender, recipient or subject, and the file is not uploaded.

## 4. Bring it into Apple Mail

After the first search there is a folder beside your PST, `archive.pst.mail`, with one MBOX file for each Outlook folder. In Apple Mail choose **File, Import Mailboxes, Files in mbox format** and pick that folder. Mail makes its own copy, so have the space for it.

## Check what a free version shows

Some free Mac viewers open only part of your mail. On 1 January 2027, in the makers' own words, MailTrove "reads the 10 newest" emails in each folder and Sherlock Forensics PST Viewer "previews 50 messages per folder with 3 file opens per day". Evermail for Mac shows every email and every result. The whole table: [free PST viewers compared](https://www.evermail.ai/compare/free-pst-viewers).

## Which one?

| You want to | Use |
|---|---|
| Open mail files and find a word in them, offline | 1 |
| Search from a script, or by date | 2 |
| Look around once, with nothing to install | 3 |
| Keep using the mail in a mail program | 4 |
| Search it for years, or share it with colleagues | [Upload it once](https://www.evermail.ai/guides/open-pst-file-on-mac) |
