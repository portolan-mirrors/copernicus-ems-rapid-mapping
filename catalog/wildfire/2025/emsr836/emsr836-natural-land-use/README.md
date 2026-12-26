# EMSR836 Wildfires in Montenegro: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR836](https://mapping.emergency.copernicus.eu/activations/EMSR836/), Wildfires in Montenegro (Wildfire, Montenegro): 2,503 features from 6 product package(s), AOI 01 Podgorica Region, 02 Korita, 03 Dresaj, 04 Danilovgrad North, 05 Rastovac, 06 Canj Kufin. Rows by `damage_gra`: Affected (2,503). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR836. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR836] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr836-natural-land-use.parquet` (GeoParquet), `emsr836-natural-land-use.pmtiles` (tiles, layer `emsr836-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (2,503) |
| `product_type` | `GRA` (2,503) |
| `notation` | `Not Applicable` (2,503) |
| `det_method` | `Automatic extraction` (2,503) |
| `damage_gra` | `Affected` (2,503) |
| `obj_type` | `3-Forests and Semi-natural Areas` (1,997), `2-Agricultural Areas` (479), `998-Other` (27) |
| `info` | `311-Broad-leaved forest` (833), `324-Transitional woodland shrub` (660), `243-Land principally occupied by agriculture, with significant areas of natural vegetation` (392), `333-Sparsely vegetated areas` (357) |
| `dmg_src_name` | `SPOT-6-7` (1,731), `GeoEye-1` (480), `Legion` (292) |
| `or_src_name` | `CLC` (2,503) |

## Provenance

From the EMS Rapid Mapping API record of EMSR836 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR836_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2
- `EMSR836_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR836_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR836_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2
- `EMSR836_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR836_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr836/emsr836-natural-land-use/collection.json).
