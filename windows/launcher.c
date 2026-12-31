// pst-mbox-viewer.exe: runs pst-mbox-viewer.py with the Python that lies beside it, and passes everything on.
#include <windows.h>
#include <stdio.h>
#include <wchar.h>

// Ctrl+C reaches both programs. This one waits for the viewer, which cleans up its half-made folder first.
static BOOL WINAPI wait_for_viewer(DWORD event) { return event == CTRL_C_EVENT || event == CTRL_BREAK_EVENT; }

int wmain(void) {
    static wchar_t here[32768], command[65536];
    DWORD length = GetModuleFileNameW(NULL, here, 32768), code = 1;
    if (!length || length == 32768) return 1;
    *wcsrchr(here, L'\\') = 0;

    const wchar_t *rest = GetCommandLineW();  // the words after this program's own name, quotes untouched
    if (*rest == L'"') { rest = wcschr(rest + 1, L'"'); rest = rest ? rest + 1 : L""; }
    else rest += wcscspn(rest, L" \t");

    if (swprintf(command, 65536, L"\"%ls\\python\\python.exe\" -X utf8 \"%ls\\pst-mbox-viewer.py\"%ls", here, here, rest) < 0) return 1;
    STARTUPINFOW start = {.cb = sizeof start};
    PROCESS_INFORMATION viewer;
    SetConsoleCtrlHandler(wait_for_viewer, TRUE);
    if (!CreateProcessW(NULL, command, NULL, NULL, TRUE, 0, NULL, NULL, &start, &viewer)) {
        fwprintf(stderr, L"pst-mbox-viewer: the folder python is missing beside this program\n");
        return 1;
    }
    WaitForSingleObject(viewer.hProcess, INFINITE);
    GetExitCodeProcess(viewer.hProcess, &code);
    return (int)code;
}
