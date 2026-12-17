[![Validation](https://github.com/eudoxys/weather/actions/workflows/validate.yaml/badge.svg)](https://github.com/eudoxys/weather/actions/workflows/validate.yaml)
[![Documentation](https://github.com/eudoxys/weather/actions/workflows/deploy-pages.yaml/badge.svg)](https://github.com/eudoxys/weather/actions/workflows/deploy-pages.yaml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fwww.eudoxys.com%2Fweather%2Fcoverage%2Fbadge.json)](https://www.eudoxys.com/weather/coverage/)

US weather data accessor for bulk power systems modeling and simulation

`weather` produces hourly county weather (temperature, humidity, global,
direct, and diffuse solar irradiance, and wind speed) on a UTC time index, from the
RESstock/COMstock 2018 reference weather or, for a given year, from the NSRDB.
It is for modelers who need consistent weather inputs for load and power
system studies.

# Documentation

See https://www.eudoxys.com/weather

# Installation

Install using Eudoxys Package Manager:

    pip install --upgrade eudoxys
    epm install weather

Install using `pip`:

    pip install git+https://github.com/eudoxys/weather

## NSRDB credentials

Reference weather needs no credentials. Actual weather for a given year
(`-Y YEAR` or `year=YEAR`) is downloaded from the NSRDB, which needs a free
API key from the NLR (formerly NREL) Developer Network. Run

    weather register

fill out the form, and save the email and key you receive in
`~/.nsrdb/credentials.json` as

    {"YOUR.EMAIL@EXAMPLE.COM": "YOUR_TOKEN"}

# Maintenance

## Update docs

    make docs

## Run tests

    pip install -e . pytest
    pytest

The tests run offline against generated fixture data. The optional live
NSRDB test runs only when NSRDB credentials are installed (`weather register`).
See [`weather/_test/README.md`](weather/_test/README.md).

## Test coverage

    pip install pytest-cov
    pytest --cov --cov-report=html   # report in htmlcov/

CI measures coverage on every push and pull request to `main` (job summary
and `coverage-report` artifact of the Validation workflow, Python 3.12). The
report for `main` is published at https://www.eudoxys.com/weather/coverage/
and feeds the Coverage badge above.

## Cache build

Downloaded weather is cached by the Eudoxys `cache` package, which first
looks in the Eudoxys WECC data archive (https://github.com/eudoxys/wecc).
To rebuild the cache from the sources for every county, for the reference
weather and every year from 2018 to last year (slow; needs NSRDB
credentials), run

    python3 -m weather.weather --refresh [RO[,RO[,...]]]

where the optional `RO` arguments limit the update to regional organizations
(e.g. `WECC`). Other options are `--verbose`, `--quiet`, `--debug`, and
`--help`.

# Examples

## Command line

Get the Alameda County CA reference weather data

    weather print -S=CA -C=Alameda

Outputs

                               temperature_degF  humidity_pc  global_Wpms  direct_Wpms  diffuse_Wpms  wind_mps
    timestamp                                                                                                 
    2018-01-01 00:00:00+00:00              54.0         23.4         40.5         63.0          32.0       2.6
    2018-01-01 01:00:00+00:00              52.0         26.3          2.0         12.0           2.0       2.1
    2018-01-01 02:00:00+00:00              51.1         28.6          0.0          0.0           0.0       3.6
    .
    .
    .
    2018-12-31 21:00:00+00:00              57.9         21.2        489.5        927.0          63.5       8.2
    2018-12-31 22:00:00+00:00              57.9         20.3        397.5        880.0          58.5       6.2
    2018-12-31 23:00:00+00:00              57.0         20.9        254.0        746.0          52.0       5.7

## Python code

Get the reference weather data frame Alameda County CA.

    from weather import Weather
    Weather(state="CA",county="Alameda")

Outputs

                               temperature_degF  humidity_pc  global_Wpms  direct_Wpms  diffuse_Wpms  wind_mps
    timestamp                                                                                                 
    2018-01-01 00:00:00+00:00              54.0         23.4         40.5         63.0          32.0       2.6
    2018-01-01 01:00:00+00:00              52.0         26.3          2.0         12.0           2.0       2.1
    2018-01-01 02:00:00+00:00              51.1         28.6          0.0          0.0           0.0       3.6
    2018-01-01 03:00:00+00:00              51.1         24.7          0.0          0.0           0.0       4.6
    2018-01-01 04:00:00+00:00              51.1         26.0          0.0          0.0           0.0       5.7
    ...                                     ...          ...          ...          ...           ...       ...
    2018-12-31 19:00:00+00:00              57.0         23.0        495.5        943.0          58.0       6.7
    2018-12-31 20:00:00+00:00              57.9         21.2        523.5        951.0          61.5       7.2
    2018-12-31 21:00:00+00:00              57.9         21.2        489.5        927.0          63.5       8.2
    2018-12-31 22:00:00+00:00              57.9         20.3        397.5        880.0          58.5       6.2
    2018-12-31 23:00:00+00:00              57.0         20.9        254.0        746.0          52.0       5.7

    [8760 rows x 6 columns]

# Data sources

- Reference weather: NREL, *End-Use Load Profiles for the U.S. Building
  Stock* (2021), ComStock AMY2018 weather, https://dx.doi.org/10.25984/1876417
  (CC BY 4.0).

- Actual weather: NSRDB GOES Aggregated v4.0.0 (1998 to 2024 when this was
  written), https://developer.nlr.gov/docs/solar/nsrdb/nsrdb-GOES-aggregated-v4-0-0-download/,
  subject to the NLR Developer Network terms of use.

Downloaded weather is cached (see the `weather.weather` documentation for
the location); use `refresh=True` to download it again, or `cache clear` to
delete the cache.

# Acknowledgments

- This material is based on work supported by the U.S. Department of Energy’s Office of Electricity through a grant from the Grid Controls and Communications Division
## Acknowledgments

- This work was authored in part for the U.S. Department of Energy (DOE) by the National Laboratory of the Rockies under Contract No. DE-AC36-08GO28308 through a grant from the Grid Controls and Communications Devision and by Lawrence Livermore National Laboratory under Contract DE-AC52-07NA27344 through a grant from the Advanced Grid Modeling Program.
