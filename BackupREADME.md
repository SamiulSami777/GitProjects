# FAA ARMT Backup Security Script
A Bash command-line backup security application that allows users to:

select an airport from a menu  
automatically generate a valid FAA backup filename  
create a backup file with the required size  
generate a SHA-256 checksum for file integrity  
compress and encrypt the backup file  
decrypt and restore the backup file  
verify file integrity by comparing checksums  

This project is designed to simulate the FAA Airport Resource Management Tool (ARMT) backup security requirements.

## Features

### 1. Airport Selection Menu
Users can:

choose an airport from a predefined menu  

Available airports include:

PHL – Philadelphia International  
JFK – John F. Kennedy International  
LAX – Los Angeles International  
MIA – Miami International  
ORD – Chicago O’Hare International  

---

### 2. Automatic Backup File Creation
The program automatically:

generates a backup filename using the selected FAA airport code and the current date  
validates the filename format  
creates the backup file in the correct airport directory  
ensures the backup file is at least 20 KB in size  

Each backup file follows this format:

FAALIDYYYYMMDD.backup  

Example:

PHL20260419.backup  

---

### 3. Checksum Generation
The script generates a SHA-256 checksum file for the backup.

Each checksum file:

is stored in the airport directory  
is used later to verify that the restored file matches the original backup  

---

### 4. Compression and Encryption
The script:

compresses the backup file into a `.tar.gz` archive  
encrypts the compressed archive using GPG symmetric encryption  
stores the secured files inside a `secured` folder under the selected airport directory  

This helps simulate protection of backup data at rest.

---

### 5. Original Backup Removal
After encryption, the script removes the original backup file from the main airport directory.

This leaves the secured encrypted version as the protected copy.

---

### 6. Decryption and Restoration
The program can:

decrypt the encrypted archive  
decompress the decrypted archive  
restore the original `.backup` file into the secured folder  

This demonstrates that the backup can be safely recovered when needed.

---

### 7. File Integrity Verification
The script compares:

the original SHA-256 checksum  
the checksum of the restored backup file  

If both values match, the script confirms that file integrity has been maintained.

---

### 8. Directory Listing Output
At the end of execution, the script displays:

all files stored in the airport directory  
all files stored in the secured directory  

This helps users confirm that the backup, checksum, compressed archive, encrypted archive, decrypted archive, and restored backup were all created successfully.

## Technologies Used

Bash  
sha256sum – for checksum generation  
tar – for file compression and decompression  
gpg – for file encryption and decryption  
truncate – for creating a minimum 20 KB backup file  
date – for generating the current date in filename format  
awk – for extracting checksum values  

## Project Structure

├── backup_script.sh # Main Bash script  
├── artmbackupdir/  
│   ├── PHL/  
│   │   ├── PHL20260419.backup.sha256  
│   │   └── secured/  
│   │       ├── PHL20260419.backup.tar.gz  
│   │       ├── PHL20260419.backup.tar.gz.gpg  
│   │       ├── PHL20260419_decrypted.tar.gz  
│   │       └── PHL20260419_restored.backup  
│   ├── JFK/  
│   ├── LAX/  
│   ├── MIA/  
│   └── ORD/  
├── README.md # Project documentation  

## How It Works

1. The user runs the script  
2. The program displays an airport selection menu  
3. The user selects an airport  
4. The script generates a valid FAA backup filename using today’s date  
5. The script creates the backup file  
6. A SHA-256 checksum is generated  
7. The backup file is compressed  
8. The compressed file is encrypted  
9. The original backup is removed  
10. The encrypted file is decrypted  
11. The decrypted archive is decompressed  
12. The restored file is verified against the original checksum  

## Example Output

Generated backup filename: PHL20260419.backup  
Filename is valid  
Backup created: /artmbackupdir/PHL/PHL20260419.backup  
Checksum created: /artmbackupdir/PHL/PHL20260419.backup.sha256  
File compression successful  
Encryption successful  
Original backup file removed successfully  
Decryption successful  
Decompression successful  
File integrity verified  

## Purpose of the Project

This project was created to demonstrate:

file handling in Bash  
directory management  
checksum generation and validation  
compression and encryption workflows  
backup recovery procedures  
basic security automation for protecting sensitive files  

## Notes

The script is intended for academic and demonstration purposes.  
The backup file created is a simulated backup file for testing.  
The project follows the FAA-style naming convention for site backup files.  

## Author

Samiul Sami  
Cybersecurity Student
