# EMSR848 Flood in central Viet Nam: facilities

The facilities layers (`facilitiesA`, `facilitiesL`) of the Copernicus EMS Rapid Mapping activation [EMSR848](https://mapping.emergency.copernicus.eu/activations/EMSR848/), Flood in central Viet Nam (Flood, Viet Nam): 240 features from 3 product package(s), AOI 05 West Hue, 06 East Hue, 13 Thuy Luong. Rows by `source_layer`: facilitiesA (160), facilitiesL (80). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR848. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR848] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr848-facilities.parquet` (GeoParquet), `emsr848-facilities.pmtiles` (tiles, layer `emsr848-facilities`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `damage_gra`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `facilitiesA` (160), `facilitiesL` (80) |
| `product_type` | `REF` (239), `GRA` (1) |
| `notation` | `Not Applicable` (240) |
| `det_method` | `Not Applicable` (240) |
| `damage_gra` | `<null>` (239), `Damaged` (1) |
| `obj_type` | `24-Other Civil Engineering Works` (124), `22-Pipelines, Communication and Electricity Lines` (73), `23-Complex Constructions on Industrial Sites` (24), `215-Harbours, waterways, dams and other waterworks` (19) |
| `info` | `2214-Long-distance electricity lines` (70), `2411-Sports grounds` (52), `2412-Other sport and recreation constructions` (50), `2421-Aquaculture` (22) |
| `dmg_src_name` | `Not Applicable` (239), `Legion` (1) |
| `or_src_name` | `Open Street Map` (198), `SPOT-6-7` (42) |

## Provenance

From the EMS Rapid Mapping API record of EMSR848 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR848_AOI05_REF_PRODUCT_v1.zip`: AOI 05, Reference, first product, version 1
- `EMSR848_AOI06_REF_PRODUCT_v1.zip`: AOI 06, Reference, first product, version 1
- `EMSR848_AOI13_GRA_PRODUCT_v1.zip`: AOI 13, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr848/emsr848-facilities/collection.json).
