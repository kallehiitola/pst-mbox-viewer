# Evermail PST & MBOX Viewer (`pst-mbox-viewer`)

**Open, search and read Outlook PST and OST files, multi-gigabyte MBOX files and Google Takeout ZIPs on your own computer. No Outlook, nothing uploaded, and your file is never changed.**

Questions answered one by one: [20 GB PST without Outlook](https://kallehiitola.github.io/pst-mbox-viewer/search-large-pst-without-outlook), [PST on Windows, offline](https://kallehiitola.github.io/pst-mbox-viewer/search-pst-on-windows), [large MBOX file](https://kallehiitola.github.io/pst-mbox-viewer/open-large-mbox-file), [PST on a Mac](https://kallehiitola.github.io/pst-mbox-viewer/open-pst-on-mac), [emails missing after readpst](https://kallehiitola.github.io/pst-mbox-viewer/readpst-deleted-items-missing), [Thunderbird and 50 GB files](https://kallehiitola.github.io/pst-mbox-viewer/thunderbird-large-mbox-test), [what comes back from a damaged PST](https://kallehiitola.github.io/pst-mbox-viewer/damaged-pst-recovery-test), [what free PST viewers show and what they hold back](https://www.evermail.ai/compare/free-pst-viewers?utm_source=github-pst-mbox-inspect).

macOS, Linux and Windows. One Python file, MIT licence. Made by [Evermail](https://www.evermail.ai/?utm_source=github-pst-mbox-inspect), the email archive search service from Finland.

## Open and search a PST file without Outlook

**On Windows 10 or 11:** [download the ZIP](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.1/pst-mbox-viewer-windows-x64.zip), unpack it and drag your PST onto **Search a mail file**. Type the words to find, then an email's number to read it. Everything is inside: no Outlook, no Python, no installation. In a terminal it is `pst-mbox-viewer`, with the same options as below.

**On a Mac,** with [Homebrew](https://brew.sh):

```sh
brew install kallehiitola/evermail/pst-mbox-viewer

# Find emails in the PST
pst-mbox-viewer --search "invoice acme" archive.pst

# Read email number 5017, or save it with its attachments as an .eml file
pst-mbox-viewer --show 5017 archive.pst
pst-mbox-viewer --save 5017 --out ~/Desktop archive.pst
```

The first command reads the whole PST once, with the free program [readpst](https://www.five-ten-sg.com/libpst/), which Homebrew installs along with this viewer and the Windows ZIP has inside. It keeps the emails in a folder beside the PST, `archive.pst.mail`, with one MBOX file for each Outlook folder. Have free disk space of one and a half times the PST, and delete the folder when you are done.

**The next search takes a second.** The first search also keeps an index of the text. On a 2.4 GB PST with 200,000 emails the first search took 137 seconds, and every later one less than one second. `--show` and `--list` use it too.

OST files open the same way, without Exchange and without the account they came from.

**Ubuntu and Debian:** `sudo apt install pst-utils`, then get the viewer as shown under [Install](#install).

**Don't want to use a terminal?** Install [Evermail Viewer](https://www.evermail.ai/download?utm_source=github-pst-mbox-inspect), a free app for Mac, Windows and Linux. On a Mac you can also [download it as a .dmg](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/mac-1.1/Evermail-PST-MBOX-Viewer.dmg) or run `brew install --cask kallehiitola/evermail/evermail-viewer`. It opens PST, OST and MBOX files in a window of its own, works without internet, searches by sender, recipient or subject, and uploads nothing. The Mac app also searches the text of every email. No Outlook, no account. Or read one file on the [PST viewer page](https://www.evermail.ai/formats/pst?utm_source=github-pst-mbox-inspect) with nothing to install. On Windows, the free [Evermail app from the Microsoft Store](https://apps.microsoft.com/detail/9NC4V0FKP7F5) opens the same files from File Explorer: right-click the PST, choose Open with, then Evermail.

**Want the PST in Apple Mail?** After the first command, choose File, Import Mailboxes, Files in mbox format, and pick the `archive.pst.mail` folder.

## Open a large MBOX file

```sh
# List every email: number, date, sender, subject
pst-mbox-viewer --list "All mail Including Spam and Trash.mbox"

# Find emails with both words, or with an exact phrase
pst-mbox-viewer --search "invoice acme" mail.mbox
pst-mbox-viewer --search '"quarterly budget"' mail.mbox

# Narrow by sender and date
pst-mbox-viewer --from anna --since 2019-01-01 --until 2019-12-31 mail.mbox

# Read email number 5017, then save it with its attachments as an .eml file
pst-mbox-viewer --show 5017 mail.mbox
pst-mbox-viewer --save 5017 --out ~/Desktop mail.mbox
```

The file is read from start to end, one message at a time, so a mailbox far larger than your computer's memory opens. In our test it found one email among 332,516 in a 22 GB MBOX file and used 54 MB of memory. Search looks in the sender, recipients, subject, text and attachment names, and reads encoded and HTML-only emails as text. It does not look inside attached files.

The first search keeps an index beside the file, `mail.mbox.search-index`, so the next one doesn't read the mailbox again. If the mailbox changes, the index is made again. It holds the text of your emails: delete it when you are done, or add `--no-index` to keep none.

## Open a Google Takeout ZIP without unpacking it

```sh
pst-mbox-viewer --search "boarding pass" takeout-20261223T090000Z-001.zip
```

The largest mailbox inside the `.zip` or `.tgz` is read straight from the archive. Run the tool with no options to see every mail file inside.

## Using readpst yourself

**Looking for `readpst.exe`?** The [Windows ZIP](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.1/pst-mbox-viewer-windows-x64.zip) has one in its `readpst` folder, built from the source in public. It has [one repair](windows/readpst.patch): Outlook allows folder names with characters that Windows refuses, such as `?`, and the unchanged program stops at the first one.

**Add `-D` to get the Deleted Items folder.** Without it, readpst (0.6.76) leaves that folder out and says nothing. In our test PST of 200,000 emails that was 6,000 of them. This viewer adds it for you.

**Add `-j 0` if you save every email as its own file.** We ran `readpst -e` (version 0.6.76, Ubuntu 24.04) 100 times on the same PST of 158 emails, and 15 of the runs left an email out. With `readpst -e -j 0`, which turns its parallel work off, none of 100 did. Neither did any of 100 runs of `readpst -r`, which is what this viewer uses. All commands and pitfalls: [convert PST to MBOX with readpst](https://www.evermail.ai/guides/readpst-pst-to-mbox?utm_source=github-pst-mbox-inspect).

## Import a large MBOX or a PST into Thunderbird

Want the mail in a mail program instead? Thunderbird takes MBOX files with the free add-on [ImportExportTools NG](https://addons.thunderbird.net/addon/importexporttools-ng/). We tested version 15.0.4 with Thunderbird 162 on 25 December 2026:

| MBOX file | What happens |
|---|---|
| 5.2 GB, 52,739 emails | Imported whole. The old 4 GB limit is gone |
| Over 50 GB | Skipped. You get an empty folder with the file's name |

For a PST, convert it with `readpst -D -o out archive.pst`, **without `-r`**. You get `Inbox.mbox`, `Sent Items.mbox` and so on, and the add-on imports the whole folder at once (**Import mbox Files**, **All mbox Files from directory**). With `-r` every file is called `mbox`, and so are the folders in Thunderbird. All the clicks: [import MBOX and PST files into Thunderbird](https://www.evermail.ai/guides/import-mbox-pst-thunderbird?utm_source=github-pst-mbox-inspect).

## Check an Outlook PST or OST file

```sh
pst-mbox-viewer archive.pst
```

Without an option you see whether the file has a valid Outlook header, whether it is the old ANSI format (2 GB limit) or Unicode (50 GB default limit), and how much room is left. To search years of PST mail again and again, or together with colleagues, [upload the PST to Evermail](https://www.evermail.ai/guides/open-large-pst-file?utm_source=github-pst-mbox-inspect). Files are processed in the EU.

## Install

**macOS and Linux (Homebrew)**

```sh
brew install kallehiitola/evermail/pst-mbox-viewer
```

**Windows.** [Download the ZIP](https://github.com/kallehiitola/pst-mbox-viewer/releases/download/v0.6.1/pst-mbox-viewer-windows-x64.zip) and unpack it. Windows may ask whether you trust it, because the small start file is not signed; the Python inside is the signed one from python.org. The [workflow that builds and tries it](.github/workflows/windows.yml) is public.

**Without Homebrew.** You need [Python](https://www.python.org/downloads/) 3.9 or newer.

```sh
git clone https://github.com/kallehiitola/pst-mbox-viewer.git
python pst-mbox-viewer/bin/pst-mbox-viewer --list mail.mbox
```

## Which tool for which job

| You want to | Use |
|---|---|
| Find or read emails in a PST, OST, MBOX or Takeout ZIP, offline | This viewer |
| Read a PST, OST or MBOX file in the browser and search it by sender or subject, with no install and no upload | Evermail's free [PST viewer for Windows](https://www.evermail.ai/formats/pst-viewer-windows?utm_source=github-pst-mbox-inspect), [PST viewer for Mac](https://www.evermail.ai/formats/pst-viewer-mac?utm_source=github-pst-mbox-inspect), [MBOX viewer for Windows](https://www.evermail.ai/formats/mbox-viewer-windows?utm_source=github-pst-mbox-inspect) or [PST viewer for any computer](https://www.evermail.ai/formats/pst?utm_source=github-pst-mbox-inspect) |
| Open PST, OST and MBOX files offline in a window, without a terminal | [Evermail Viewer](https://www.evermail.ai/download?utm_source=github-pst-mbox-inspect), free for Mac, Windows and Linux. On a Mac the app searches every word of every email |
| Look inside an MBOX or Takeout ZIP in the browser, with no install | [Evermail's free MBOX inspector](https://www.evermail.ai/tools/mbox-checker?utm_source=github-pst-mbox-inspect) (the file stays on your computer) |
| Search years of PST, OST or MBOX mail again and again, or together with colleagues | [Evermail](https://www.evermail.ai/guides/open-large-mbox-file?utm_source=github-pst-mbox-inspect): upload once, search in the browser |
| Ask Claude about the mail in an old archive | [Evermail's MCP server](https://www.evermail.ai/guides/connect-ai-to-gmail-takeout-and-pst?utm_source=github-pst-mbox-inspect) |
| Move the mail into a mail program | Thunderbird or Apple Mail: [how to import](https://www.evermail.ai/guides/import-mbox-pst-thunderbird?utm_source=github-pst-mbox-inspect) |

## For scripts

`--json` gives one JSON object per email with `--list` and `--search`, and one report per file without them.

```sh
pst-mbox-viewer --json --search invoice mail.mbox
pst-mbox-viewer --json archive.pst takeout.zip
```

## Guides

- [How to open and search a large MBOX file](https://www.evermail.ai/guides/open-large-mbox-file?utm_source=github-pst-mbox-inspect)
- [How to convert PST to MBOX with readpst](https://www.evermail.ai/guides/readpst-pst-to-mbox?utm_source=github-pst-mbox-inspect)
- [How to open a large PST file without Outlook](https://www.evermail.ai/guides/open-large-pst-file?utm_source=github-pst-mbox-inspect)
- [How to open a PST file on Mac without Outlook](https://www.evermail.ai/guides/open-pst-file-on-mac?utm_source=github-pst-mbox-inspect)
- [Google Takeout email too big to open](https://www.evermail.ai/guides/google-takeout-email-too-big-to-open?utm_source=github-pst-mbox-inspect)
- [Convert PST to PDF](https://www.evermail.ai/convert/pst-to-pdf?utm_source=github-pst-mbox-inspect), [PST to EML](https://www.evermail.ai/convert/pst-to-eml?utm_source=github-pst-mbox-inspect), [PST to CSV](https://www.evermail.ai/convert/pst-to-csv?utm_source=github-pst-mbox-inspect) and [MBOX to PDF](https://www.evermail.ai/convert/mbox-to-pdf?utm_source=github-pst-mbox-inspect)
- [How to open an orphaned Outlook OST file without Exchange](https://www.evermail.ai/guides/open-orphaned-ost-file-without-exchange?utm_source=github-pst-mbox-inspect)
- [Outlook PST and OST size limits, and orphaned OST files](docs/outlook-pst-ost-limits-and-orphaned-ost.md)

## Licence

MIT. The Windows ZIP also holds [readpst](https://github.com/pst-format/libpst) (GPL) and Python, with their licences; the source of readpst and its libraries is beside the ZIP on the release page. Maintained by Ludoitte Oy, the company behind Evermail.
