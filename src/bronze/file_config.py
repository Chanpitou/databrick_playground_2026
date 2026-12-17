BASE_PATH = "/Volumes/databrick_playground/bronze/source_systems"

path_config = [
    {
        "path": f"{BASE_PATH}/cust_info.csv",
        "table": "crm_cust_info_raw"
    },
    {
        "path": f"{BASE_PATH}/prd_info.csv",
        "table": "crm_prd_info_raw"
    },
    {
        "path": f"{BASE_PATH}/sales_details.csv",
        "table": "crm_sales_details_raw"
    },
    {
        "path": f"{BASE_PATH}/CUST_AZ12.csv",
        "table": "erp_cust_az12_raw"
    },
    {
        "path": f"{BASE_PATH}/LOC_A101.csv",
        "table": "erp_LOC_A101_raw"
    },
    {
        "path": f"{BASE_PATH}/PX_CAT_G1V2.csv",
        "table": "erp_PX_CAT_G1V2_raw"
    },
]