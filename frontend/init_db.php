<?php
// Database initialization script
// Run this script once to create the required table

header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');

// Include database configuration
require_once 'config/db_config.php';

try {
    // Connect to database
    $conn = getDbConnection();
    
    // Create the records table
    $createTableQuery = "
    CREATE TABLE IF NOT EXISTS wingo_records (
        id INT AUTO_INCREMENT PRIMARY KEY,
        date DATE NOT NULL,
        day VARCHAR(10) NOT NULL,
        time TIME NOT NULL,
        issue_number VARCHAR(20) NOT NULL,
        number INT NOT NULL,
        big_small VARCHAR(10) NOT NULL,
        colour VARCHAR(10) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )";
    
    if ($conn->query($createTableQuery) === TRUE) {
        echo json_encode(['success' => true, 'message' => 'Table created successfully']);
    } else {
        echo json_encode(['success' => false, 'message' => 'Error creating table: ' . $conn->error]);
    }
    
    $conn->close();
    
} catch (Exception $e) {
    echo json_encode(['success' => false, 'message' => 'Error: ' . $e->getMessage()]);
}
?>