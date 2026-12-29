# Downloads the three free Google Fonts that the board and the flow page use, into fonts/.
import os, urllib.request
BASE = "https://raw.githubusercontent.com/google/fonts/main/"
FONTS = {"Permane": "apache/permanentmarker/PermanentMarker-Regular.ttf",
         "Special": "apache/specialelite/SpecialElite-Regular.ttf",
         "Caveat": "ofl/caveat/Caveat%5Bwght%5D.ttf"}
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, "fonts"), exist_ok=True)
for name, path in FONTS.items():
    urllib.request.urlretrieve(BASE + path, os.path.join(here, "fonts", name + ".ttf"))
    print("saved", name)
