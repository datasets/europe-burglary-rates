Dutch police recorded about 21,000 home burglaries in 2024, down from 86,000 in 2012: a fall of more than three quarters in the rate per person. Home burglary has fallen in all 17 European countries whose figures can be followed over those years. This dataset gives burglary, home burglary, theft, vehicle theft and robbery recorded by the police in 38 European countries and the three parts of the UK, as numbers and per 100,000 people, for each year since 2008.

Updated annually. The newest year is 2024.

## What stands out

- **In 10 of the 17 countries the rate at least halved** between 2012 and 2024. Estonia, Lithuania and the Netherlands fell most, Sweden least.
- **Some of the fall has been undone.** Germany's rate dropped by two thirds between 2015 and 2021, then rose 44% by 2024. Switzerland is up 46% since 2021 and Italy 25%. Austria rose until 2023, then fell 17% in 2024. All four are still well below their peaks.
- **Robbery has collapsed in Lithuania.** It fell from 107 robberies per 100,000 people in 2008 to 12 in 2024.

## Data

- `data/rates.csv`: one row per country and year, with five rates per 100,000 people and the five numbers behind them.
- `data/change.csv`: one row per country, following home burglary only as far back as the figures are comparable. Start here for "how much has it changed?".
- `data/breaks.csv`: the years when a country's figures jump or its counting changed, with the figures either side.

Burglary is meant to include home burglary, and theft to include vehicle theft, so don't add those pairs together. Not every country does this: home burglary is higher than all burglary in Albania (2008 to 2016), Bulgaria (2022 to 2024) and Luxembourg (2015 and 2016), and vehicle theft is higher than theft in Cyprus (2010 to 2017). Estonia counts home burglaries under theft.

## Caveats

- **Compare each country with its own past, not with its neighbours.** Laws, counting rules and the habit of reporting to the police differ.
- **Check `breaks.csv` before quoting a long trend.** Eurostat's file carries no warning flags, so we listed the years when a rate rose by half or fell by a third, apart from very low rates, falls in the pandemic years and most swings in the smallest countries. Greek home burglary, for example, more than halved in 2017 while theft jumped, which looks like cases changing category. Other jumps may be real. The list is partial.
- **The 17 countries have no clear break that we found.** But Eurostat says Finland revised how it counts, without saying when.
- **Don't use Dutch figures from before 2010.** Burglary of all kinds more than halves that year, when Statistics Netherlands' [own series](https://opendata.cbs.nl/statline/#/CBS/nl/dataset/83651NED/table) starts.
- **2012 was close to the peak for many countries.** Italy's 2024 rate is a third below 2012 but about the same as in 2008, and Croatia's is down 57% since 2012 but only 10% since 2008.
- **2020 and 2021 were pandemic years**, so a rise since then starts from an unusual low.
- **Some series stop early or have gaps.** The UK ends by 2018, Hungary's home burglary in 2015 and Norway's in 2014. France has no home burglary figures for 2017 to 2019. Only crimes the police know about are counted.

## Source and licence

Source: Eurostat, [Police-recorded offences by offence category](https://ec.europa.eu/eurostat/databrowser/view/crim_off_cat/default/table) (crim_off_cat), last updated by Eurostat on 25 November 2026, accessed on 23 December 2026. Eurostat's [notes on definitions](https://ec.europa.eu/eurostat/cache/metadata/en/crim_sims.htm) list each country's exceptions.

Licence: CC BY 4.0. Eurostat's [copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." It makes an exception for countries outside the EU, EFTA and the official candidates, whose data "may not be reused for commercial purposes"; here that could affect the UK and Kosovo. Reshaped by DataHub, with the changes and the list of breaks worked out here. Eurostat is not responsible for this version.

## Upkeep

Living, updated annually: a [GitHub Actions workflow](https://github.com/datasets/europe-burglary-rates/blob/main/.github/workflows/update.yml) checks Eurostat's file in January, March, May, July and December. The build stops if the columns, offence codes, flags or list of countries change, or if figures disappear. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
