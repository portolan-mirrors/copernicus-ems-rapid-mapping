# EMSR839 Earthquake in Afghanistan: hydrography

The hydrography layers (`hydrographyL`, `hydrographyA`) of the Copernicus EMS Rapid Mapping activation [EMSR839](https://mapping.emergency.copernicus.eu/activations/EMSR839/), Earthquake in Afghanistan (Earthquake, Afghanistan): 602 features from 10 product package(s), AOI 01 Dona'i, 02 Babur, 05 Kuz Kunar, 06 Nakamora Park, 07 Bamba Kot, 08 Daruntah Dam, 09 Garangal, 10 Asadabad, 11 Chapa Dara, 12 Surdan park. Rows by `source_layer`: hydrographyL (536), hydrographyA (66). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR839. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR839] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr839-hydrography.parquet` (GeoParquet), `emsr839-hydrography.pmtiles` (tiles, layer `emsr839-hydrography`), `styles/default.json`.

## Columns

22 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `simplified`, `name`, `notation`, `or_src_id`, `cd_value`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `hydrographyL` (536), `hydrographyA` (66) |
| `product_type` | `REF` (602) |
| `notation` | `Not Applicable` (602) |
| `obj_type` | `BH141-Stream` (362), `BH140-River` (189), `BH130-Reservoir` (43), `BH080-Lake` (8) |
| `or_src_name` | `ESRI World Imagery` (253), `Open Street Map` (184), `WorldView-2` (87), `WorldView-3` (46) |

## Provenance

From the EMS Rapid Mapping API record of EMSR839 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR839_AOI01_REF_PRODUCT_v1.zip`: AOI 01, Reference, first product, version 1
- `EMSR839_AOI02_REF_PRODUCT_v1.zip`: AOI 02, Reference, first product, version 1
- `EMSR839_AOI05_REF_PRODUCT_v1.zip`: AOI 05, Reference, first product, version 1
- `EMSR839_AOI06_REF_PRODUCT_v1.zip`: AOI 06, Reference, first product, version 1
- `EMSR839_AOI07_REF_PRODUCT_v1.zip`: AOI 07, Reference, first product, version 1
- `EMSR839_AOI08_REF_PRODUCT_v1.zip`: AOI 08, Reference, first product, version 1
- `EMSR839_AOI09_REF_PRODUCT_v1.zip`: AOI 09, Reference, first product, version 1
- `EMSR839_AOI10_REF_PRODUCT_v2.zip`: AOI 10, Reference, first product, version 2
- `EMSR839_AOI11_REF_PRODUCT_v2.zip`: AOI 11, Reference, first product, version 2
- `EMSR839_AOI12_REF_PRODUCT_v1.zip`: AOI 12, Reference, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr839/emsr839-hydrography/collection.json).
