---
title: "MBOX files over 4 GB and over 50 GB in Thunderbird: what ImportExportTools NG really does (2026 test)"
description: A 5.2 GB MBOX imports in one piece, so the old 4 GB limit is gone. A file over 50 GB is skipped and leaves an empty folder. Tested with Thunderbird 162.
---
# MBOX files over 4 GB and over 50 GB in Thunderbird

A 5.2 GB MBOX with 52,739 emails imported into Thunderbird 162 in one piece, so the old 4 GB limit is gone. A 51 GB file was skipped and left an empty folder behind.

| MBOX file | What ImportExportTools NG 15.0.4 did |
|---|---|
| 5.2 GB, 52,739 emails | Imported all of them, also those past the 4 GB mark |
| Over 50 GB | Skipped it. An empty folder with the file's name stays, and the file counts as imported |

Tested on 25 December 2026 on a Mac, with invented emails.

## How to import a large MBOX

1. In Thunderbird, right-click **Local Folders**.
2. Choose **ImportExportTools NG**, then **Import mbox Files**.
3. Open the new folder and wait until Thunderbird has listed the emails.

Thunderbird makes its own copy, so have as much free space as the file is large.

## Is the file over 50 GB?

Search it without importing it: `pst-mbox-viewer --search "invoice" mail.mbox` reads the file from start to end, one email at a time. [More about large MBOX files](open-large-mbox-file.md).

Every click, also for PST files: [import MBOX and PST files into Thunderbird](https://www.evermail.ai/guides/import-mbox-pst-thunderbird).
