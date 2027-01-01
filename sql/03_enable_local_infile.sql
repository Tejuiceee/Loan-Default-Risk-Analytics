-- Phase 3, Step 3: Enable local CSV loading on the MySQL server.
-- Also set OPT_LOCAL_INFILE=1 in the Workbench connection:
-- Database > Manage Connections > Advanced > Others, then reconnect.

SET GLOBAL local_infile = 1;

SHOW GLOBAL VARIABLES LIKE 'local_infile';
