# pongthru.github.io

The website of [pongthru](https://github.com/pongthru/pongthru), at <https://pongthru.github.io>.

The words are in `pages/`. After changing them, run `python3 build.py`, which writes the pages at the top level, and commit both.

The pictures in `assets/shots/` show the real apps with made-up people and messages. To take them again, in pongthru's own repository:

1. `node scripts/site-look.ts` saves how the chat sites look, without their words and pictures.
2. `node scripts/site-shots.ts <folder>` and `TRY_PHONE_NAME=pongthru-shots node scripts/site-shots-phone.ts <folder>` take the pictures.

Then, here, run `python3 shots.py <folder>` and `python3 build.py`. No picture may ever show a real person's name, message or face.

The font is [Outfit](https://github.com/Outfitio/Outfit-Fonts), under the SIL Open Font License in `assets/outfit-LICENSE.txt`.
