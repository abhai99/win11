<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

// Include database configuration
require_once '../config/db_config.php';

try {
    // Connect to database
    $conn = getDbConnection();
    
    // Prepare and execute query
    $stmt = $conn->prepare("SELECT DISTINCT date FROM wingo_records ORDER BY date DESC");
    $stmt->execute();
    
    $result = $stmt->get_result();
    $dates = [];
    
    while ($row = $result->fetch_assoc()) {
        $dates[] = $row['date'];
    }
    
    $stmt->close();
    $conn->close();
    
    echo json_encode($dates);
    
} catch (Exception $e) {
    echo json_encode(['success' => false, 'message' => 'Error: ' . $e->getMessage()]);
}
?>