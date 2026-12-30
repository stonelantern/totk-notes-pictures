# TotK Notes: the pictures of the voice memories

One picture for each of the 240 voice memories in [TotK Notes](https://github.com/stonelantern/totk-notes), a fan-made map app for
The Legend of Zelda: Tears of the Kingdom on PC. Each shows what that memory is about. They were taken for the app in the game itself, at the
place (the fireflies of `kohga-30` at another spot where they gather; the balloons of `kohga-15` and `kohga-19` set a few steps aside), with the game's own light (960 x 540).

**There is nothing to do here:** the app fetches them by itself, once, and keeps them on your PC. They are in a repository of their
own so that the app's holds none of the game's art.

- The set is the file `voice-memory-pictures.zip` of the [newest release](https://github.com/stonelantern/totk-notes-pictures/releases):
  `zelda-1.webp` to `zelda-150.webp`, `rauru-1.webp` to `rauru-35.webp` and `kohga-1.webp` to `kohga-55.webp`.
- `cameras.tsv` says where each was taken from: the camera's place in the game's coordinates (x to the east, y up, z to the south), where it looks (degrees
  from north, clockwise, and up), the height of its view in degrees, the hour in the game, the sky (clear for most), the haze (the region's own for most, or the
  game's mist or dust where that suits the place better), and how many times brighter the picture was made than the game shows the place (1 for most; some places in the Depths are very dark).
- `make_set.py` makes that file out of `pictures/`, and the tag `v<number>` makes the release. A set that is out is never changed: a better picture means a new set.

A picture is not right? Say so in [an issue of the app](https://github.com/stonelantern/totk-notes/issues), with the memory's name.

The Legend of Zelda and Tears of the Kingdom are trademarks of Nintendo, and what the pictures show is Nintendo's. TotK Notes is not affiliated with,
endorsed or sponsored by Nintendo. If you hold rights in what they show and want them taken down, open an issue here: they will be.
