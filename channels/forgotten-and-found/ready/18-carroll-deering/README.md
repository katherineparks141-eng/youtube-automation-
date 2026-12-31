# Ready: the Carroll A. Deering (F&F 18)

**SET ASIDE 2026-12-31. Don't build this.** See its SWAP row on `docs/FIX-LIST.md`: no recent proof, and the title breaks the title rule.

Written 2026-12-30. Script and sources are finished. Pictures, shot list and payload are not. Made for kids: **no**.

- **Title:** The 1921 Ghost Ship Carroll A. Deering: Who Was at the Helm? (under 70 characters)
- **Thumbnail words:** NOT THE CAPTAIN. One clear subject: a five-masted schooner aground.
- **Angle:** not "ghost ship mystery" again, but the captain's daughter, who asked the one question nobody has answered.
- **Watch next:** F&F 17, Andrée's balloon (the last line points to it). If 17 isn't live, change that line.
- **Measured narration:** 8:33.6 with the current voice (`--voice joe`, normal speed), checked 2026-12-31. The spoken words were checked by speech-to-text too.

## Sources (put all of them in the description)

| Claim | Source |
|---|---|
| Found 31 Jan, about 6:30 am, by surfman C. P. Brady; sails set, boats gone; first boarded 4 Feb; Lake Elon; "peculiar course"; food laid out; men who thought she was run aground on purpose | National Park Service: https://www.nps.gov/caha/learn/historyculture/theghostship.htm |
| The hail, both anchors lost, photograph not the man, no captain on deck; text of the note; ship not damaged enough for a collision | Evening Star, 21 Jun 1921, p. 16: https://www.loc.gov/resource/sn83045462/1921-06-21/ed-1/?sp=16 |
| Foreign accent | Topeka State Journal, 21 Jun 1921, p. 1: https://www.loc.gov/resource/sn82016014/1921-06-21/ed-1/?sp=1 |
| Lula Wormell: his own hail, the handwriting, three experts | New-York Tribune, 21 Jun 1921, p. 1-2: https://www.loc.gov/resource/sn83030214/1921-06-21/ed-1/?sp=1 |
| Most of the crew joined at Lewes; the minister; "a plain case of mutiny" | Daily Kennebec Journal, 22 Jun 1921, p. 6: https://www.loc.gov/resource/sn82014248/1921-06-22/ed-1/?sp=6 |
| Papers gone; other missing ships | New-York Tribune, 22 Jun 1921: https://www.loc.gov/resource/sn83030214/1921-06-22/ed-1/?sp=1 |
| A parrot | Washington Herald, 3 Feb 1921, p. 1: https://www.loc.gov/resource/sn83045433/1921-02-03/ed-1/?sp=1 |
| "Only cat" | New-York Tribune, 27 Apr 1921: https://www.loc.gov/resource/sn83030214/1921-04-27/ed-1/?sp=11 |
| Gray's confession, the experts, the lighthouse job | The Independent (Elizabeth City), 2 Sep 1921, p. 1: https://www.loc.gov/resource/sn83025812/1921-09-02/ed-1/?sp=1 |
| Five departments, Richey, mutiny most likely, sailing away from the storms, three cats | Hoover Library: https://hoover.blogs.archives.gov/2016/01/27/the-wreck-of-the-carroll-a-deering/ |
| Gaskill: no mystery; Bermuda Triangle added later | Library of Congress: https://blogs.loc.gov/headlinesandheroes/2023/01/the-mysterious-disappearance-of-ghost-ship-carroll-a-deerings-crew |
| Ship size, launch, Merritt's illness, Wormell's age, sailors on the quarterdeck, December departure | Wikipedia: https://en.wikipedia.org/wiki/Carroll_A._Deering |

## Disputed, so the script stays vague or says so

- Lightship date: 28 or 29 January. Crew size: 11 or 12. Dynamited 4 March, or "in March".
- The Park Service calls Lula Wormell his wife; every 1921 paper read calls her his daughter.
- **Left out on purpose, not confirmed:** the mate's threat in Barbados, the captain's talk with a friend in Rio, the smashed wheel
  and steering gear, a lightship man called Jacobson. Later retellings only. Don't add them back.
- The 1921 wording was read from machine-made text. Check a quote against the page picture before showing it on screen.

## Pictures

The four real photos of the ship on Commons are under 600 px: use them only as small insets (`small_ok`). Sharp enough for full screen:

- 13 newspaper pages from the Library of Congress (4,600 to 7,300 px): the links above, plus Washington Times 24 Apr 1921
  https://www.loc.gov/resource/sn84026749/1921-04-24/ed-1/?sp=21 and Evening Star 26 Apr 1921
  https://www.loc.gov/resource/sn83045462/1921-04-26/ed-1/?sp=2 . Full files are `.jp2`: convert to JPG first.
- Cutter Manning, about 1898, 5,017 px: https://commons.wikimedia.org/wiki/File:USS_Manning.tif . Caption it with its own date.
- Maps with `make_map.py`: Bath, Lewes, Rio, Barbados, Cape Lookout, Cape Hatteras.
- Still to look for at loc.gov: Cape Hatteras lighthouse, a lightship, Herbert Hoover about 1921, five-masted schooners.
- About 20 AI pictures for scenes nobody photographed, each labeled "AI illustration": the ship passing the lightship at dusk, the
  ship on the shoals at dawn, waves over her deck, an empty deck, an empty chart table, the bottle on a beach, two handwritten pages side
  by side, a woman at a desk in Maine, boats rowing away in heavy sea, a cat on a coil of rope. About 15 credits at 0.75 each: ask for a
  fresh quote, run `preflight.py net` first, and don't spend if picture files are blocked.
