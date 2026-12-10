# SpendOptix — Junior Product Manager Take-Home

**Scope:** 16-row Discover Inventory sample and the supplied TV9 Hindi audience split.  
**Method:** Preserve source values, flag uncertainty, and avoid treating a publisher relationship as a duplicate until identifiers confirm it.

## 1. Data audit: highest-impact issues

| Rank | Issue | Why it matters | Recommended fix |
|---|---|---|---|
| 1 | No seller / supply-path fields | A planner cannot tell which entity is authorised to sell the impression or validate the route into DV360. | Add seller name and seller ID, ads.txt/app-ads.txt status, sellers.json identity, SupplyChain evidence, deal ID and verification date. |
| 2 | Ambiguous inventory classification | Examples: JioHotstar Mobile OTT is labelled App/OTT; Way2News is listed both as App/Display and Mobile OTT/Video; Facebook and WhatsApp are shown as generic Web/Display. | Store property/app ID, environment, placement and ad format separately. Validate each combination against the actual deal. |
| 3 | Reach has no context | Reach values cannot be compared or safely forecast without geography, period, unique-user definition, source, deduplication method and freshness. | Add all measurement metadata and show reach as an estimate with a date and methodology. |
| 4 | Audience split is not linked to a listed row | The audience example is for tv9hindi.com (18M reach), but tv9hindi.com is absent from the 16 inventory rows. | Link audience data to a canonical domain/app ID and the same inventory record; show “not available” until linked. |
| 5 | Household-income percentages total 101% | Premium 4 + Upper-Middle 12 + Middle 27 + Lower-Middle 33 + Value 25 = 101%. This may be rounding, but the source does not explain it. | Preserve the supplied values; confirm rounding and methodology rather than silently normalising them. |

**Other review flags:** possible publisher relationships across bhaskar.com / Dainik Bhaskar and ndtv.com / ndtv.in / NDTV; inconsistent language labels; no last-updated timestamp; no gender × age × state intersection. Female 38% and age 25–34 26% are marginal shares and do not prove the size of the women 25–34 segment.

### Cleaning decisions

The cleaned CSV retains every original row and source metric. It adds normalized property keys, *proposed* parent-brand labels, review flags and notes. These parent-brand labels are hypotheses for review—not verified ownership and not deduplication instructions. JioHotstar Mobile OTT and CTV remain separate; the two Way2News rows remain separate until app IDs, placements and formats are confirmed. No reach, floor or language value has been invented or corrected.

## 2. Public verification of three rows

| Sample row | What public evidence supports | What remains unverified / likely row risk |
|---|---|---|
| **1 — JioHotstar, Mobile OTT, App/OTT, Video** | JioHotstar's advertising media kit describes direct and programmatic deals and names Google Display & Video 360 as a DSP partner; it also lists Magnite, PubMatic and Google Ad Manager among SSP partners. Its advertising site describes video and in-stream formats. | This supports platform-level programmatic capability, not this exact mobile app deal. The row's seller account ID, app bundle, deal ID, 330M reach and ₹218 floor are not independently confirmed. Keep mobile OTT separate from the CTV row. |
| **13 — Way2News - Short News App, Mobile OTT, App/OTT, Video** | Way2News identifies its publisher as Way2Online Interactive India Private Limited. A third-party app-ads.txt index reports a way2news.com/app-ads.txt file and app listings, but also flags seller-line inconsistencies. | The app's existence does not prove that this specific placement is OTT video. Exact app-store bundle, placement, video format, authorised seller ID, 10M reach and ₹60 floor remain unverified. Treat the index as a validation lead, not publisher confirmation. |
| **5 — Netflix, CTV, Video** | Netflix confirms programmatic buying through DV360 and other DSP partners in its named ad-supported markets. Google's DV360 Netflix guidance lists supported markets and notes export buying is available across regions. | India is not among the listed domestic ad-supported markets in that guidance. The row does not specify market, deal ID or whether it is export buying. Do not present it as confirmed Indian domestic inventory; require market-specific eligibility and seller/deal evidence. The 30M reach and ₹650 floor are unverified. |

**Verification boundary:** ads.txt / app-ads.txt and sellers.json help identify declared authorised sellers and seller relationships. They do not, by themselves, prove that a particular deal is active in DV360, that a row's reach is correct, or that its CPM is available. For every shortlisted row, request the exact publisher/app identifier, seller ID, deal ID, market, format and current forecast.

## 3. PM recommendation: planner search experience

For **“Hindi news, mobile, Uttar Pradesh, women 25–34, floor under ₹100”**, show a match summary first: exact matches, partial matches and unavailable criteria, with data freshness and warnings. Then show a ranked table with publisher/property, app or domain ID, mobile environment, language, format, Uttar Pradesh reach, women 25–34 reach, floor CPM, deal availability and verification status. Each result should explain which filters it satisfies and which are missing. Allow shortlist/compare; enable DV360 activation only after the seller path, deal and targeting eligibility are verified.

The console needs canonical publisher and app/domain IDs; controlled content categories and language metadata; device/environment and format; state-level reach; joint gender × age × geography audience estimates (not separate marginal percentages); floor currency and validity; deal ID and status; seller IDs with ads.txt/app-ads.txt and sellers.json checks; source, reporting period, methodology, last-verified timestamp and confidence. If the data cannot prove the audience intersection or state-level availability, label the result **partial / needs verification**, not a match.

## Bonus: reproducible audit

`code/inventory_auditor.py` provides a small CSV audit for required columns, missing values and duplicate row IDs. It is deliberately conservative: structural checks do not certify publisher identity, seller authorisation, reach or campaign eligibility.

## AI-use disclosure

ChatGPT supported analysis structuring, drafting and review. Python was used for data-quality checks. Public-source checks are linked below; assumptions and unresolved verification gaps are stated explicitly.

## Public sources consulted

- [JioHotstar advertising media kit — programmatic suite and partner ecosystem](https://tma-live.s3.ap-south-1.amazonaws.com/media/jiohotstar-advertising/media-kit-JioHotstarDeck.pdf)
- [JioHotstar advertising site](https://ads.hotstar.com/) and [advertising FAQ](https://ads.hotstar.com/frequently-asked-questions/)
- [Way2News publisher app-ads.txt review — third-party index](https://appsupplyindex.com/publisher/way2news-com)
- [Netflix: programmatic availability with Yahoo DSP (June 2025)](https://about.netflix.com/en/news/netflix-expands-programmatic-availability-with-yahoo-dsp)
- [Google DV360: Netflix CTV best practices and available markets](https://storage.googleapis.com/support-kms-prod/TC4imDtUxjIv1DhuEyXdFWsI1NyAZqwxR7Y6)
- [IAB Tech Lab: ads.txt and app-ads.txt](https://iabtechlab.com/ads-txt/)
