<?php
header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');

// Include database configuration
require_once '../config/db_config.php';

try {
    // Fetch data from the WinGo API
    $url = 'https://draw.ar-lottery01.com/WinGo/WinGo_1M/GetHistoryIssuePage.json';
    $response = file_get_contents($url);
    
    if ($response !== false) {
        $data = json_decode($response, true);
        
        // Process and save the latest record
        if (isset($data['data']) && count($data['data']) > 0) {
            $latest_record = $data['data'][0];
            
            // Extract data
            $issue_number = $latest_record['issueNumber'] ?? '';
            $number = (int)($latest_record['number'] ?? 0);
            
            // Process date and time in IST
            date_default_timezone_set('Asia/Kolkata');
            $now = new DateTime();
            
            $date = $now->format('Y-m-d');
            $day = $now->format('l');
            $time = $now->format('h:i:s A');
            
            // Determine Big/Small
            $big_small = ($number >= 5) ? 'Big' : 'Small';
            
            // Determine color
            $colour_map = [
                0 => 'red', 1 => 'red', 2 => 'red', 3 => 'green', 4 => 'green',
                5 => 'green', 6 => 'red', 7 => 'red', 8 => 'green', 9 => 'green'
            ];
            $colour = $colour_map[$number] ?? 'unknown';
            
            // Save to database
            $conn = getDbConnection();
            
            $stmt = $conn->prepare("INSERT INTO wingo_records (date, day, time, issue_number, number, big_small, colour) VALUES (?, ?, ?, ?, ?, ?, ?)");
            $stmt->bind_param("ssssiss", $date, $day, $time, $issue_number, $number, $big_small, $colour);
            
            if ($stmt->execute()) {
                echo json_encode(['success' => true, 'message' => 'Record saved successfully']);
            } else {
                echo json_encode(['success' => false, 'message' => 'Failed to save record']);
            }
            
            $stmt->close();
            $conn->close();
        } else {
            echo json_encode(['success' => false, 'message' => 'No data received from API']);
        }
    } else {
        echo json_encode(['success' => false, 'message' => 'Failed to fetch data from API']);
    }
} catch (Exception $e) {
    echo json_encode(['success' => false, 'message' => 'Error: ' . $e->getMessage()]);
}
?>