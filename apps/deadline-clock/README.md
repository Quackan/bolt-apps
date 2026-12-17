# Deadline Clock

Convert a list of UTC deadlines to local time in Vietnam, Thailand or western Indonesia. The original stays beside each result so a teammate can check it.

Type `=deadline-clock` and paste one time per line. Use a two-digit hour and minute with ` UTC` or `Z`. A date and a space-separated title are optional.

```text
16:59 UTC Poster
2026-12-31T17:00Z Film
```

The second deadline lands in the new year.

```text
23:59 UTC+7 (same day) | 16:59 UTC Poster
00:00 UTC+7 (next day) | 2026-12-31T17:00Z Film
```

Read the day marker relative to the source date. Dates are labels and are never validated or rewritten. The offset is fixed at UTC+7. A line marked `CHECK` needs attention, for example a missing zone or invalid minute.

The transform reads launcher input and copies the result. It works offline without reading the clipboard, using the network or running scripts.
