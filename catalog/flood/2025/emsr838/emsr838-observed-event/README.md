# EMSR838 Flood in Pakistan: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `observedEventA`, `maximumFloodExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR838](https://mapping.emergency.copernicus.eu/activations/EMSR838/), Flood in Pakistan (Flood, Pakistan; event 2025-08-29, activated 2025-08-29): 140,185 features from 21 product package(s), AOI 01 Rasoo Nagar, 02 Sharaqpur, 03 Pir Khalis, 04 Najabat, 05 Trimmu, 07 Sahuka, 08 Vanike, 10 Daggar, 11 Wakeel Abad. Rows by `source_layer`: floodDepthA (88,158), observedEventA (31,545), maximumFloodExtentA (20,482). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR838. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR838] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr838-observed-event.parquet` (GeoParquet), `emsr838-observed-event.pmtiles` (tiles, layer `emsr838-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (88,158), `observedEventA` (31,545), `maximumFloodExtentA` (20,482) |
| `product_type` | `DEL` (133,338), `GRA` (6,847) |
| `event_type` | `<null>` (88,158), `5-Flood` (52,020), `6-Mass Movement` (7) |
| `obj_desc` | `Estimated Flood Depth` (88,158), `Riverine flood` (50,100), `Flash flood` (1,920), `Landslide` (7) |
| `notation` | `<null>` (88,158), `Flooded area` (27,156), `Maximum flood extent` (20,482), `Flood trace` (4,382) |
| `det_method` | `Semi-automatic extraction` (131,750), `2` (8,428), `Photo-interpretation` (7) |
| `dmg_src_name` | `Not Applicable` (104,752), `ICEYE` (15,721), `Sentinel-1` (8,277), `Pleiades Neo` (6,847) |
| `value` | `<null>` (52,027), `Below 0.50` (42,615), `0.50 - 1.00` (22,299), `1.00 - 2.00` (14,409) |

## Provenance

From the EMS Rapid Mapping API record of EMSR838 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr838/emsr838-observed-event/collection.json).
