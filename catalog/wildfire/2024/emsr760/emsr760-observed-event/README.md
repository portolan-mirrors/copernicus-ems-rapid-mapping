# EMSR760 Wildfire in Portugal: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR760](https://mapping.emergency.copernicus.eu/activations/EMSR760/), Wildfire in Portugal (Wildfire, Portugal): 3,174 features from 11 product package(s), AOI 01 Sever do Vouga, 02 Regiao Norte e Centro, 03 Regiao Centro, 04 Regiao Norte. Rows by `notation`: Burnt area (2,852), Active Flames (205), Fire Fronts (117). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR760. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR760] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr760-observed-event.parquet` (GeoParquet), `emsr760-observed-event.pmtiles` (tiles, layer `emsr760-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,852), `observedEventP` (205), `observedEventL` (117) |
| `product_type` | `DEL` (3,174) |
| `event_type` | `8-Wildfire` (3,174) |
| `obj_desc` | `Forest Fire` (3,174) |
| `notation` | `Burnt area` (2,852), `Active Flames` (205), `Fire Fronts` (117) |
| `det_method` | `Semi-automatic extraction` (1,817), `Photo-interpretation` (1,357) |
| `dmg_src_name` | `WorldView-2` (2,336), `WorldView-3` (462), `GeoEye-1` (228), `SPOT-6-7` (148) |

## Provenance

From the EMS Rapid Mapping API record of EMSR760 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR760_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR760_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR760_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR760_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR760_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR760_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR760_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR760_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR760_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR760_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR760_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr760/emsr760-observed-event/collection.json).
