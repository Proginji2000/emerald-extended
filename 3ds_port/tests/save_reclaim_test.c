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
    assert((f = fopen(aside, "rb")) != NULL);   /* original kept untouched */
    assert(fread(back, 1, sizeof back, f) == sizeof back && !memcmp(back, data, sizeof data));
    fclose(f);
    assert(access(tmp, F_OK) != 0);

    /* an earlier set-aside copy is never overwritten */
    chmod(sav, 0444);
    assert(!CtrSave_ReclaimForeign(sav, tmp, aside));
    assert(access(tmp, F_OK) != 0);

    /* missing source */
    remove(sav);
    assert(!CtrSave_ReclaimForeign(sav, tmp, aside));

    remove(aside);
    rmdir(dir);
    puts("save_reclaim_test: PASS");
    return 0;
}
