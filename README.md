Since 1980 GDP per person has grown more than twentyfold in China, from about $1,000 to $21,500 a year, and sixfold in India, to $8,700, measured at purchasing power parity in 2021 dollars. South Korea, at about $1,400 per person in 1960, overtook Japan in 2016. This dataset is the Penn World Table 11.0, the standard source for comparing living standards and productivity across countries and decades: real GDP, population, employment, hours worked, human capital, capital stock, productivity and price levels for 185 countries from 1950 to 2023, from the Groningen Growth and Development Centre.

## What stands out

- **The richest countries are about 200 times as rich as the poorest**: GDP per person in 2023 ranged from $127,000 in Qatar and $119,000 in Luxembourg to under $1,000 in Burundi, Yemen and South Sudan (leaving out Venezuela, whose figures PWT flags as outliers).
- **The United States has grown about fourfold since 1950**, from $17,500 to $74,700 per person; Japan grew thirteenfold, most of it before 1990. Since 2003 Japan's GDP per person has grown about 16% on PWT's national-accounts series (`rgdpna`), the one meant for growth over time, and 3% on the series used here.
- **Some figures are not usable as they stand**: PWT flags Venezuela's price levels as outliers from 2015, through its hyperinflation; on these figures its GDP per person falls to under $100 in 2023.

## Data

- `data/pwt.csv`: one row per country and year, 1950 to 2023, with the 47 PWT variables under their standard PWT names (`rgdpe`, `pop`, `hc`, `ctfp` and so on). Coverage varies: 55 countries have GDP figures from 1950, and most others start in 1960, 1970 or 1990.
- `data/variables.csv`: the definition and unit of every variable, from the PWT legend.

GDP per person is `rgdpe` divided by `pop`: real GDP on the expenditure side, at chained purchasing power parities, in millions of 2021 US dollars, over population in millions. Use the expenditure-side measures to compare living standards, the output-side ones (`rgdpo`) to compare productive capacity, and the national-accounts series (`rgdpna`) for growth over time within one country. The flag columns (`i_cig`, `i_xm`, `i_xr`, `i_outlier`, `i_irr`) say where prices are benchmarks, interpolated or extrapolated, and mark outliers; they are labelled in words here rather than the numeric codes of the PWT legend.

## Source and licence

Penn World Table version 11.0, Groningen Growth and Development Centre, University of Groningen, [www.ggdc.net/pwt](https://www.rug.nl/ggdc/productivity/pwt/), from the official workbook (kept in `archive/`). Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as is this package. When using the data, cite: Feenstra, Robert C., Robert Inklaar and Marcel P. Timmer (2015), "The Next Generation of the Penn World Table", *American Economic Review* 105(10): 3150-3182.

## Upkeep

Frozen snapshot of PWT 11.0, built on 19 December 2026. The Penn World Table is revised every few years as a new version; a new version would be a new build from its workbook with `python3 scripts/build.py` (it needs openpyxl).
