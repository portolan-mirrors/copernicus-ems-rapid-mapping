# EMSR734 Tropical Cyclone BERYL-24, Caribbean and Central America.: transportation

The transportation layers (`transportationL`, `transportationA`) of the Copernicus EMS Rapid Mapping activation [EMSR734](https://mapping.emergency.copernicus.eu/activations/EMSR734/), Tropical Cyclone BERYL-24, Caribbean and Central America. (Storm, Mexico, Saint Vincent and the Grenadines, Grenada, Barbados, Jamaica): 180 features from 7 product package(s), AOI 03 Petite Martinique, 04 Union Island, 06 Mayreau, 08 Mustique, 09 Bequia, 12 Salt Savannah, 17 Campeche. Rows by `damage_gra`: Possibly damaged (112), Damaged (56), Destroyed (12). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR734. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR734] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr734-transportation.parquet` (GeoParquet), `emsr734-transportation.pmtiles` (tiles, layer `emsr734-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (177), `transportationA` (3) |
| `product_type` | `GRA` (180) |
| `notation` | `Not Applicable` (180) |
| `det_method` | `Photo-interpretation` (180) |
| `damage_gra` | `Possibly damaged` (112), `Damaged` (56), `Destroyed` (12) |
| `obj_type` | `211-Highways, Streets and Roads` (162), `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) (12), `213-Airfield` (6) |
| `info` | `21122-Local Road` (108), `21124-Cart Track` (44), `21511-Berthing Structure` (12), `21123-No Driveway` (10) |
| `dmg_src_name` | `Pleiades-1A-1B` (100), `WorldView-2` (77), `GeoEye-1` (3) |
| `or_src_name` | `Open Street Map` (159), `GeoEye-1` (11), `ESRI World Imagery` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR734 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR734_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR734_AOI04_GRA_PRODUCT_v3.zip`: AOI 04, Grading, first product, version 3
- `EMSR734_AOI06_GRA_PRODUCT_v3.zip`: AOI 06, Grading, first product, version 3
- `EMSR734_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1
- `EMSR734_AOI09_GRA_PRODUCT_v2.zip`: AOI 09, Grading, first product, version 2
- `EMSR734_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR734_AOI17_GRA_PRODUCT_v1.zip`: AOI 17, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr734/emsr734-transportation/collection.json).
