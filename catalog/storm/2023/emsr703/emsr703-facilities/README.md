# EMSR703 Tropical cyclone OTIS-23 in Acapulco, Mexico: facilities

The facilities layers (`facilitiesA`) of the Copernicus EMS Rapid Mapping activation [EMSR703](https://mapping.emergency.copernicus.eu/activations/EMSR703/), Tropical cyclone OTIS-23 in Acapulco, Mexico (Storm, Mexico): 64 features from 2 product package(s), AOI 02 Acapulco Inland. Rows by `damage_gra`: Possibly damaged (41), Damaged (12), Destroyed (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR703. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR703] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr703-facilities.parquet` (GeoParquet), `emsr703-facilities.pmtiles` (tiles, layer `emsr703-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (64) |
| `product_type` | `GRA` (64) |
| `notation` | `Not Applicable` (64) |
| `det_method` | `Photo-interpretation` (40), `Not Applicable` (24) |
| `damage_gra` | `Possibly damaged` (41), `Damaged` (12), `Destroyed` (11) |
| `obj_type` | `24-Other Civil Engineering Works` (60), `23-Complex Constructions on Industrial Sites` (2), `215-Harbours, waterways, dams and other waterworks` (2) |
| `info` | `2412-Other sport and recreation constructions` (31), `2411-Sports grounds` (28), `2302-Power plant constructions` (2), `21512-Settling Basin` (2) |
| `dmg_src_name` | `Pleiades Neo` (39), `<null>` (25) |
| `or_src_name` | `Open Street Map` (62), `ESRI World Imagery` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR703 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR703_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR703_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-facilities/collection.json).
