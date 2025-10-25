<?php
// Database configuration
define('DB_HOST', 'srv1676.hstgr.io');
define('DB_USER', 'u812857584_win99');
define('DB_PASSWORD', 'Wingo99@');
define('DB_NAME', 'u812857584_win99');
define('DB_PORT', 3306);

// Create connection
function getDbConnection() {
    $conn = new mysqli(DB_HOST, DB_USER, DB_PASSWORD, DB_NAME, DB_PORT);
    
    // Check connection
    if ($conn->connect_error) {
        die("Connection failed: " . $conn->connect_error);
    }
    
    return $conn;
}
?>