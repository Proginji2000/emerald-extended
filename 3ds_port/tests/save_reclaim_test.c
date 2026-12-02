#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
#include "3ds_save_reclaim.h"

static void put(const char *p, const char *d, size_t n)
{
    FILE *f = fopen(p, "wb");
    assert(f && fwrite(d, 1, n, f) == n);
    fclose(f);
}

int main(void)
{
    char dir[] = "/tmp/save_reclaim_XXXXXX";
    char sav[256], tmp[256], aside[256];
    char data[8192], back[8192];
    FILE *f;

    assert(mkdtemp(dir));
    snprintf(sav, sizeof sav, "%s/a.sav", dir);
    snprintf(tmp, sizeof tmp, "%s/a.sav.tmp", dir);
    snprintf(aside, sizeof aside, "%s/a.sav.foreign-owner", dir);
    for (size_t i = 0; i < sizeof data; i++)
        data[i] = (char)(i * 31 + 7);

    /* a read-only file stands for one owned by another UID */
    put(sav, data, sizeof data);
    chmod(sav, 0444);
    if (geteuid() != 0)
        assert((f = fopen(sav, "r+b")) == NULL);
    assert(CtrSave_ReclaimForeign(sav, tmp, aside));
    assert((f = fopen(sav, "r+b")) != NULL);
    assert(fread(back, 1, sizeof back, f) == sizeof back && !memcmp(back, data, sizeof data));
    fclose(f);
    assert((f = fopen(aside, "rb")) != NULL);   /* verified backup kept */
    assert(fread(back, 1, sizeof back, f) == sizeof back && !memcmp(back, data, sizeof data));
    fclose(f);
    assert(access(tmp, F_OK) != 0);

    /* an earlier set-aside copy is never overwritten */
    chmod(sav, 0444);
    assert(!CtrSave_ReclaimForeign(sav, tmp, aside));
    assert(access(tmp, F_OK) != 0);

    /* the numbered variant keeps the earlier copy and uses the next free name */
    {
        char used[256], second[264];

        snprintf(second, sizeof second, "%s.2", aside);
        chmod(sav, 0444);
        assert(CtrSave_ReclaimForeignNumbered(sav, tmp, aside, used, sizeof used));
        assert(!strcmp(used, second));
        assert((f = fopen(sav, "r+b")) != NULL);
        fclose(f);
        assert((f = fopen(second, "rb")) != NULL);
        assert(fread(back, 1, sizeof back, f) == sizeof back && !memcmp(back, data, sizeof data));
        fclose(f);
        assert(access(aside, F_OK) == 0);        /* the first copy is untouched */
        assert(access(tmp, F_OK) != 0);
        remove(second);
    }

    /* saturation: with all nine backup names taken the reclaim is refused and nothing is overwritten */
    {
        char used[256], name[264];

        for (int k = 2; k <= 9; k++)
        {
            snprintf(name, sizeof name, "%s.%d", aside, k);
            put(name, "keep", 4);
        }
        chmod(sav, 0444);
        assert(!CtrSave_ReclaimForeignNumbered(sav, tmp, aside, used, sizeof used));
        assert(access(tmp, F_OK) != 0);
        for (int k = 2; k <= 9; k++)
        {
            char c[8];

            snprintf(name, sizeof name, "%s.%d", aside, k);
            assert((f = fopen(name, "rb")) != NULL);
            assert(fread(c, 1, sizeof c, f) == 4 && !memcmp(c, "keep", 4));
            fclose(f);
            remove(name);
        }
        assert(access(aside, F_OK) == 0);
    }

    /* an unreadable earlier set-aside copy is still "taken" */
    chmod(sav, 0444);
    chmod(aside, 0000);
    if (geteuid() != 0)
    {
        assert(!CtrSave_ReclaimForeign(sav, tmp, aside));
        assert(access(tmp, F_OK) != 0);
    }
    chmod(aside, 0644);

    /* a failed install leaves the save in place and no residue */
    remove(aside);
    assert(mkdir(tmp, 0700) == 0);           /* the scratch name is a directory */
    assert(!CtrSave_ReclaimForeign(sav, tmp, aside));
    assert(access(aside, F_OK) != 0);
    assert((f = fopen(sav, "rb")) != NULL);
    assert(fread(back, 1, sizeof back, f) == sizeof back && !memcmp(back, data, sizeof data));
    fclose(f);
    rmdir(tmp);

    /* missing source */
    remove(sav);
    assert(!CtrSave_ReclaimForeign(sav, tmp, aside));

    remove(aside);
    rmdir(dir);
    puts("save_reclaim_test: PASS");
    return 0;
}
