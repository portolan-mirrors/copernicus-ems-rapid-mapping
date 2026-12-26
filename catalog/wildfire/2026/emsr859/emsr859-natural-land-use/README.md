# EMSR859 Wildfires in the Biobio and Nuble Regions, Chile: natural land use

The natural land use layers (`naturalLandUseA`) of the Copernicus EMS Rapid Mapping activation [EMSR859](https://mapping.emergency.copernicus.eu/activations/EMSR859/), Wildfires in the Biobio and Nuble Regions, Chile (Wildfire, Chile): 8,771 features from 3 product package(s), AOI 01 San Rosendo, 02 Chiguaihue, 04 Conception. Rows by `damage_gra`: Affected (8,771). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR859. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR859] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr859-natural-land-use.parquet` (GeoParquet), `emsr859-natural-land-use.pmtiles` (tiles, layer `emsr859-natural-land-use`), `styles/default.json`.

## Columns

30 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `naturalLandUseA` (8,771) |
| `product_type` | `GRA` (8,771) |
| `notation` | `Not Applicable` (8,771) |
| `det_method` | `Automatic extraction` (7,969), `Semi-automatic extraction` (802) |
| `damage_gra` | `Affected` (8,771) |
| `obj_type` | `3-Forests and Semi-natural Areas` (7,969), `2-Agricultural Areas` (576), `4-Wetlands` (149), `998-Other` (77) |
| `info` | `311-Broad-leaved forest` (4,101), `31-Forests` (2,872), `32-Shrub and/or herbaceous vegetation association` (995), `24-Heterogeneous agricultural areas` (576) |
| `dmg_src_name` | `SPOT-6-7` (7,983), `PlanetScope` (788) |
| `or_src_name` | `Copernicus Global Land Cover` (8,771) |

## Provenance

From the EMS Rapid Mapping API record of EMSR859 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR859_AOI01_GRA_PRODUCT_v3.zip`: AOI 01, Grading, first product, version 3
- `EMSR859_AOI02_GRA_PRODUCT_v3.zip`: AOI 02, Grading, first product, version 3
- `EMSR859_AOI04_GRA_PRODUCT_v2.zip`: AOI 04, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-natural-land-use/collection.json).
