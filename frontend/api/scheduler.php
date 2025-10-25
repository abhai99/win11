<?php
// This script can be called by a cron job to fetch data periodically
// Example cron job: * * * * * curl -s https://yourdomain.com/api/scheduler.php

header('Content-Type: application/json');
header('Access-Control-Allow-Origin: *');

// Include the fetch data functionality
include 'fetch_data.php';

// The fetch_data.php script will handle the actual data fetching and saving
?>