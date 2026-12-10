# SpendOptix — Junior Product Manager Take-Home

**Scope:** 16 Discover Inventory rows and the supplied TV9 Hindi audience split.  
**Method:** Preserve source values; flag uncertainty; do not merge records without identifier-level evidence.

## 1. Data audit — top five issues

| Rank | Issue and evidence | Planner impact | Recommended action |
|---|---|---|---|
| 1 | **No seller / supply-path evidence** in any row. | Cannot establish who is authorised to sell the inventory or validate the route into DV360. | Add seller name/ID, ads.txt or app-ads.txt status, sellers.json identity, SupplyChain evidence, deal ID and verification date. |
| 2 | **Ambiguous inventory classification.** JioHotstar Mobile OTT is labelled App/OTT; Way2News appears as both App/Display and Mobile OTT/Video; Facebook and WhatsApp are generic Web/Display rows. | A planner may select the wrong environment or format. | Separate property/app ID, environment, placement and ad format; validate against the actual deal. |
| 3 | **Reach lacks measurement context.** No geography, reporting period, unique-user definition, source, deduplication method or refresh date. | Reach cannot be compared or used confidently for forecasting. | Add measurement metadata and display reach as a dated estimate. |
| 4 | **Audience example is not linked to a listed row.** The 18M audience split is for tv9hindi.com, absent from the 16 rows. | Planner may apply audience data to the wrong property. | Link it to a canonical domain/app ID; otherwise show audience as unavailable. |
| 5 | **Income split totals 101%.** 4% + 12% + 27% + 33% + 25% = 101%. | Could indicate rounding or a data-quality issue. | Preserve values and ask for source/methodology; do not silently normalise. |

Other flags: possible identity relationships across Bhaskar, NDTV and Way2News variants; no freshness timestamp; and no gender × age × state audience intersection. Row-level anomalies also include bhaskar.com labelled Marathi, Zee News Punjabi, whatsapp.com as Web Display, Roblox youth-app suitability, and sarkariresult.com aggregator inventory. Female 38% and age 25–34 26% are marginal shares, not proof of the combined women 25–34 segment.

**Cleaning policy:** The cleaned CSV retains all 16 source rows and metrics. It adds normalized keys, *proposed* parent-brand labels, review flags and notes. Parent labels are hypotheses, not verified ownership. JioHotstar Mobile OTT and CTV remain separate; both Way2News rows remain separate pending app IDs, placements and format evidence. No reach, floor or language value was invented or corrected.

## 2. Public verification — three rows

| Row | Public evidence | What remains unverified / row risk |
|---|---|---|
| **1 — JioHotstar Mobile OTT** | JioHotstar's media kit describes direct and programmatic deals, names Google Display & Video 360 as a DSP partner, and lists Magnite, PubMatic and Google Ad Manager among SSP partners. | This supports platform-level capability, not this exact mobile-app deal. Seller account ID, app bundle, deal ID, 330M reach and ₹218 floor are unverified. Keep separate from CTV row 2. |
| **13 — Way2News Short News App** | The current Way2News website terms identify **Way2News Private Limited** as the operator, while the Apple App Store listing identifies **Way2Online Interactive India Private Limited** as the provider. A third-party index reports a way2news.com/app-ads.txt file, but also flags seller-line inconsistencies. | App existence does not prove OTT video placement. App bundle, placement, format, authorised seller ID, 10M reach and ₹60 floor need confirmation. Treat the index as a lead, not publisher confirmation. |
| **5 — Netflix CTV** | Netflix has announced programmatic buying through DV360 and other DSPs in named ad-supported markets. Google's DV360 guidance lists Netflix CTV market availability. | India is not among the domestic markets listed in that guidance. The row omits market and deal details, so domestic Indian eligibility is not established; export buying may differ. The 30M reach and ₹650 floor are unverified. |

**Verification boundary:** ads.txt/app-ads.txt and sellers.json help identify declared authorised sellers. They do not prove a particular deal is active in DV360, nor validate reach or CPM. For each row, request exact publisher/app ID, seller ID, deal ID, market, format and current forecast.

## 3. PM recommendation — planner search

For **“Hindi news, mobile, Uttar Pradesh, women 25–34, floor under ₹100”**, show a match summary first: exact, partial and unavailable matches, with freshness warnings. Next show ranked results with publisher/property, app/domain ID, mobile environment, language, format, Uttar Pradesh reach, women 25–34 reach, floor CPM, deal availability and verification status. Explain which filters each result satisfies and which are missing. Allow shortlist/compare; enable DV360 activation only after seller path, deal and targeting eligibility are verified.

The console needs canonical publisher and app/domain IDs; controlled category/language metadata; device, environment and format; state-level reach; joint gender × age × geography estimates; floor currency/validity; deal ID/status; seller IDs and ads.txt/app-ads.txt/sellers.json checks; source, reporting period, methodology, last-verified date and confidence. If joint audience or state availability is unknown, label the result **partial / needs verification**, not a match.

## Bonus and AI disclosure

`code/inventory_auditor.py` checks required CSV columns, missing values and duplicate row IDs. It does not certify publisher identity, seller authorisation, reach or campaign eligibility. ChatGPT supported analysis structure and writing review; Python was used for data-quality checks. Assumptions and unresolved verification gaps are stated above.

## Public sources consulted

- [JioHotstar advertising media kit](https://tma-live.s3.ap-south-1.amazonaws.com/media/jiohotstar-advertising/media-kit-JioHotstarDeck.pdf) and [advertising FAQ](https://ads.hotstar.com/frequently-asked-questions/)
- [Way2News app-ads.txt third-party index](https://appsupplyindex.com/publisher/way2news-com)
- [Way2News official terms](https://www.way2news.com/terms.html) and [Apple App Store listing](https://apps.apple.com/in/app/way2news-short-news-app/id1021537384) (publisher/provider names differ)
- [Netflix programmatic availability announcement](https://about.netflix.com/en/news/netflix-expands-programmatic-availability-with-yahoo-dsp)
- [Google DV360 Netflix CTV guidance](https://storage.googleapis.com/support-kms-prod/TC4imDtUxjIv1DhuEyXdFWsI1NyAZqwxR7Y6)
- [IAB Tech Lab ads.txt / app-ads.txt](https://iabtechlab.com/ads-txt/)
