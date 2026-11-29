#ifndef CTR_SAVE_RECLAIM_H
#define CTR_SAVE_RECLAIM_H

#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>

/*
 * A save copied into an Android app's external data by a file-transfer tool
 * is owned by another UID (the media provider): the app can read it but never
 * open it for writing, so every save fails. The directory is the app's own, so
 * the file can be replaced by a copy the app owns. The original is never
 * rewritten or deleted: it is renamed to `foreignPath` and kept as it was.
 * Returns true when `path` now holds a byte-identical, writable copy.
 * `scratch` is a temporary name next to `path`, same directory.
 */
static inline bool CtrSave_ReclaimForeign(const char *path, const char *scratch,
                                          const char *foreignPath)
{
    FILE *in = NULL, *out = NULL;
    char buf[4096];
    size_t n;
    bool ok = false;

    in = fopen(path, "rb");
    if (in == NULL)
        return false;
    out = fopen(scratch, "wb");
    if (out == NULL)
    {
        fclose(in);
        return false;
    }
    ok = true;
    while ((n = fread(buf, 1, sizeof(buf), in)) > 0)
    {
        if (fwrite(buf, 1, n, out) != n)
        {
            ok = false;
            break;
        }
    }
    if (ferror(in))
        ok = false;
    fclose(in);
    if (fclose(out) != 0)
        ok = false;
    if (!ok)
    {
        remove(scratch);
        return false;
    }
    /* Never over an earlier set-aside copy. */
    in = fopen(foreignPath, "rb");
    if (in != NULL)
    {
        fclose(in);
        remove(scratch);
        return false;
    }
    if (rename(path, foreignPath) != 0)
    {
        remove(scratch);
        return false;
    }
    if (rename(scratch, path) != 0)
    {
        rename(foreignPath, path);
        remove(scratch);
        return false;
    }
    return true;
}

#endif
