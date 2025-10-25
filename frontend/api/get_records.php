<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

// Include database configuration
require_once '../config/db_config.php';

try {
    // Get date parameter
    $date = $_GET['date'] ?? null;
    
    if (!$date) {
        echo json_encode(['success' => false, 'message' => 'Date parameter is required']);
        exit;
    }
    
    // Connect to database
    $conn = getDbConnection();
    
    // Prepare and execute query
    $stmt = $conn->prepare("SELECT id, date, day, time, issue_number, number, big_small, colour FROM wingo_records WHERE date = ? ORDER BY time DESC");
    $stmt->bind_param("s", $date);
    $stmt->execute();
    
    $result = $stmt->get_result();
    $records = [];
    
    while ($row = $result->fetch_assoc()) {
        $records[] = $row;
    }
    
    $stmt->close();
    $conn->close();
    
    echo json_encode($records);
    
} catch (Exception $e) {
    echo json_encode(['success' => false, 'message' => 'Error: ' . $e->getMessage()]);
}
?>