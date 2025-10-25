// Global variables
let currentPage = 0;
let dates = [];
let currentRecords = [];

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    loadData();
    startScheduler();
});

// Load available dates
async function loadData() {
    try {
        const response = await fetch('api/get_dates.php');
        if (response.ok) {
            dates = await response.json();
            if (dates.length > 0) {
                loadRecordsForDate(dates[currentPage]);
            }
        }
    } catch (error) {
        console.error('Error loading data:', error);
    }
}

// Load records for a specific date
async function loadRecordsForDate(date) {
    try {
        const response = await fetch(`api/get_records.php?date=${date}`);
        if (response.ok) {
            currentRecords = await response.json();
            updateTable();
            updateNavigation();
        }
    } catch (error) {
        console.error('Error loading records:', error);
    }
}

// Update the table with current records
function updateTable() {
    const tableBody = document.getElementById('table-body');
    tableBody.innerHTML = '';
    
    currentRecords.forEach(record => {
        const row = document.createElement('tr');
        
        // Apply color classes for special colors
        let colorClass = '';
        if (record.colour === 'red') {
            colorClass = 'red';
        } else if (record.colour === 'green') {
            colorClass = 'green';
        }
        
        row.innerHTML = `
            <td>${record.id}</td>
            <td>${record.date}</td>
            <td>${record.day}</td>
            <td>${record.time}</td>
            <td>${record.issue_number}</td>
            <td class="${colorClass}">${record.number}</td>
            <td>${record.big_small}</td>
            <td class="${colorClass}">${record.colour}</td>
        `;
        
        tableBody.appendChild(row);
    });
}

// Update navigation controls
function updateNavigation() {
    const currentDateElement = document.getElementById('current-date');
    if (dates.length > 0 && currentPage < dates.length) {
        const dateObj = new Date(dates[currentPage]);
        const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
        currentDateElement.textContent = dateObj.toLocaleDateString('en-US', options);
    } else {
        currentDateElement.textContent = 'No data available';
    }
    
    // Enable/disable navigation buttons
    document.getElementById('prev-day').disabled = currentPage >= dates.length - 1;
    document.getElementById('next-day').disabled = currentPage <= 0;
}

// Change day (pagination)
function changeDay(direction) {
    currentPage += direction;
    if (currentPage < 0) {
        currentPage = 0;
    }
    if (currentPage >= dates.length) {
        currentPage = dates.length - 1;
    }
    
    if (dates.length > 0) {
        loadRecordsForDate(dates[currentPage]);
    }
}

// Start scheduler to fetch data every minute
function startScheduler() {
    // Fetch data every minute
    setInterval(async () => {
        try {
            await fetch('api/fetch_data.php');
            // Reload data after fetching
            loadData();
        } catch (error) {
            console.error('Error in scheduler:', error);
        }
    }, 60000); // 60 seconds
}