SELECT CURRENT_USER() AS account, VERSION() AS mysql_version,
       @@port AS port, CONNECTION_ID() AS connection_id,
       'Иванова Алина Даниловна' AS student;
