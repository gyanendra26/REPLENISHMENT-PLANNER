-- ==========================================
-- DATABASE SCHEMA: CREATE TABLE
-- ==========================================
CREATE TABLE IF NOT EXISTS replenishment_data (
    facility_id TEXT,
    category_name TEXT,
    manufacturername TEXT,
    facility_name TEXT,
    jpin TEXT,
    title TEXT,
    pvname TEXT,
    vendor_lead_time INTEGER,
    inv_norm INTEGER,
    safety_stock INTEGER,
    vendor_id TEXT,
    vendor_name TEXT,
    current_vendor_mov REAL,
    minimum_order_criteria TEXT,
    max_allocated_space INTEGER,
    case_size INTEGER,
    cases_allocated REAL,
    space_value REAL,
    current_inventory INTEGER,
    inventory_breakup TEXT,
    max_drr INTEGER,
    deadweight REAL,
    earliest_promise_date TEXT,
    open_po_details TEXT,
    orderedquantity INTEGER,
    open_po_value REAL,
    open_po_cases REAL,
    final_suggestion INTEGER,
    final_days_of_inventory INTEGER,
    final_cases_suggestion INTEGER,
    final_value INTEGER,
    final_tonnage REAL,
    mov_check TEXT,
    mrp REAL,
    cp REAL,
    sales_band TEXT
);

-- ==========================================
-- QUERY 1: VENDOR-LEVEL SUMMARY
-- ==========================================
SELECT 
    vendor_id,
    vendor_name,
    COUNT(DISTINCT jpin) AS total_skus,
    SUM(final_suggestion) AS total_units_ordered,
    SUM(final_cases_suggestion) AS total_cases_ordered,
    ROUND(SUM(final_value), 2) AS total_purchase_value,
    ROUND(SUM(final_tonnage), 3) AS total_tonnage,
    mov_check AS mov_status
FROM replenishment_data
GROUP BY vendor_id, vendor_name, mov_check
ORDER BY total_purchase_value DESC;

-- ==========================================
-- QUERY 2: TOP 10 RISKIEST SKUs
-- ==========================================
SELECT 
    facility_name,
    vendor_name,
    jpin,
    title,
    max_drr,
    current_inventory,
    orderedquantity,
    ROUND(CAST(current_inventory AS REAL) / max_drr, 2) AS current_days_of_inventory,
    final_suggestion AS recommended_order_units
FROM replenishment_data
WHERE max_drr > 0
ORDER BY current_days_of_inventory ASC
LIMIT 10;
