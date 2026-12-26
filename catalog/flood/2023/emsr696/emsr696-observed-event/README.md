# EMSR696 Flood in Libya: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR696](https://mapping.emergency.copernicus.eu/activations/EMSR696/), Flood in Libya (Flood, Libya): 1,843 features from 6 product package(s), AOI 01 Derna, 02 Benghazi, 03 Al Marj, 04 Al Bayda, 05 Shahat, 07 Susah. Rows by `notation`: Flood trace (1,233), Flooded area (606), Not Applicable (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR696. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR696] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr696-observed-event.parquet` (GeoParquet), `emsr696-observed-event.pmtiles` (tiles, layer `emsr696-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,843) |
| `product_type` | `GRA` (1,843) |
| `event_type` | `5-Flood` (1,839), `6-Mass Movement` (4) |
| `obj_desc` | `Flash flood` (1,836), `Landslide` (4), `Riverine flood` (3) |
| `notation` | `Flood trace` (1,233), `Flooded area` (606), `Not Applicable` (4) |
| `det_method` | `Photo-interpretation` (1,843) |
| `dmg_src_name` | `Pleiades-1A-1B` (1,177), `GeoEye-1` (663), `WorldView-2` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR696 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR696_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR696_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2
- `EMSR696_AOI03_GRA_PRODUCT_v2.zip`: AOI 03, Grading, first product, version 2
- `EMSR696_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR696_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR696_AOI07_GRA_PRODUCT_v1.zip`: AOI 07, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-observed-event/collection.json).
