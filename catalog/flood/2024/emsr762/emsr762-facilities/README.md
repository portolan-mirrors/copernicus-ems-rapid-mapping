# EMSR762 Flood in Emilia-Romagna, Italy: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR762](https://mapping.emergency.copernicus.eu/activations/EMSR762/), Flood in Emilia-Romagna, Italy (Flood, Italy): 11 features from 3 product package(s), AOI 04 Molinella, 06 Bagnacavallo. Rows by `damage_gra`: Possibly damaged (7), Damaged (2), Destroyed (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR762. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR762] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr762-facilities.parquet` (GeoParquet), `emsr762-facilities.pmtiles` (tiles, layer `emsr762-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (9), `facilitiesL` (2) |
| `product_type` | `GRA` (11) |
| `notation` | `Not Applicable` (11) |
| `det_method` | `Photo-interpretation` (9), `Not Applicable` (2) |
| `damage_gra` | `Possibly damaged` (7), `Damaged` (2), `Destroyed` (2) |
| `obj_type` | `24-Other Civil Engineering Works` (4), `23-Complex Constructions on Industrial Sites` (4), `22-Pipelines, Communication and Electricity Lines` (2), `215-Harbours, waterways, dams and other waterworks` (1) |
| `info` | `2302-Power plant constructions` (3), `2214-Long-distance electricity lines` (2), `2412-Other sport and recreation constructions` (2), `2411-Sports grounds` (2) |
| `dmg_src_name` | `Drone Imagery` (8), `GeoEye-1` (3) |
| `or_src_name` | `Open Street Map` (9), `PlanetScope` (1), `CLC` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR762 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR762_AOI04_GRA_MONIT01_v1.zip`: AOI 04, Grading, monitoring 1, version 1
- `EMSR762_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR762_AOI06_GRA_PRODUCT_v1.zip`: AOI 06, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr762/emsr762-facilities/collection.json).
