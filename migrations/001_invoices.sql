BEGIN;
CREATE TABLE open_invoice (
    invoice TEXT PRIMARY KEY NOT NULL CHECK(length(trim(invoice)) > 0),
    issued TEXT NOT NULL,
    deadline TEXT NOT NULL,
    due TEXT NOT NULL,
    gross_minor INTEGER NOT NULL CHECK(gross_minor > 0),
    rate_bps INTEGER NOT NULL CHECK(rate_bps BETWEEN 0 AND 10000),
    CHECK(issued <= deadline AND deadline <= due)
) STRICT;
COMMIT;
