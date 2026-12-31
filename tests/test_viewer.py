import base64
import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import pathlib
import shutil
import struct
import subprocess
import tarfile
import tempfile
import unittest
import zipfile
from unittest import mock

SCRIPT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "bin", "pst-mbox-viewer"))
loader = importlib.machinery.SourceFileLoader("pst_mbox_viewer", SCRIPT)
spec = importlib.util.spec_from_loader(loader.name, loader)
mod = importlib.util.module_from_spec(spec)
loader.exec_module(mod)


class InspectTests(unittest.TestCase):
    def test_unicode_pst_header(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "archive.pst")
            buf = bytearray(564)
            buf[0:4] = b"!BDN"
            struct.pack_into("<H", buf, 10, 23)
            buf[513] = 1
            with open(p, "wb") as f:
                f.write(buf)
            res = mod.inspect_file(p)
            self.assertEqual(res["format"], "pst")
            self.assertTrue(res["valid_signature"])
            self.assertEqual(res["pst_version"], 23)
            self.assertIn("Unicode", res["pst_type"])
            self.assertEqual(res["outlook_default_limit_gb"], 50.0)

    def test_ansi_pst_header(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "legacy.pst")
            buf = bytearray(564)
            buf[0:4] = b"!BDN"
            struct.pack_into("<H", buf, 10, 15)
            buf[461] = 0
            with open(p, "wb") as f:
                f.write(buf)
            res = mod.inspect_file(p)
            self.assertIn("ANSI", res["pst_type"])
            self.assertEqual(res["outlook_default_limit_gb"], 2.0)

    def test_mbox_stream(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "takeout.mbox")
            pathlib.Path(p).write_bytes(
                b"From a@example.com Mon Jan  1 00:00:00 2024\n"
                b"From: Alice <alice@acme.test>\n"
                b"Date: Mon, 01 Jan 2024 10:00:00 +0000\n"
                b"X-Gmail-Labels: Inbox,Important\n"
                b"\nHello\n"
                b"From b@example.com Tue Feb  2 00:00:00 2025\n"
                b"From: Bob <bob@acme.test>\n"
                b"Date: Sun, 02 Feb 2025 12:00:00 +0000\n"
                b"\nWorld\n"
            )
            res = mod.inspect_file(p)
            self.assertEqual(res["format"], "mbox")
            self.assertEqual(res["message_count"], 2)
            self.assertEqual(res["gmail_labeled_messages"], 1)
            self.assertEqual(res["date_range"]["earliest"], "2024-01-01")
            self.assertEqual(res["date_range"]["latest"], "2025-02-02")
            self.assertEqual(res["top_sender_domains"][0]["domain"], "acme.test")

    def test_zip_container(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "takeout.zip")
            with zipfile.ZipFile(p, "w") as z:
                z.writestr("Takeout/Mail/All mail.mbox", b"From x@y.z Mon Jan 1 00:00:00 2024\n\nHi\n")
            res = mod.inspect_file(p)
            self.assertEqual(res["format"], "zip")
            self.assertEqual(res["mail_files_found"], 1)


MBOX = (
    b"From 1@xxx Mon Jan 01 10:00:00 +0000 2024\r\n"
    b"From: =?utf-8?q?P=C3=A4ivi?= <paivi@acme.test>\r\nTo: bob@acme.test\r\nSubject: Offer\r\nDate: Mon, 01 Jan 2024 10:00:00 +0000\r\n"
    b"Content-Type: text/plain; charset=utf-8\r\nContent-Transfer-Encoding: base64\r\n\r\nVGhlIHF1YXJ0ZXJseSBidWRnZXQgaXMgcmVhZHkuCg==\r\n\r\n"
    b"From - Tue Feb 06 09:00:00 2024\n"
    b"From: Bob <bob@acme.test>\nSubject: Re: Offer \x1b[31m\nDate: Tue, 06 Feb 2024 09:00:00 +0000\n"
    b"Content-Type: multipart/mixed; boundary=B\n\n--B\nContent-Type: text/html\n\n<style>x</style><p>From now on the budget &amp; plan</p>\n"
    b"\nFrom Monday at noon we meet.\n--B\nContent-Type: application/pdf; name=invoice.pdf\nContent-Transfer-Encoding: base64\n\nJVBERg==\n--B--\n\n"
    b"From x@y Wed Mar 06 09:00:00 2024\nFrom: carol@other.test\nSubject: Lunch\n\nSoup\n"
)


class ReadMailTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "mail.mbox")
        with open(self.path, "wb") as f:
            f.write(MBOX)

    def tearDown(self):
        self.dir.cleanup()

    def numbers(self, **k):
        with open(self.path, "rb") as f:
            return [r["number"] for r, _ in mod.find_messages(((n, raw, "") for n, raw in enumerate(mod.iter_messages(f), 1)), **k)]

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = mod.main([*args])
        return code, out.getvalue(), err.getvalue()

    def test_messages_join_back_to_the_file_at_every_block_size(self):
        for size in (7, 64, 100, 1000, mod.BLOCK):
            with mock.patch.object(mod, "BLOCK", size), open(self.path, "rb") as f:
                got = list(mod.iter_messages(f))
            self.assertEqual(len(got), 3, size)
            self.assertEqual(b"".join(got), MBOX, size)
        self.assertEqual(mod.inspect_file(self.path)["message_count"], 3)

    def test_search_reads_encoded_text_html_names_and_filters(self):
        self.assertEqual(self.numbers(query="budget"), [1, 2])
        self.assertEqual(self.numbers(query='"quarterly budget"'), [1])
        self.assertEqual(self.numbers(query='"budget quarterly"'), [])
        self.assertEqual(self.numbers(query="p\u00e4ivi offer"), [1])
        self.assertEqual(self.numbers(query="invoice.pdf"), [2])
        self.assertEqual(self.numbers(query="budget & plan"), [2])
        self.assertEqual(self.numbers(sender="acme", since="2024-02-01"), [2])
        self.assertEqual(self.numbers(until="2024-01-31"), [1])

    def test_search_skips_attached_files_but_never_encoded_text(self):
        def part(headers, data):
            return b"--B\n" + headers + b"\nContent-Transfer-Encoding: base64\n\n" + base64.encodebytes(data) + b"\n"
        raw = (b"From a Mon Jan 01 10:00:00 2024\nSubject: s\nContent-Type: multipart/mixed; boundary=B\n\n"
               + part(b"Content-Type: application/pdf;\n name=big.pdf", b"secretword " * 5000)
               + part(b"Content-Type: text/plain; charset=utf-8", b"longtext " * 5000 + b"needle") + b"--B--\n")
        small = mod.without_files(raw)
        self.assertLess(len(small), len(raw) * 0.6)
        msg = mod.parse(small)
        self.assertEqual(mod.file_names(msg), ["big.pdf"])
        self.assertIn("needle", mod.body_text(msg))
        self.assertEqual(mod.body_text(msg), mod.body_text(mod.parse(raw)))
        for one in mod.iter_messages(io.BytesIO(MBOX)):
            self.assertEqual(mod.row(1, mod.parse(mod.without_files(one))), mod.row(1, mod.parse(one)))
            self.assertEqual(mod.body_text(mod.parse(mod.without_files(one))), mod.body_text(mod.parse(one)))

    def test_show_is_safe_for_the_terminal_and_save_never_overwrites(self):
        code, out, _ = self.run_main("--show", "2", self.path)
        self.assertEqual(code, 0)
        self.assertNotIn("\x1b", out)
        self.assertIn("budget & plan", out)
        self.assertIn("Attachments: invoice.pdf", out)
        self.assertEqual(self.run_main("--save", "2", "--out", self.dir.name, self.path)[0], 0)
        with open(os.path.join(self.dir.name, "message-2.eml"), "rb") as f:
            self.assertTrue(f.read().startswith(b"From: Bob"))
        code, _, err = self.run_main("--save", "2", "--out", self.dir.name, self.path)
        self.assertEqual(code, 1)
        self.assertIn("exists", err)
        self.assertEqual(self.run_main("--show", "9", self.path)[0], 1)

    def test_takeout_zip_and_tgz_open_without_unpacking(self):
        z = os.path.join(self.dir.name, "takeout.zip")
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as a:
            a.writestr("Takeout/Mail/Spam.mbox", b"From a Mon Jan 01 10:00:00 2024\n\nx\n")
            a.writestr("Takeout/Mail/All mail.mbox", MBOX)
        t = os.path.join(self.dir.name, "takeout.tgz")
        with tarfile.open(t, "w:gz") as a:
            a.add(self.path, "Takeout/Mail/All mail.mbox")
        for path in (z, t):
            code, out, err = self.run_main("--search", "budget", path)
            self.assertEqual((code, len(out.splitlines())), (0, 2), path)
            self.assertIn("All mail.mbox", err)

    def test_folder_from_readpst_is_searched_as_one(self):
        out_dir = os.path.join(self.dir.name, "out")
        for name in ("Inbox", "Sent Items"):
            os.makedirs(os.path.join(out_dir, name))
            pathlib.Path(out_dir, name, "mbox").write_bytes(MBOX)
        pathlib.Path(out_dir, "Inbox", "calendar").write_text("BEGIN:VCALENDAR")
        code, out, err = self.run_main("--search", "budget", out_dir)
        inbox = os.path.join(out_dir, "Inbox", "mbox")
        self.assertEqual((code, out.count("mbox\n")), (0, 2))
        self.assertIn(inbox, out)
        self.assertIn("4 email(s) in 2 mailbox(es)", err)
        _, out, _ = self.run_main("--json", "--search", "budget", out_dir)
        self.assertEqual(json.loads(out.splitlines()[0])["mailbox"], inbox)
        self.assertEqual([json.loads(line)["number"] for line in out.splitlines()], [1, 2, 4, 5])  # numbered through
        self.assertIn("quarterly budget", self.run_main("--show", "4", out_dir)[1])
        self.assertEqual(self.run_main("--show", "7", out_dir)[0], 1)
        self.assertEqual(self.run_main("--list", self.dir.name + "/out/Sent Items/")[0], 0)
        os.mkdir(os.path.join(self.dir.name, "empty"))
        self.assertIn("No MBOX file", self.run_main("--list", os.path.join(self.dir.name, "empty"))[2])
        with self.assertRaises(SystemExit):
            self.run_main(out_dir)

    def test_the_index_gives_the_same_answers_as_reading_the_mail(self):
        out_dir = os.path.join(self.dir.name, "out")
        for name in ("Inbox", "Sent Items"):
            os.makedirs(os.path.join(out_dir, name))
            pathlib.Path(out_dir, name, "mbox").write_bytes(MBOX)
        z = os.path.join(self.dir.name, "takeout.zip")
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as a:
            a.writestr("Takeout/Mail/All mail.mbox", MBOX)
        asked = [["--search", q] for q in ("budget", '"quarterly budget"', '"budget quarterly"', "p\u00e4ivi offer", "OFFER", "invoice.pdf", "budget & plan", "100%", "e")]
        asked += [["--from", "ACME"], ["--from", "acme", "--since", "2024-02-01"], ["--until", "2024-01-31"], ["--list"], ["--show", "3"], ["--show", "2"], ["--show", "99"]]
        for path, index in ((self.path, self.path + ".search-index"), (out_dir, os.path.join(out_dir, ".search-index")), (z, z + ".search-index")):
            plain = [self.run_main(*a, "--no-index", path)[:2] for a in asked]
            self.assertFalse(os.path.exists(index))
            first = self.run_main(*asked[0], path)
            self.assertEqual(first[:2], plain[0])
            self.assertIn("next search takes seconds", first[2])
            self.assertTrue(os.path.isfile(index))
            with mock.patch.object(mod, "find_messages", side_effect=AssertionError("read the mail again")):
                self.assertEqual([self.run_main(*a, path)[:2] for a in asked], plain, path)
        self.assertEqual([n for n in os.listdir(self.dir.name) if ".search-index." in n], [])

    def test_the_index_is_left_when_the_mail_changes_or_the_search_stops(self):
        self.run_main("--search", "soup", self.path)
        with open(self.path, "ab") as f:
            f.write(b"\nFrom x@y Thu Mar 07 09:00:00 2024\nSubject: More soup\n\nyes\n")
        self.assertIn("2 email(s)", self.run_main("--search", "soup", self.path)[2])
        self.assertIn("2 email(s)", self.run_main("--search", "soup", self.path)[2])
        os.remove(self.path + ".search-index")
        with mock.patch.object(mod, "print_matches", side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.run_main("--search", "soup", self.path)
        self.assertEqual(os.listdir(self.dir.name), ["mail.mbox"])
        pathlib.Path(self.path + ".search-index").write_text("not an index")
        self.assertIn("2 email(s)", self.run_main("--search", "soup", self.path)[2])

    def test_a_folder_we_may_not_write_to_and_a_full_disk_are_still_searched(self):
        with mock.patch.object(mod.tempfile, "mkstemp", side_effect=PermissionError):
            self.assertIn("1 email(s)", self.run_main("--search", "soup", self.path)[2])
        with mock.patch.object(mod.sqlite3, "connect", side_effect=lambda f, real=mod.sqlite3.connect: mock.Mock(wraps=real(f), execute=mock.Mock(side_effect=mod.sqlite3.OperationalError("disk is full")))):
            code, _, err = self.run_main("--search", "soup", self.path)
        self.assertEqual(code, 0)
        self.assertIn("No index kept: disk is full", err)
        self.assertIn("1 email(s)", err)
        self.assertEqual(os.listdir(self.dir.name), ["mail.mbox"])

    def test_other_files_get_a_plain_refusal(self):
        code, _, err = self.run_main("--list", SCRIPT)
        self.assertEqual(code, 1)
        self.assertIn("is not a PST, OST or MBOX file", err)


    def test_words_keep_apostrophes_and_quoted_phrases(self):
        self.assertEqual(mod.words_of('Anna\'s "Quarterly Budget" 2019'), ["anna's", "quarterly budget", "2019"])

    def test_asking_searches_reads_and_goes_on_after_a_mistake(self):
        answers = iter(['"quarterly budget"', "1", "999", ""])
        with mock.patch("builtins.input", lambda _: next(answers)):
            code, out, err = self.run_main("--ask", self.path)
        self.assertEqual(code, 0)
        self.assertIn("Offer", out)
        self.assertIn("Subject: ", out)
        self.assertIn("No email with this number: 999", err)
        self.assertIsNone(next(answers, None))


@unittest.skipIf(os.name == "nt", "the stand-in readpst is a shell script")
class PstTests(unittest.TestCase):
    """A stand-in readpst; RealPstTests runs the real one."""

    run_main = ReadMailTests.run_main

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.pst = os.path.join(self.dir.name, "old mail.PST")
        pathlib.Path(self.pst).write_bytes(b"!BDN" + bytes(600))
        self.log = os.path.join(self.dir.name, "log")
        self.tool(f"echo \"run $6\" >> '{self.log}'; mkdir -p \"$5/Inbox\"; cp '{self.dir.name}/m' \"$5/Inbox/mbox\"; printf 'Folder \\033[31mInbox\\n'")
        pathlib.Path(self.dir.name, "m").write_bytes(MBOX)

    def tearDown(self):
        self.dir.cleanup()

    def tool(self, script):
        os.makedirs(os.path.join(self.dir.name, "bin"), exist_ok=True)
        path = os.path.join(self.dir.name, "bin", "readpst")
        pathlib.Path(path).write_text("#!/bin/sh\n" + script + "\n")
        os.chmod(path, 0o755)

    def open(self, *args):
        with mock.patch.dict(os.environ, PATH=os.path.join(self.dir.name, "bin") + ":/usr/bin:/bin"):
            return self.run_main(*args, self.pst)

    def test_a_pst_is_converted_once_then_searched_and_read_by_number(self):
        code, out, err = self.open("--search", "budget")
        self.assertEqual((code, out.count("Offer")), (0, 2))
        self.assertIn("readpst", err)
        self.assertNotIn("\x1b", err)
        self.assertIn("quarterly budget", self.open("--show", "1")[1])
        self.assertEqual(pathlib.Path(self.log).read_text(), "run -D\n")

    def test_a_changed_pst_never_reuses_or_deletes_the_old_folder(self):
        self.open("--list")
        with open(self.pst, "ab") as f:
            f.write(b"more")
        code, _, err = self.open("--list")
        self.assertEqual(code, 1)
        self.assertIn("does not belong to this version", err)
        self.assertTrue(os.path.isfile(os.path.join(self.pst + ".mail", "Inbox", "mbox")))

    def test_a_failed_conversion_leaves_nothing_behind(self):
        self.tool("mkdir -p \"$5/Inbox\"; exit 1")
        before = sorted(os.listdir(self.dir.name))
        code, _, err = self.open("--list")
        self.assertEqual(code, 1)
        self.assertIn("could not read", err)
        self.assertEqual(sorted(os.listdir(self.dir.name)), before)

    def test_no_readpst_or_no_room_is_said_plainly(self):
        os.remove(os.path.join(self.dir.name, "bin", "readpst"))
        with mock.patch.object(mod.shutil, "which", return_value=None):
            self.assertIn("brew install libpst", self.open("--list")[2])
        with mock.patch.object(mod.shutil, "which", return_value="readpst"), \
                mock.patch.object(mod.shutil, "disk_usage", return_value=mock.Mock(free=10)):
            self.assertIn("not enough room", self.open("--list")[2])


SAMPLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample.pst")


def move_mail(data: bytes, by: int):
    """The header and the rest of a Unicode PST whose every page and block starts `by` bytes further into the file."""
    body = bytearray(data)

    def shift(at):
        old = struct.unpack_from("<Q", body, at)[0]
        struct.pack_into("<Q", body, at, old + by)
        return old

    def tree(page):
        entries, size, level, kind = body[page + 488], body[page + 490], body[page + 491], body[page + 496]
        for at in range(page, page + entries * size, size):
            if level:
                tree(shift(at + 16))
            elif kind == 0x80:  # the list of blocks
                shift(at + 8)

    tree(shift(224))
    tree(shift(240))
    return bytes(body[:564]), bytes(body)


@unittest.skipUnless(shutil.which("readpst"), "readpst is not installed")
class RealPstTests(unittest.TestCase):
    run_main = ReadMailTests.run_main

    def test_mail_past_the_first_4_gb_is_found(self):
        head, body = move_mail(pathlib.Path(SAMPLE).read_bytes(), 5 * 1024 ** 3)
        with tempfile.TemporaryDirectory() as d:
            pst = os.path.join(d, "big.pst")
            with open(pst, "wb") as f:
                if os.name == "nt":
                    subprocess.run(["fsutil", "sparse", "setflag", pst], check=True)
                f.write(head)
                f.seek(5 * 1024 ** 3)
                f.write(body)
            self.assertIn("473 email(s) in 4 mailbox(es)", self.run_main("--list", pst)[2])

    def test_a_folder_name_windows_refuses_loses_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            pst = os.path.join(d, "P\u00e4iv\u00e4 & co.pst")
            pathlib.Path(pst).write_bytes(pathlib.Path(SAMPLE).read_bytes().replace("Inbox".encode("utf-16-le"), "In?\u00f6x".encode("utf-16-le")))
            code, out, err = self.run_main("--list", pst)
            self.assertIn("473 email(s) in 4 mailbox(es)", err)
            self.assertIn("In_\u00f6x" if os.name == "nt" else "In?\u00f6x", out)

    def test_the_sample_pst_opens_whole(self):
        with tempfile.TemporaryDirectory() as d:
            pst = shutil.copy(SAMPLE, d)
            before = pathlib.Path(pst).read_bytes()
            code, _, err = self.run_main("--list", pst)
            self.assertEqual(code, 0)
            self.assertIn("473 email(s) in 4 mailbox(es)", err)
            code, out, _ = self.run_main("--search", "invoice", pst)
            self.assertIn("nvoice", out)
            self.assertIn("Subject: ", self.run_main("--show", "473", pst)[1])
            self.assertEqual(pathlib.Path(pst).read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
