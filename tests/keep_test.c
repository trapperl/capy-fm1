/* SPDX-License-Identifier: GPL-3.0-only */
/* Updating keeps the levels, on the host: settings as 0.4 saved them (13 bytes, nine games) are there at the start.
 * Then the tunes: every one has a chord mark and a length for each note, and only letters that have a key. */
static void look(void);
#define CAPY_LOOP_HOOK look
#include "../firmware/src/capy.c"

__attribute__((constructor)) static void old_settings(void)
{
    static const uint8_t OLD[13] = {1, 0, 7, 1, 4, 9, 3, 2, 4, 5, 2, 3, 5};   /* quiet, letters, tune, 7 levels, a byte, 2 levels */
    host_save(host_set, SECTOR_MAX, OLD, sizeof OLD, "old settings", 0);
}
static void check(int ok, const char *what) { printf("KEEP %-62s %s\n", what, ok ? "ok" : "FAIL"); }
static void look(void)
{
    static uint32_t done;
    uint32_t i, ok = 1;
    if (done++) return;
    check(set.quiet == 1u && set.letters == 0u && set.song == 7u, "0.4's settings: QUIET, the letters and the tune");
    check(LVL(1) == 4u && LVL(2) == 9u && LVL(3) == 3u && LVL(4) == 2u && LVL(5) == 4u && LVL(6) == 5u && LVL(7) == 3u && LVL(8) == 5u,
          "0.4's settings: the levels of its nine games");
    check(LVL(G_DUET) == 1u, "... and DUET begins at 1");
    for (i = 0; i < NSONG; i++) {
        size_t n = strlen(SONG[i].notes);
        if (strlen(SONG[i].ch) != n || strlen(SONG[i].dur) != n || strspn(SONG[i].notes, "abcdefgCDEFGxyz") != n
            || strspn(SONG[i].ch, "CDEFGA-") != n || strspn(SONG[i].dur, "123456789") != n || strlen(SONG[i].name) > 21u) {
            printf("KEEP %s\n", SONG[i].name);
            ok = 0;
        }
    }
    check(ok && NSONG == 30u, "thirty tunes, each with a chord mark and a length for every note");
}
