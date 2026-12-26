# EMSR703 Tropical cyclone OTIS-23 in Acapulco, Mexico: observed event (hazard extent)

The observed event (hazard extent) layers (`observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR703](https://mapping.emergency.copernicus.eu/activations/EMSR703/), Tropical cyclone OTIS-23 in Acapulco, Mexico (Storm, Mexico): 10,075 features from 4 product package(s), AOI 01 Acapulco Coast, 02 Acapulco Inland. Rows by `notation`: Flooded area (8,928), Flood trace (873), Not Applicable (274). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR703. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR703] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr703-observed-event.parquet` (GeoParquet), `emsr703-observed-event.pmtiles` (tiles, layer `emsr703-observed-event`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `observedEventA` (10,075) |
| `product_type` | `GRA` (10,075) |
| `event_type` | `5-Flood` (9,801), `6-Mass Movement` (274) |
| `obj_desc` | `Flash flood` (8,367), `Riverine flood` (1,434), `Landslide` (274) |
| `notation` | `Flooded area` (8,928), `Flood trace` (873), `Not Applicable` (274) |
| `det_method` | `Semi-automatic extraction` (8,300), `Photo-interpretation` (1,775) |
| `dmg_src_name` | `Pleiades Neo` (10,008), `WorldView-3` (67) |

## Provenance

From the EMS Rapid Mapping API record of EMSR703 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR703_AOI01_GRA_MONIT01_v2.zip`: AOI 01, Grading, monitoring 1, version 2
- `EMSR703_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1
- `EMSR703_AOI02_GRA_MONIT01_v2.zip`: AOI 02, Grading, monitoring 1, version 2
- `EMSR703_AOI02_GRA_PRODUCT_v2.zip`: AOI 02, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr703/emsr703-observed-event/collection.json).
