# EMSR765 Wildfire in Bolivia: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `observedEventP`, `previousObservedEventA`, `observedEventL`) of the Copernicus EMS Rapid Mapping activation [EMSR765](https://mapping.emergency.copernicus.eu/activations/EMSR765/), Wildfire in Bolivia (Wildfire, Bolivia): 122,438 features from 40 product package(s), AOI 01 El Macho, 02 El Presto, 03 El Peleador, 04 La Madre, 05 Perro Cansado, 06 Puente de San Pablo, 07 Baures, 08 El Carmen, 09 Loreto, 10 Ascensión de Guarayos, 11 Los Limos, 12 Masicuri, 13 San Matias, 14 San Rafael. Rows by `notation`: null on 118; Burnt area (102,153), Active Flames (13,100), Previous burnt area (5,285), and 1 more values (1,782 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR765. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR765] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr765-observed-event.parquet` (GeoParquet), `emsr765-observed-event.pmtiles` (tiles, layer `emsr765-observed-event`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `Shape_Leng`, `Shape_Area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `Shape_Leng`, `Shape_Area`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (101,893), `observedEventP` (13,478), `previousObservedEventA` (5,285), `observedEventL` (1,782) |
| `product_type` | `DEL` (122,438) |
| `event_type` | `8-Wildfire` (122,438) |
| `obj_desc` | `Forest Fire` (122,305), `<null>` (133) |
| `notation` | `Burnt area` (102,153), `Active Flames` (13,100), `Previous burnt area` (5,285), `Fire Fronts` (1,782) |
| `det_method` | `Semi-automatic extraction` (108,327), `Photo-interpretation` (14,111) |
| `dmg_src_name` | `Sentinel-2` (110,014), `Landsat-8` (8,732), `SPOT-6-7` (3,692) |

## Provenance

From the EMS Rapid Mapping API record of EMSR765 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR765_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR765_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR765_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR765_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR765_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR765_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR765_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR765_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR765_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR765_AOI03_DEL_MONIT02_v1.zip`: AOI 03, Delineation, monitoring 2, version 1
- `EMSR765_AOI03_DEL_MONIT03_v1.zip`: AOI 03, Delineation, monitoring 3, version 1
- `EMSR765_AOI03_DEL_MONIT04_v1.zip`: AOI 03, Delineation, monitoring 4, version 1
- `EMSR765_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR765_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR765_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR765_AOI04_DEL_MONIT03_v1.zip`: AOI 04, Delineation, monitoring 3, version 1
- `EMSR765_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR765_AOI05_DEL_MONIT01_v2.zip`: AOI 05, Delineation, monitoring 1, version 2
- `EMSR765_AOI05_DEL_MONIT02_v1.zip`: AOI 05, Delineation, monitoring 2, version 1
- `EMSR765_AOI05_DEL_MONIT03_v2.zip`: AOI 05, Delineation, monitoring 3, version 2
- `EMSR765_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR765_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR765_AOI06_DEL_PRODUCT_v2.zip`: AOI 06, Delineation, first product, version 2
- `EMSR765_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1
- `EMSR765_AOI07_DEL_MONIT02_v1.zip`: AOI 07, Delineation, monitoring 2, version 1
- `EMSR765_AOI07_DEL_PRODUCT_v2.zip`: AOI 07, Delineation, first product, version 2
- `EMSR765_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR765_AOI08_DEL_MONIT02_v1.zip`: AOI 08, Delineation, monitoring 2, version 1
- `EMSR765_AOI08_DEL_PRODUCT_v2.zip`: AOI 08, Delineation, first product, version 2
- `EMSR765_AOI09_DEL_MONIT01_v1.zip`: AOI 09, Delineation, monitoring 1, version 1
- `EMSR765_AOI09_DEL_MONIT02_v2.zip`: AOI 09, Delineation, monitoring 2, version 2
- `EMSR765_AOI09_DEL_PRODUCT_v2.zip`: AOI 09, Delineation, first product, version 2
- `EMSR765_AOI10_DEL_MONIT01_v1.zip`: AOI 10, Delineation, monitoring 1, version 1
- `EMSR765_AOI10_DEL_MONIT02_v1.zip`: AOI 10, Delineation, monitoring 2, version 1
- `EMSR765_AOI10_DEL_PRODUCT_v2.zip`: AOI 10, Delineation, first product, version 2
- `EMSR765_AOI11_DEL_MONIT01_v1.zip`: AOI 11, Delineation, monitoring 1, version 1
- `EMSR765_AOI11_DEL_PRODUCT_v1.zip`: AOI 11, Delineation, first product, version 1
- `EMSR765_AOI12_DEL_PRODUCT_v1.zip`: AOI 12, Delineation, first product, version 1
- `EMSR765_AOI13_DEL_PRODUCT_v1.zip`: AOI 13, Delineation, first product, version 1
- `EMSR765_AOI14_DEL_PRODUCT_v1.zip`: AOI 14, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr765/emsr765-observed-event/collection.json).
