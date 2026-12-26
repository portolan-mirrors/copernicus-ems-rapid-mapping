# EMSR864 Flood in Portugal and Spain: observed event (hazard extent)

The observed event (hazard extent) layers (`floodDepthA`, `modelledEventA`, `maximumFloodExtentA`, `observedEventA`) of the Copernicus EMS Rapid Mapping activation [EMSR864](https://mapping.emergency.copernicus.eu/activations/EMSR864/), Flood in Portugal and Spain (Flood, Portugal; event 2026-02-03, activated 2026-02-03): 150,755 features from 43 product package(s), AOI 01 Ermidas Sado, 02 Rio de Moinhos, 03 Salvaterra de Magos, 04 Leiria, 05 Coimbra, 06 Aveiro, 11 Barcelos, 12 Ponte de Lima, 13 Chaves, 14 Tomar, 15 Mertola, 17 Mira River, 18 Minho river, 19 Marinha Grande North, 20 Marinha Grande South, 21 Leiria West, 22 Leiria East, 23 Cavalinhos, 24 Porto Do Carro, 25 Barreira. Rows by `source_layer`: floodDepthA (84,950), modelledEventA (31,013), maximumFloodExtentA (18,426), and 1 more value (16,366 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR864. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR864] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr864-observed-event.parquet` (GeoParquet), `emsr864-observed-event.pmtiles` (tiles, layer `emsr864-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_desc`, `value`, `det_method`, `dmg_src_id`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `event_type`, `notation`, `area`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `floodDepthA` (84,950), `modelledEventA` (31,013), `maximumFloodExtentA` (18,426), `observedEventA` (16,366) |
| `product_type` | `DEL` (149,136), `GRA` (1,619) |
| `event_type` | `<null>` (84,950), `5-Flood` (63,302), `998-Other` (1,610), `5` (889) |
| `obj_desc` | `Estimated Flood Depth` (84,950), `Riverine flood` (60,637), `Coastal flood` (2,662), `Other` (1,610) |
| `notation` | `<null>` (84,950), `Flooded area` (45,764), `Maximum flood extent` (18,100), `Loss of tree cover` (1,610) |
| `det_method` | `Modelling` (133,500), `Semi-automatic extraction` (14,873), `Photo-interpretation` (1,493), `4` (889) |
| `dmg_src_name` | `Not Applicable` (131,468), `Sentinel-1` (4,185), `RADARSAT-2` (3,941), `ICEYE` (3,850) |
| `value` | `<null>` (65,805), `Below 0.50` (40,487), `0.50 to 1.00` (18,267), `1.00 to 2.00` (12,064) |

## Provenance

From the EMS Rapid Mapping API record of EMSR864 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr864/emsr864-observed-event/collection.json).
