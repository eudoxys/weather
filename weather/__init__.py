"""Weather data accessor

Syntax
------
    
    weather [-S STATE] [-C COUNTY] [-Y YEAR] [-V VARIABLE[,...]]
            [-d] [-h] [-w] [-o OUTPUT]
            {help,info,plot,print,register,viewer}

Commands
--------

  - `help`: open online documentation

  - `info`: get package URLs for source code, documentation, issues and
    license.

  - `plot`: plot the data in a window, or save it to `OUTPUT` (the format
    is given by the file extension, e.g. `.png`)

  - `print`: print the data, or save it to `OUTPUT` (`.csv` or `.csv.gz`)

  - `register`: open the NSRDB registration form and show where to save
    the credentials

  - `viewer`: open the marimo weather viewer notebook

Options
-------
  
  - `-C|--county COUNTY`: county name of weather data to collect
  
  - `-d|--debug`: enable debug traceback on exceptions

  - `-h|--help`: show this help message and exit
  
  - `-o|--output OUTPUT`: output file name

  - `-S|--state STATE`: state abbreviation of county

  - `-V|--variable VARIABLE[,...]`: comma-separated column(s) to print or
    plot (default is all columns)
  
  - `-w|--warning`: enable warning messages from python

  - `-Y|--year YEAR`: year of weather data to collect (default is the
    reference weather)

Exit codes
----------

  - `0`: success

  - `1`: failure (a one-line `ERROR [weather]: ...` message is written to
    stderr; use `--debug` for the traceback)

  - `2`: syntax error

`viewer` exits with the exit code of `marimo`.

Description
-----------

The `weather` package provides access to RESstock/COMstock reference weather
and NSRDB actual weather.

The following weather data are obtained:

  - `temperature_degF`: the outdoor air temperature in degrees Fahrenheit,

  - `humidity_pc`: the relative humidity in %,

  - `global_Wpms`: the global horizontal solar irradiance in Watts per square meter,

  - `direct_Wpms`: the direct normal solar irradiance in Watts per square meter,

  - `diffuse_Wpms`: the global diffuse solar irradiance in Watts per square meter, and

  - `wind_mps`: the wind speed in meters per second (at the source's
    measurement height, 10 m for both sources).

The time index is provided in UTC. A year is defined as starting January 1 at
midnight UTC and ending December 31 at 23:59:59 UTC regardless of the local
timezone.  Weather data is provided in hourly time-steps and rounded to 1
decimal place. Leap years have 8784 hours of data and non-leap years have
8760 hours of data.

Example
-------

To print the reference weather for Alameda County CA use the command

    weather print -S=CA -C=Alameda

which outputs the following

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

To access the same weather data using Python, use the command

    from weather import Weather
    Weather("CA","Alameda")

which outputs the following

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

Credentials
-----------

Reference weather needs no credentials. Actual weather (`-Y YEAR` or
`year=YEAR`) is downloaded from the NSRDB and needs an NLR Developer Network
API key: run `weather register`, then save the email and key in
`~/.nsrdb/credentials.json` as `{"YOUR.EMAIL@EXAMPLE.COM": "YOUR_TOKEN"}`.
See `weather.weather` for details, the data sources, and the cache.

What is not promised
--------------------

  - Weather is for a single point per county (the county latitude and
    longitude for NSRDB actual weather, the COMstock county weather file for
    reference weather); it is not an area average.

  - Reference weather is the COMstock 2018 actual meteorological year only;
    the `year` argument selects NSRDB actual weather instead, for the years
    the NSRDB GOES Aggregated v4 dataset covers (1998 to 2024 when this was
    written).

  - Values are taken from the sources as published, converted and rounded;
    no gap filling, quality control, or cross-check between the reference
    and NSRDB sources is done.

  - Wind and other variables available from the sources are not provided.

Package information
-------------------

- Source code: https://github.com/eudoxys/weather

- Documentation: https://www.eudoxys.com/weather

- Issues: https://github.com/eudoxys/weather/issues

- License: https://github.com/eudoxys/weather/blob/main/LICENSE
"""

try:
    import importlib.metadata
    __version__ = importlib.metadata.version("weather")
except Exception: # pylint: disable=broad-exception-caught
    __version__ = "dev"

from .weather import Weather
from .cli import main
