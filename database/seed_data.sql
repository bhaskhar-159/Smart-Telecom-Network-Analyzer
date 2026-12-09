
-- =========================================
-- INSERT SAMPLE NETWORK DEVICES
-- =========================================

INSERT INTO devices (device_name, device_type, location)
VALUES
    ('CORE-R1', 'ROUTER', 'Bengaluru'),
    ('SW-01', 'SWITCH', 'Bengaluru'),
    ('SW-02', 'SWITCH', 'Mysuru'),
    ('SERVER-01', 'SERVER', 'Bengaluru'),
    ('SERVER-02', 'SERVER', 'Mysuru'),
    ('FW-01', 'FIREWALL', 'Bengaluru'),
    ('SERVER-03', 'SERVER', 'Bengaluru')
ON CONFLICT (device_name) DO NOTHING;




-- =========================================
-- INSERT NETWORK CONNECTIONS
-- =========================================

INSERT INTO network_links
    (source_device_id, destination_device_id)

SELECT
    source.device_id,
    destination.device_id

FROM (
    VALUES
        ('CORE-R1', 'SW-01'),
        ('CORE-R1', 'SW-02'),
        ('SW-01', 'SW-02'),
        ('SW-01', 'SERVER-01'),
        ('SW-02', 'SERVER-02'),
        ('SW-01', 'FW-01'),
        ('FW-01', 'SERVER-03')
) AS connections(source_name, destination_name)

JOIN devices AS source
    ON source.device_name = connections.source_name

JOIN devices AS destination
    ON destination.device_name = connections.destination_name

ON CONFLICT (source_device_id, destination_device_id)
DO NOTHING;
