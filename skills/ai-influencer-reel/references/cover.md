# Cover (サムネイル)

The profile grid is a shop shelf: each cover must say what the product is at phone size.

`scripts/cover.py` makes 1080x1920 from one frame of the **caption-free** footage: product picture, one small line, a thin rule, the product name large, in white Mincho with a soft dark shade below. Keep this form for every reel of the account.

1. **Frame.** Make a contact sheet of the footage and choose the moment that shows the product in use, whole, sharp, in the upper half. Frames with motion, splashing water or a hand over the product look blurred. A person makes the product small: leave them out unless they are needed to understand it.
2. **Big words:** what it is, as people would search for it, up to two lines of about 7 characters (「シンク下の／伸縮ラック」). Not the shop's long title.
3. **Small words:** one fact that matters, up to about 11 characters (「工具なしで組み立て」). No 「愛用してます」 or 「買ってよかった」: an AI character has not used it. No price.
4. **Check `…-grid.jpg`.** The grid shows only the middle 3:4 (y 240–1680 of 1920). Words and product must be complete there. If the words cover the product, use `--y`, `--move` or `--zoom`.
5. Show the user the cover and the grid crop. Make a second version only if the first is unclear.

A reference account's covers may guide the layout. Do not copy its words or pictures.
