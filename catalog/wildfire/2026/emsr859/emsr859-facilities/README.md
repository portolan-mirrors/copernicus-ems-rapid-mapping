# EMSR859 Wildfires in the Biobio and Nuble Regions, Chile: facilities

The facilities layers (`facilitiesA`, `facilitiesL`, `facilitiesP`) of the Copernicus EMS Rapid Mapping activation [EMSR859](https://mapping.emergency.copernicus.eu/activations/EMSR859/), Wildfires in the Biobio and Nuble Regions, Chile (Wildfire, Chile): 26 features from 3 product package(s), AOI 02 Chiguaihue, 03 Santa Barbara, 04 Conception. Rows by `damage_gra`: Possibly damaged (23), Damaged (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR859. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR859] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr859-facilities.parquet` (GeoParquet), `emsr859-facilities.pmtiles` (tiles, layer `emsr859-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (14), `facilitiesL` (10), `facilitiesP` (2) |
| `product_type` | `GRA` (26) |
| `notation` | `Not Applicable` (26) |
| `det_method` | `Photo-interpretation` (26) |
| `damage_gra` | `Possibly damaged` (23), `Damaged` (3) |
| `obj_type` | `24-Other Civil Engineering Works` (15), `22-Pipelines, Communication and Electricity Lines` (9), `23-Complex Constructions on Industrial Sites` (1), `215-Harbours, waterways, dams and other waterworks` (1) |
| `info` | `2412-Other sport and recreation constructions` (9), `2214-Long-distance electricity lines` (9), `241-Sport and recreation constructions` (2), `242-Other civil engineering works not elsewhere classified` (2) |
| `dmg_src_name` | `SPOT-6-7` (25), `Pleiades-1A-1B` (1) |
| `or_src_name` | `Open Street Map` (23), `ESRI World Imagery` (2), `SPOT-6-7` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR859 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR859_AOI02_GRA_PRODUCT_v3.zip`: AOI 02, Grading, first product, version 3
- `EMSR859_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR859_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-facilities/collection.json).
