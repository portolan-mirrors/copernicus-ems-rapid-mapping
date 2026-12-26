# EMSR799 Flood in Bolivia: transportation

The transportation layers (`transportationL`) of the Copernicus EMS Rapid Mapping activation [EMSR799](https://mapping.emergency.copernicus.eu/activations/EMSR799/), Flood in Bolivia (Flood, Bolivia; event 2025-04-04, activated 2025-04-11): 2,782 features from 1 product package(s), AOI 03 Rio Mamore. Rows by `damage_gra`: No visible damage (2,405), Not Analysed (221), Possibly damaged (156). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR799. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR799] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr799-transportation.parquet` (GeoParquet), `emsr799-transportation.pmtiles` (tiles, layer `emsr799-transportation`), `styles/default.json`.

## Columns

31 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `name`, `info`, `simplified`, `damage_gra`, `det_method`, `notation`, `or_src_id`, `dmg_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `transportationL` (2,782) |
| `product_type` | `GRA` (2,782) |
| `notation` | `Not Applicable` (2,782) |
| `det_method` | `Photo-interpretation` (2,535), `Not Applicable` (247) |
| `damage_gra` | `No visible damage` (2,405), `Not Analysed` (221), `Possibly damaged` (156) |
| `obj_type` | `211-Highways, Streets and Roads` (2,775), `213-Airfield` (5), `215-Harbours, waterways, dams and other waterworksÂ ` (ends with U+00A0) (2) |
| `info` | `21122-Local Road` (2,263), `21124-Cart Track` (428), `2111-Highways` (47), `21120-Primary Road` (37) |
| `dmg_src_name` | `Pleiades-1A-1B` (2,782) |
| `or_src_name` | `Pleiades-1A-1B` (2,535), `Open Street Map` (247) |

## Provenance

From the EMS Rapid Mapping API record of EMSR799 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr799/emsr799-transportation/collection.json).
