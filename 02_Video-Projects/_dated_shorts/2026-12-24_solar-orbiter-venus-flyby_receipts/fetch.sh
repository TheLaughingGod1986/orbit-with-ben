#!/bin/zsh
# J5631 F1-F7 raw receipts. Re-run: zsh fetch.sh <outdir>
O=${1:-receipts}; mkdir -p $O
H='https://ssd.jpl.nasa.gov/api/horizons.api'
q(){ n=$1; shift; u="${*// /%20}"; echo "$H?$u" >> $O/QUERIES.txt; curl -sS -m 60 "$H?$u" -o $O/$n.json; echo "$n -> $(wc -c < $O/$n.json) B"; sleep 2; }
# F1/F2: Solar Orbiter (-144) geometric vectors w.r.t. Venus centre, 1-min TDB, plus 1-s refinement
q F1_vec_1min "format=json&COMMAND='-144'&CENTER='500@299'&EPHEM_TYPE='VECTORS'&VEC_TABLE='3'&VEC_CORR='NONE'&START_TIME='2026-12-24 22:50'&STOP_TIME='2026-12-24 23:10'&STEP_SIZE='1m'&TIME_TYPE='TDB'&OUT_UNITS='KM-S'"
q F1_vec_1s "format=json&COMMAND='-144'&CENTER='500@299'&EPHEM_TYPE='VECTORS'&VEC_TABLE='3'&VEC_CORR='NONE'&START_TIME='2026-12-24 22:58:30'&STOP_TIME='2026-12-24 22:59:30'&STEP_SIZE='60'&TIME_TYPE='TDB'&OUT_UNITS='KM-S'"
q F1_vec_1s_UT "format=json&COMMAND='-144'&CENTER='500@299'&EPHEM_TYPE='VECTORS'&VEC_TABLE='3'&VEC_CORR='NONE'&START_TIME='2026-12-24 22:57:00'&STOP_TIME='2026-12-24 22:59:00'&STEP_SIZE='120'&TIME_TYPE='UT'&OUT_UNITS='KM-S'"
# F2: Venus radius from Horizons body data
q F2_venus_body "format=json&COMMAND='299'&OBJ_DATA='YES'&MAKE_EPHEM='NO'"
# F5: Solar Orbiter heliocentric osculating elements before/after (ecliptic frame; ESA's 17->24 deg is solar-equator latitude)
q F5_elements "format=json&COMMAND='-144'&CENTER='500@10'&EPHEM_TYPE='ELEMENTS'&START_TIME='2026-12-15'&STOP_TIME='2027-01-05'&STEP_SIZE='7d'"
q F5_helio_vec "format=json&COMMAND='-144'&CENTER='500@10'&EPHEM_TYPE='VECTORS'&REF_PLANE='FRAME'&VEC_TABLE='1'&START_TIME='2027-01-01'&STOP_TIME='2027-03-15'&STEP_SIZE='2d'&OUT_UNITS='KM-S'"
# F6: Venus topocentric, ~1 h before sunrise, three checked sites (quantities 4=az/el, 9=mag, 23=elongation)
q F6_london "format=json&COMMAND='299'&CENTER='coord@399'&COORD_TYPE='GEODETIC'&SITE_COORD='-0.1276,51.5072,0'&EPHEM_TYPE='OBSERVER'&QUANTITIES='4,9,23'&START_TIME='2026-12-24 06:00'&STOP_TIME='2026-12-24 08:30'&STEP_SIZE='30m'"
q F6_newyork "format=json&COMMAND='299'&CENTER='coord@399'&COORD_TYPE='GEODETIC'&SITE_COORD='-74.006,40.7128,0'&EPHEM_TYPE='OBSERVER'&QUANTITIES='4,9,23'&START_TIME='2026-12-24 10:30'&STOP_TIME='2026-12-24 12:30'&STEP_SIZE='30m'"
q F6_sydney "format=json&COMMAND='299'&CENTER='coord@399'&COORD_TYPE='GEODETIC'&SITE_COORD='151.2093,-33.8688,0'&EPHEM_TYPE='OBSERVER'&QUANTITIES='4,9,23'&START_TIME='2026-12-23 17:00'&STOP_TIME='2026-12-23 19:00'&STEP_SIZE='30m'"
q F6_sun_london "format=json&COMMAND='10'&CENTER='coord@399'&COORD_TYPE='GEODETIC'&SITE_COORD='-0.1276,51.5072,0'&EPHEM_TYPE='OBSERVER'&QUANTITIES='4'&START_TIME='2026-12-24 06:00'&STOP_TIME='2026-12-24 08:30'&STEP_SIZE='30m'"
# Official pages (F3 ISS, F4/F5 ESA)
curl -sS -m 60 -A 'Mozilla/5.0' -o $O/F4F5_esa_poles.html 'https://www.esa.int/articles/about-us/directorates/science/solar-orbiter/solar-orbiter-gets-world-first-views-of-the-sun-s-poles'
curl -sS -m 60 -A 'Mozilla/5.0' -o $O/F3_nasa_iss.html 'https://www.nasa.gov/reference/international-space-station/'
curl -sS -m 60 -A 'Mozilla/5.0' -o $O/F2_nasa_venus_facts.html 'https://science.nasa.gov/venus/venus-facts/'
date -u > $O/FETCHED_AT.txt
