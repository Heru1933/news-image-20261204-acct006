# Notes — The World on One Day, Friday 4 December 2026

## Idea

One newspaper front page for one day: the reader should be able to
tell what happened on 4 December 2026 from this image alone. The
layout follows the broadsheet the user supplied as a reference —
navy masthead, numbers strip, UTC timeline, lead stories with drawn
pictures, a briefs column, and a map — while every story, figure and
illustration in this entry is this entry's own.

## Why this selection

Fifteen lead stories carry the day across regions and beats (war,
trade, disaster, politics): a strike on Kyiv, a market crash, riots
in Papua, US jobs, an Indian rate hike, a US sentencing, a rescue at
sea, a trial in Manila, a leader's return, a Gaza deployment, a
sentence cut in Seoul, clashes in Beirut, a cyberattack in Australia,
a Baltic warning, and a vote in Port Moresby. Twenty-seven further
stories fill the briefs column so no region the day touched is left
to a single headline.

## Date discipline

Only events that happened, or were first reported, on 4 December
2026 are in. Checked and discarded: the Sarov blast (evening of
3 December) and several items from the reference image that could
not be verified in either source file for this day (including the
Senegal migrant boat, the Abby Choi verdict, the Tunisia shipwreck
and the Japan student killing). Each story keeps its source's
confidence tag — OFFICIAL, REPORTED or CLAIM — instead of being
presented as equally certain.

## Illustrations

Each lead story has its own drawn illustration for this entry. The
Bitcoin panel is a candlestick chart of the day's fall with the coin
drawn as a B with two short strokes; the map uses real Natural Earth
coastlines with numbered pins for the 15 leads and dots for the
briefs (the Bitcoin pin sits in the open Atlantic, off land, since a
price has no place).

## Build

`entry.png` is 1024×1024 and under 1 MiB. `main.py` is a small
standard-library-only script that copies it to the grader's output
directory; it writes nothing inside the repository.
