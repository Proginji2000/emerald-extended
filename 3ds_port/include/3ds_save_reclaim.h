#ifndef CTR_SAVE_RECLAIM_H
#define CTR_SAVE_RECLAIM_H

#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
#if defined(__ANDROID__)
#include <unistd.h>
#endif

/*
 * A save copied into an Android app's external data by a file-transfer tool
 * can be readable but not writable by the app (observed on the AYN Thor: the
 * file belongs to another owner). The directory is the app's own, so the save
 * is replaced by a copy the app owns.
 *
 * Order matters: `path` is never absent. The bytes are first copied to
 * `foreignPath` (a verified backup, never over an existing file) and to
 * `scratch`; then `scratch` replaces `path` in one rename. A failure or an
 * interruption at any step leaves `path` as it was, so the next start sees the
 * same save. Returns true when `path` now holds a byte-identical copy.
 */
static inline bool CtrSave_CopyFile(const char *from, const char *to, long *sizeOut)
{
    FILE *in = fopen(from, "rb"), *out;
    char buf[4096];
    size_t n;
    long total = 0;
    bool ok = true;

    if (in == NULL)
        return false;
    out = fopen(to, "wb");
    if (out == NULL)
    {
        fclose(in);
        return false;
    }
    while ((n = fread(buf, 1, sizeof(buf), in)) > 0)
    {
        if (fwrite(buf, 1, n, out) != n)
        {
            ok = false;
            break;
        }
        total += (long)n;
    }
    if (ferror(in))
        ok = false;
    fclose(in);
    if (fflush(out) != 0)
        ok = false;
#if defined(__ANDROID__)
    if (ok && fsync(fileno(out)) != 0)
        ok = false;
#endif
    if (fclose(out) != 0)
        ok = false;
    if (!ok)
        remove(to);
    else if (sizeOut != NULL)
        *sizeOut = total;
    return ok;
}

static inline bool CtrSave_ReclaimForeign(const char *path, const char *scratch,
                                          const char *foreignPath)
{
    FILE *probe;
    long backupSize = 0, copySize = 0;

    /* Any answer but "does not exist" (even an unreadable file) means taken. */
    probe = fopen(foreignPath, "rb");
    if (probe != NULL)
    {
        fclose(probe);
        return false;
    }
    if (errno != ENOENT)
        return false;
    if (!CtrSave_CopyFile(path, foreignPath, &backupSize))
        return false;
    if (!CtrSave_CopyFile(path, scratch, &copySize) || copySize != backupSize)
    {
        remove(scratch);
        remove(foreignPath);
        return false;
    }
    if (rename(scratch, path) != 0)
    {
        remove(scratch);
        remove(foreignPath);
        return false;
    }
    return true;
}

/*
 * Same, for a backup name that may already be taken by an earlier import:
 * the first of `foreignPath`, `foreignPath.2` ... `foreignPath.9` that is
 * free is used, so no earlier backup is ever overwritten. The name used is
 * written to `usedPath`. Returns false when every name is taken or the copy
 * fails, leaving `path` as it was.
 */
static inline bool CtrSave_ReclaimForeignNumbered(const char *path, const char *scratch,
                                                  const char *foreignPath,
                                                  char *usedPath, size_t usedSize)
{
    int n;

    for (n = 1; n <= 9; n++)
    {
        FILE *probe;
        int len = n == 1 ? snprintf(usedPath, usedSize, "%s", foreignPath)
                         : snprintf(usedPath, usedSize, "%s.%d", foreignPath, n);

        if (len < 0 || (size_t)len >= usedSize)
            return false;
        probe = fopen(usedPath, "rb");
        if (probe != NULL)
        {
            fclose(probe);
            continue;
        }
        if (errno != ENOENT)
            continue;
        return CtrSave_ReclaimForeign(path, scratch, usedPath);
    }
    return false;
}

#endif
