# EMSR899 Wildfire in Saumos, France: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR899](https://mapping.emergency.copernicus.eu/activations/EMSR899/), Wildfire in Saumos, France (Wildfire, France): 26 features from 2 product package(s), AOI 01 Le Porge. Rows by `damage_gra`: Possibly damaged (19), Damaged (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR899. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR899] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr899-facilities.parquet` (GeoParquet), `emsr899-facilities.pmtiles` (tiles, layer `emsr899-facilities`), `styles/default.json`.

## Columns

33 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `dmg_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (26) |
| `product_type` | `GRA` (26) |
| `notation` | `Not Applicable` (26) |
| `det_method` | `Photo-interpretation` (26) |
| `damage_gra` | `Possibly damaged` (19), `Damaged` (7) |
| `obj_type` | `23-Complex Constructions on Industrial Sites` (17), `24-Other Civil Engineering Works` (9) |
| `info` | `2302-Power plant constructions` (13), `2301-Constructions for mining or extraction` (4), `2411-Sports grounds` (4), `2412-Other sport and recreation constructions` (2) |
| `dmg_src_name` | `Legion` (26) |
| `or_src_name` | `Open Street Map` (26) |

## Provenance

From the EMS Rapid Mapping API record of EMSR899 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR899_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR899_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-facilities/collection.json).
