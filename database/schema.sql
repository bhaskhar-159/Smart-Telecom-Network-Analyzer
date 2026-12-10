
-- =========================================
-- SMART TELECOM NETWORK ANALYZER
-- DATABASE SCHEMA
-- =========================================

-- 1. Store network devices
CREATE TABLE devices (
    device_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    device_name VARCHAR(100) UNIQUE NOT NULL,
    device_type VARCHAR(30) NOT NULL,
    location VARCHAR(100),
    status VARCHAR(10) NOT NULL DEFAULT 'UP',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT valid_device_type
        CHECK (device_type IN ('ROUTER', 'SWITCH', 'SERVER', 'FIREWALL')),

    CONSTRAINT valid_device_status
        CHECK (status IN ('UP', 'DOWN'))
);


-- 2. Store connections between devices
CREATE TABLE network_links (
    link_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source_device_id BIGINT NOT NULL,
    destination_device_id BIGINT NOT NULL,

    CONSTRAINT fk_source_device
        FOREIGN KEY (source_device_id)
        REFERENCES devices(device_id),

    CONSTRAINT fk_destination_device
        FOREIGN KEY (destination_device_id)
        REFERENCES devices(device_id),

    CONSTRAINT different_devices
        CHECK (source_device_id <> destination_device_id),

    CONSTRAINT unique_network_link
        UNIQUE (source_device_id, destination_device_id)
);


-- 3. Store network failure incidents
CREATE TABLE incidents (
    incident_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    device_id BIGINT NOT NULL,
    severity VARCHAR(20) NOT NULL,
    description TEXT,
    impact_count INTEGER NOT NULL DEFAULT 0,
    status VARCHAR(20) NOT NULL DEFAULT 'OPEN',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP,

    CONSTRAINT fk_incident_device
        FOREIGN KEY (device_id)
        REFERENCES devices(device_id),

    CONSTRAINT valid_severity
        CHECK (severity IN ('CRITICAL', 'HIGH', 'MEDIUM', 'LOW')),

    CONSTRAINT valid_incident_status
        CHECK (status IN ('OPEN', 'IN_PROGRESS', 'RESOLVED'))
);
