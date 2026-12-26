# EMSR822 Wildfire in Bulgaria and Republic of Serbia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `observedEventL`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR822](https://mapping.emergency.copernicus.eu/activations/EMSR822/), Wildfire in Bulgaria and Republic of Serbia (Wildfire, Bulgaria): 3,019 features from 10 product package(s), AOI 01 Rani lug, 02 Strumiany, 03 Lesovo. Rows by `notation`: Burnt area (2,889), Active Flames (91), Fire Fronts (21), and 1 more values (18 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR822. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR822] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr822-observed-event.parquet` (GeoParquet), `emsr822-observed-event.pmtiles` (tiles, layer `emsr822-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (2,889), `observedEventP` (91), `observedEventL` (21), `previousObservedEventA` (18) |
| `product_type` | `DEL` (2,292), `GRA` (634), `FEP` (93) |
| `event_type` | `8-Wildfire` (3,019) |
| `obj_desc` | `Forest Fire` (3,019) |
| `notation` | `Burnt area` (2,889), `Active Flames` (91), `Fire Fronts` (21), `Previous burnt area` (18) |
| `det_method` | `Semi-automatic extraction` (2,904), `Photo-interpretation` (115) |
| `dmg_src_name` | `SPOT-6-7` (1,247), `GeoEye-1` (634), `GeoSat-2` (553), `WorldView-2` (474) |

## Provenance

From the EMS Rapid Mapping API record of EMSR822 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR822_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR822_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR822_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR822_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR822_AOI02_DEL_MONIT04_v1.zip`: AOI 02, Delineation, monitoring 4, version 1
- `EMSR822_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR822_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR822_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR822_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR822_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr822/emsr822-observed-event/collection.json).
