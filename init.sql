CREATE TABLE Tenants (
    tenant_id SERIAL PRIMARY KEY,
    company_name VARCHAR(100),
    director VARCHAR(100),
    phone VARCHAR(20)
);

CREATE TABLE Premises (
    room_id SERIAL PRIMARY KEY,
    area DECIMAL(10,2),
    price_per_m2 DECIMAL(10,2),
    floor INT,
    phone_exists BOOLEAN,
    decoration VARCHAR(20)
);

CREATE TABLE Rent (
    contract_id SERIAL PRIMARY KEY,
    start_date DATE,
    duration_days INT,
    purpose VARCHAR(20),

    tenant_id INT REFERENCES Tenants(tenant_id),
    room_id INT REFERENCES Premises(room_id)
);