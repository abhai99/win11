<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WinGo Data Tracker</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h1>WinGo Data Tracker</h1>
        
        <div class="navigation">
            <button id="prev-day" onclick="changeDay(-1)">Previous Day</button>
            <span id="current-date"></span>
            <button id="next-day" onclick="changeDay(1)">Next Day</button>
        </div>
        
        <table id="data-table">
            <thead>
                <tr>
                    <th>Id</th>
                    <th>Date</th>
                    <th>Day</th>
                    <th>Time</th>
                    <th>Issue Number</th>
                    <th>Number</th>
                    <th>Big/Small</th>
                    <th>Colour</th>
                </tr>
            </thead>
            <tbody id="table-body">
                <!-- Data will be loaded here -->
            </tbody>
        </table>
        
        <div class="pagination">
            <button id="prev-page" onclick="changePage(-1)">Previous Page</button>
            <span id="page-info"></span>
            <button id="next-page" onclick="changePage(1)">Next Page</button>
        </div>
    </div>
    
    <script src="script.js"></script>
</body>
</html>