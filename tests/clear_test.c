/* SPDX-License-Identifier: GPL-3.0-only */
/* Clearing the progress (EDIT held 5 s in the games), on the host: short presses, a hold of 3 s, and one of 6 s outside the
 * games change nothing; the full hold puts every game at level 1, and what is saved says so too. The presses are in
 * tests/scripts/clear.txt; run by tests/run_bot.sh. */
static void look(void);
#define CAPY_LOOP_HOOK look
#include "../firmware/src/capy.c"

static uint32_t step_n, bad;
static uint32_t ups(void) { uint32_t g, n = 0; for (g = 0; g < NGAME; g++) n += LVL(g) - 1u; return n; }
static void check(int ok, const char *what) { printf("CLEAR %-62s %s\n", what, ok ? "ok" : "FAIL"); bad += !ok; }
static void look(void)
{
    static uint32_t full;
    uint32_t g;
    if (step_n == 0) {
        for (g = 0; g < NGAME; g++) LVL(g) = GMAX[g];
        set.song = 7; set.quiet = 1; full = ups(); step_n++;
    } else if (step_n == 1 && fm1_ms > 8000u) { check(!place && ups() == full, "held 6 s outside the games: levels kept"); step_n++;
    } else if (step_n == 2 && fm1_ms > 9500u) { check(place && ups() == full, "short presses in the games: levels kept"); step_n++;
    } else if (step_n == 3 && fm1_ms > 12500u) { check(!strncmp(msg, "HOLD TO CLEAR ALL LEVELS: ", 26), "held: the screen counts down"); step_n++;
    } else if (step_n == 4 && fm1_ms > 14000u) { check(ups() == full && !strcmp(msg, "LEVELS KEPT"), "let go after 3 s: levels kept"); step_n++;
    } else if (step_n == 5 && fm1_ms > 21500u) {
        check(!ups() && !set.song && babies() == 1u, "held 5 s: every game at level 1, the first tune, one baby");
        check(set.quiet == 1u, "... QUIET stays as it was");
        step_n++;
    } else if (step_n == 6 && fm1_ms > 28000u) {
        memset(&set, 0xEE, sizeof set);
        check(!settings_load(&set, sizeof set) && !ups() && !set.song, "... and so after switching off and on");
        step_n++;
        printf("CLEAR %u failed\n", bad);
    }
}
