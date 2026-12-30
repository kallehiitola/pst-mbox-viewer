---
title: "Outlook can't open my PST: what comes back from a damaged file, tested (2026)"
description: We damaged one PST in eight ways and counted the emails that readpst and Evermail could still read. Two kinds of damage lost nothing, three lost everything.
---
# Outlook can't open my PST: what comes back from a damaged file

Often most of it. When Outlook can't open a PST, the emails can still be in the file while the index that points to them is broken. We damaged one PST of 473 emails in eight ways and counted what two programs could still read.

| What happened to the file | Emails readpst found | Emails Evermail found |
|---|---|---|
| Nothing, the whole file | 473 | 473 |
| The place where the index starts was wiped | 0 | 473 |
| The last 1% is missing (a copy that stopped early) | 473 | 473 |
| The last 10% is missing | 0 | 359 |
| The last 25% is missing | 0 | 0 |
| The last half is missing | 0 | 0 |
| A tenth of the file, in the middle, is empty | 407 | 407 |
| 1% of the file is bad sectors | 464 | 463 |
| The first 512 bytes are gone | 0 | 0 |

Tested on 30 December 2026 with readpst 0.6.76 and the reader Evermail runs, on a 2.4 MB Unicode PST of invented emails. One file and one way of making each damage: yours can give more or less.

## What to try, in this order

1. **Copy the file again.** If the PST came from another disk, a backup or a download, the copy may have stopped early. Compare the sizes.
2. **Microsoft's free repair tool.** On Windows with Outlook, run SCANPST.EXE on a copy. It changes the file it repairs.
3. **readpst**, free on Mac and Linux: `readpst -r -D -o out archive.pst`. It reads files with damage in the middle, and stops when it can't find the index.
4. **[Evermail's PST repair](https://www.evermail.ai/tools/pst-repair)** searches the damaged file for emails when the index is gone. You upload the file, up to 5 GB, to servers in the EU and see free how many emails came back. Saving them needs a paid plan.

## What nobody can bring back

Emails in a part of the file that was overwritten or is missing. A PST of 0 KB has no mail in it.

We make Evermail, so read our column with that in mind. The table shows the damage where it does no better, too.
