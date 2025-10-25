# Deployment Guide

This guide explains how to deploy the WinGo Data Tracker application to a shared hosting environment like Hostinger.

## Prerequisites

1. A Hostinger account with shared hosting
2. Access to cPanel or similar hosting control panel
3. PHP and MySQL support (included in most shared hosting plans)
4. Ability to set up cron jobs

## Deployment Steps

### 1. Upload Files

1. Upload the contents of the `frontend` directory to your public_html directory or subdirectory
2. Ensure all PHP files are uploaded correctly

### 2. Database Setup

1. Create a MySQL database in your hosting control panel
2. Note the database name, username, and password
3. Update the database configuration in `config/db_config.php`:
   ```php
   define('DB_HOST', 'your_database_host');
   define('DB_USER', 'your_database_username');
   define('DB_PASSWORD', 'your_database_password');
   define('DB_NAME', 'your_database_name');
   define('DB_PORT', 3306);
   ```
4. Run the database initialization script by visiting:
   `https://yourdomain.com/init_db.php`

### 3. Set Up Cron Jobs

To automatically fetch data every minute, set up a cron job:

1. In your hosting control panel, find the "Cron Jobs" section
2. Create a new cron job with the following settings:
   - Command: `curl -s https://yourdomain.com/api/scheduler.php`
   - Schedule: Every minute (* * * * *)

### 4. Test the Application

1. Visit your domain in a web browser
2. The application should load and display any existing data
3. New data should be fetched automatically every minute

## Troubleshooting

### Common Issues

1. **Database Connection Errors**:
   - Double-check your database credentials in `config/db_config.php`
   - Ensure your database user has proper permissions

2. **Cron Job Not Working**:
   - Verify the cron job is set to run every minute
   - Check that the URL in the cron job is correct
   - Some hosts require full paths instead of URLs

3. **PHP Errors**:
   - Ensure your hosting plan supports the required PHP version
   - Check error logs in your hosting control panel

### Support

If you encounter any issues during deployment, please contact support or refer to your hosting provider's documentation.