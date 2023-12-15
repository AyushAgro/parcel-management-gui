# Parcel Management System

A comprehensive desktop application for managing parcel tracking and delivery information. Built with Python and tkinter, this application provides an intuitive graphical user interface for tracking parcels, managing sender and recipient information, and monitoring delivery status.

## Features

- **Parcel Tracking**: Add, update, and delete parcel records with unique tracking numbers
- **Contact Management**: Store sender and recipient information with complete addresses
- **Status Monitoring**: Track parcel status (Pending, In Transit, Delivered, Returned)
- **Data Export**: Export parcel data to JSON format for backup and analysis
- **SQLite Database**: Local database storage for reliable data persistence
- **User-Friendly Interface**: Clean and intuitive GUI with form validation
- **Search and Filter**: Easy navigation through parcel records

## Technologies Used

- **Python 3.6+**: Core programming language
- **tkinter**: GUI framework (included with Python)
- **SQLite3**: Database management
- **JSON**: Data export functionality
- **datetime**: Timestamp handling

## Installation

### Prerequisites

- Python 3.6 or higher
- No additional dependencies required (uses only Python standard library)

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/parcel-management-gui.git
   cd parcel-management-gui
   ```

2. Run the application:
   ```bash
   python parcel_manager.py
   ```

## Usage

### Adding a New Parcel

1. Fill in the required fields:
   - **Tracking Number**: Unique identifier for the parcel
   - **Sender**: Name of the person sending the parcel
   - **Recipient**: Name of the person receiving the parcel
   - **Address**: Complete delivery address
   - **Weight**: Weight in kilograms
   - **Status**: Current status (Pending, In Transit, Delivered, Returned)

2. Click "Add Parcel" to save the record

### Updating Parcel Information

1. Select a parcel from the list
2. Modify the information in the form fields
3. Click "Update Parcel" to save changes

### Deleting a Parcel

1. Select the parcel to delete from the list
2. Click "Delete Parcel"
3. Confirm the deletion

### Exporting Data

1. Click "Export Data" to save all parcel information
2. Choose a location and filename for the JSON export
3. The exported file contains all parcel data in JSON format

## Database Schema

The application uses SQLite with the following table structure:

```sql
CREATE TABLE parcels (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tracking_number TEXT UNIQUE,
    sender TEXT,
    recipient TEXT,
    address TEXT,
    weight REAL,
    status TEXT,
    created_date TEXT,
    updated_date TEXT
);
```

## File Structure

```
parcel-management-gui/
├── parcel_manager.py      # Main application file
├── requirements.txt       # Dependencies (none required)
├── .gitignore           # Git ignore rules
├── LICENSE              # MIT License
├── README.md            # This file
└── parcels.db           # SQLite database (created on first run)
```

## Development

### Running in Development Mode

```bash
python parcel_manager.py
```

### Database Location

The SQLite database (`parcels.db`) is created automatically in the application directory on first run.

### Data Backup

Use the export functionality to create JSON backups of your parcel data:

```bash
# Export data through the GUI
# File will be saved as JSON format
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For support and questions, please open an issue on GitHub or contact the maintainer.

## Changelog

### Version 1.0.0
- Initial release
- Basic CRUD operations for parcels
- SQLite database integration
- JSON export functionality
- User-friendly GUI interface

## Acknowledgments

- Built with Python standard library modules
- GUI framework provided by tkinter
- Database management with SQLite3 