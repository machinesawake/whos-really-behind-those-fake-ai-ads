# Who's Really Behind Those Fake AI Ads?

The evidence and analysis behind the Machines Awake episode **[Who's Really Behind Those Fake AI Ads?](https://youtu.be/vIl2G2TT1F4)**

[![The case board](board/case_board.jpg)](https://youtu.be/vIl2G2TT1F4)

We picked a few ads off Facebook and Instagram: a crab leg longer than its tin, and a cap maker who keeps closing "next
Wednesday". Then we followed the small print, the picture file names and Meta's own "who paid" records to see who is
behind them.

**The short answer:** it isn't one person. We found several operations, each with its own way of hiding. We found company
names, not the people behind them. [FINDINGS.md](FINDINGS.md) says what is confirmed, what others reported and what
nobody could show.

Everything comes from public pages, checked on 27 December 2026. Ads and shop pages change, so a link may
show something different today.

## What each file does

| File | What it is |
|---|---|
| [FINDINGS.md](FINDINGS.md) | Start here. The results, case by case: confirmed, reported by others, not known |
| [SOURCES.md](SOURCES.md) | Every report, study and court story used in the episode, with links |
| [evidence/ad_library.csv](evidence/ad_library.csv) | The 11 ads we checked in Meta's Ad Library: page, shop, dates, what it shows, who Meta lists as the payer |
| [evidence/shops.csv](evidence/shops.csv) | The online shops, the companies each one names in its small print, and how we know |
| [evidence/companies.csv](evidence/companies.csv) | The companies and ad agencies, with a source for each fact |
| [evidence/platform_facts.csv](evidence/platform_facts.csv) | What has been reported about Meta and scam ads, each with Meta's reply |
| [evidence/ad_library/](evidence/ad_library) | Screenshots of the ads and of the "who paid" boxes, plus sheets of video frames |
| [evidence/frames/](evidence/frames) | Single frames from the ad videos that show something odd, such as the "Solid Tuna" label |
| [evidence/frames_log.csv](evidence/frames_log.csv) | For each frame: which ad, which second, when we saved it, its SHA-256 fingerprint and what to look at |
| [evidence/capture_log.json](evidence/capture_log.json) | The shop pages and pictures we saved, with web address, time and SHA-256 fingerprint. This is where George's `hf_20260222_...` file name is recorded. The saved pages are the shops' own work, so they are not included |
| [board/case_board.jpg](board/case_board.jpg) | The case board. Solid string: on the shops' own pages, in filings or in Meta's library. Dashed: reported by others, or not settled |
| [board/make_board.py](board/make_board.py) | Draws the case board from the pictures in `board/photos/` |
| [flow/flow.html](flow/flow.html) | "How a fake AI ad gets to you", in six steps. Download it and open it in a browser |
| [flow/make_flow.py](flow/make_flow.py) | Draws that page |
| [get_fonts.py](get_fonts.py) | Downloads the three free fonts the two drawings use |
| [render.py](render.py) | Turns a drawn page into a picture |

## Check an ad yourself

1. Put a library ID from `evidence/ad_library.csv` at the end of this address:
   `https://www.facebook.com/ads/library/?id=`
2. For ads shown in the EU or UK, open the ad details and look for "Advertiser" and "Payer".
3. To find more ads for a shop, search its web address in the [Ad Library](https://www.facebook.com/ads/library/).

Outside the EU and UK, most ordinary ads leave the library once they stop running. Finding nothing does not prove a shop
never advertised.

## Draw the board again

```
python get_fonts.py
cd board && python make_board.py && cd ..
pip install playwright && playwright install chromium
python render.py board/board.html board/case_board.jpg
```

Needs Python 3.12 or newer.

## How to read this fairly

- Xiamen Jihong is linked to some shops by a name in their small print. We could not prove it runs them, or that it has anything to do with the ads.
- A company named in a shop's small print is a clue, not proof that it runs the shop. Anyone can type a name on a website.
- An ad agency listed as the payer is not the seller. Agencies buy ads for other people.
- That a video looks AI-made is our judgement, unless a source is given.
- Michigan's case against Meta is a set of claims no court has tested, and the EU's finding is preliminary. Meta disputes both.
- We name no private people. Page names that look personal are hidden, with the library IDs that lead to them, and company addresses are given by town only.

## Licence

Our code is under the [MIT licence](LICENSE). Our notes and tables are under [CC BY 4.0](LICENSE-DATA.md). The ads,
screenshots and frames belong to their owners and are shown here as evidence, for reporting and comment.

Machines Awake is made with AI tools, including Claude by Anthropic. More at [machinesawake.com](https://machinesawake.com).
