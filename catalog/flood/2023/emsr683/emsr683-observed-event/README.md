# EMSR683 Flood in Norway: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`, `previousObservedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR683](https://mapping.emergency.copernicus.eu/activations/EMSR683/), Flood in Norway (Flood, Norway): 2,778 features from 26 product package(s), AOI 01 Vagamo, 02 Selsverket, 03 Ringebu, 04 Segalstad, 05 Fagernes, 06 Hemsedal, 07 Bromma, 08 Dokka, 09 Honefoss, 11 Bismo, 12 Fossbergom, 13 Tessand, 14 Otta, 15 Kvam, 16 Kvikne, 17 Frya, 18 Skabu, 20 Aurdal, 21 Ulnes, 22 Bagn, 23 Al. Rows by `notation`: Flooded area (1,733), Previous flooded area (855), Not Applicable (184), and 1 more values (6 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR683. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR683] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr683-observed-event.parquet` (GeoParquet), `emsr683-observed-event.pmtiles` (tiles, layer `emsr683-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (1,923), `previousObservedEventA` (855) |
| `product_type` | `DEL` (2,778) |
| `event_type` | `5-Flood` (2,594), `6-Mass Movement` (184) |
| `obj_desc` | `Riverine flood` (2,564), `Landslide` (184), `Flash flood` (30) |
| `notation` | `Flooded area` (1,733), `Previous flooded area` (855), `Not Applicable` (184), `Flood trace` (6) |
| `det_method` | `Semi-automatic extraction` (2,402), `Photo-interpretation` (376) |
| `dmg_src_name` | `TERRASAR-X` (1,227), `RADARSAT-2` (849), `PAZ-1` (359), `COSMO-SkyMed` (112) |

## Provenance

From the EMS Rapid Mapping API record of EMSR683 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR683_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR683_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR683_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR683_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR683_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR683_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR683_AOI04_DEL_PRODUCT_v1.zip`: AOI 04, Delineation, first product, version 1
- `EMSR683_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR683_AOI06_DEL_MONIT01_v2.zip`: AOI 06, Delineation, monitoring 1, version 2
- `EMSR683_AOI06_DEL_PRODUCT_v1.zip`: AOI 06, Delineation, first product, version 1
- `EMSR683_AOI07_DEL_PRODUCT_v1.zip`: AOI 07, Delineation, first product, version 1
- `EMSR683_AOI08_DEL_MONIT01_v3.zip`: AOI 08, Delineation, monitoring 1, version 3
- `EMSR683_AOI08_DEL_PRODUCT_v2.zip`: AOI 08, Delineation, first product, version 2
- `EMSR683_AOI09_DEL_PRODUCT_v2.zip`: AOI 09, Delineation, first product, version 2
- `EMSR683_AOI11_DEL_PRODUCT_v2.zip`: AOI 11, Delineation, first product, version 2
- `EMSR683_AOI12_DEL_PRODUCT_v1.zip`: AOI 12, Delineation, first product, version 1
- `EMSR683_AOI13_DEL_PRODUCT_v1.zip`: AOI 13, Delineation, first product, version 1
- `EMSR683_AOI14_DEL_PRODUCT_v1.zip`: AOI 14, Delineation, first product, version 1
- `EMSR683_AOI15_DEL_PRODUCT_v1.zip`: AOI 15, Delineation, first product, version 1
- `EMSR683_AOI16_DEL_PRODUCT_v1.zip`: AOI 16, Delineation, first product, version 1
- `EMSR683_AOI17_DEL_PRODUCT_v1.zip`: AOI 17, Delineation, first product, version 1
- `EMSR683_AOI18_DEL_PRODUCT_v1.zip`: AOI 18, Delineation, first product, version 1
- `EMSR683_AOI20_DEL_PRODUCT_v2.zip`: AOI 20, Delineation, first product, version 2
- `EMSR683_AOI21_DEL_PRODUCT_v2.zip`: AOI 21, Delineation, first product, version 2
- `EMSR683_AOI22_DEL_PRODUCT_v1.zip`: AOI 22, Delineation, first product, version 1
- `EMSR683_AOI23_DEL_PRODUCT_v1.zip`: AOI 23, Delineation, first product, version 1

Not mirrored (the backend answered an error): `EMSR683_AOI09_DEL_MONIT01_v2.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr683/emsr683-observed-event/collection.json).
