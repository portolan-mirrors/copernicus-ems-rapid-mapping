# EMSR702 Tropical Cyclone LOLA in Vanuatu and Solomon Islands: transportation

The transportation layers (`transportationL`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR702](https://mapping.emergency.copernicus.eu/activations/EMSR702/), Tropical Cyclone LOLA in Vanuatu and Solomon Islands (Storm, Vanuatu): 61 features from 3 product package(s), AOI 05 Nendo, 13 Pentecoste. Rows by `damage_gra`: Possibly damaged (59), Damaged (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR702. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR702] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr702-transportation.parquet` (GeoParquet), `emsr702-transportation.pmtiles` (tiles, layer `emsr702-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (60), `transportationA` (1) |
| `product_type` | `GRA` (61) |
| `notation` | `Not Applicable` (61) |
| `det_method` | `Photo-interpretation` (60), `Not Applicable` (1) |
| `damage_gra` | `Possibly damaged` (59), `Damaged` (2) |
| `obj_type` | `211-Highways, Streets and Roads` (60), `213-Airfield` (1) |
| `info` | `21122-Local Road` (43), `21121-Secondary Road` (9), `21124-Cart Track` (8), `2130-Airfield runways` (1) |
| `dmg_src_name` | `Pleiades-1A-1B` (50), `WorldView-2` (11) |
| `or_src_name` | `Open Street Map` (51), `Pleiades-1A-1B` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR702 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR702_AOI05_GRA_PRODUCT_v2.zip`: AOI 05, Grading, first product, version 2
- `EMSR702_AOI13_GRA_MONIT01_v1.zip`: AOI 13, Grading, monitoring 1, version 1
- `EMSR702_AOI13_GRA_PRODUCT_v2.zip`: AOI 13, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr702/emsr702-transportation/collection.json).
