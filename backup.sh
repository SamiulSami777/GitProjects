#!/bin/bash

#===== Configuration =====
MAIN_BACKUP_DIR="/mnt/c/Users/samiu/Desktop/BACKUP_SCRIPT_242/artmbackupdir"

#===== Airport Menu =====
echo "Choose an airport:"
echo "1. PHL - Philadelphia International"
echo "2. JFK - John F. Kennedy International"
echo "3. LAX - Los Angeles International"
echo "4. MIA - Miami International"
echo "5. ORD - Chicago O'Hare International"
echo "--------------------------------------------------"

read -p "Enter your choice (1-5): " choice

#===== Assign FAA code based on choice =====
if [ "$choice" = "1" ]; then
    faalid="PHL"
elif [ "$choice" = "2" ]; then
    faalid="JFK"
elif [ "$choice" = "3" ]; then
    faalid="LAX"
elif [ "$choice" = "4" ]; then
    faalid="MIA"
elif [ "$choice" = "5" ]; then
    faalid="ORD"
else
    echo "Invalid choice"
    exit 1
fi

#===== Auto-create filename =====
today=$(date +%Y%m%d)
file="${faalid}${today}.backup"

echo "Generated backup filename: $file"

#===== Validate final filename =====
if [[ ! "$file" =~ ^[A-Z0-9]{3,4}[0-9]{8}\.backup$ ]]; then
    echo "Invalid generated filename"
    exit 1
fi

echo "Filename is valid"

#===== Directory Setup =====
AIRPORT_DIR="$MAIN_BACKUP_DIR/$faalid"
SECURED_DIR="$AIRPORT_DIR/secured"

mkdir -p "$AIRPORT_DIR"
mkdir -p "$SECURED_DIR"

echo "Airport directory: $AIRPORT_DIR"
echo "Secured directory: $SECURED_DIR"
echo "--------------------------------------------------"

#===== Create Backup File =====
echo "Creating Backup..."
echo "--------------------------------------------------"

touch "$AIRPORT_DIR/$file"

if [ $? -eq 0 ]; then
    echo "Backup created: $AIRPORT_DIR/$file"
    truncate -s 20k "$AIRPORT_DIR/$file"
else
    echo "Backup failed"
    exit 1
fi

#===== Create Checksum =====
echo "Creating Checksum..."
echo "--------------------------------------------------"

sha256sum "$AIRPORT_DIR/$file" > "$AIRPORT_DIR/$file.sha256"

if [ $? -eq 0 ]; then
    echo "Checksum created: $AIRPORT_DIR/$file.sha256"
else
    echo "Checksum failed"
    exit 1
fi

#===== Compress File =====
echo "Compressing File..."
echo "--------------------------------------------------"

tar -czf "$SECURED_DIR/$file.tar.gz" -C "$AIRPORT_DIR" "$file"

if [ -f "$SECURED_DIR/$file.tar.gz" ]; then
    echo "File compression successful"
else
    echo "File compression failed"
    exit 1
fi

#===== Encrypt File =====
echo "Encrypting File..."
echo "--------------------------------------------------"

gpg --output "$SECURED_DIR/$file.tar.gz.gpg" --symmetric "$SECURED_DIR/$file.tar.gz"

if [ -f "$SECURED_DIR/$file.tar.gz.gpg" ]; then
    echo "Encryption successful"
else
    echo "Encryption failed"
    exit 1
fi

#===== Remove Original Backup File =====
echo "Removing original backup file from airport directory..."
echo "--------------------------------------------------"

rm "$AIRPORT_DIR/$file"

if [ ! -f "$AIRPORT_DIR/$file" ]; then
    echo "Original backup file removed successfully"
else
    echo "Failed to remove original backup file"
    exit 1
fi

#===== Decrypt File =====
echo "Decrypting File..."
echo "--------------------------------------------------"

encrypted_file="$SECURED_DIR/$file.tar.gz.gpg"
decrypted_archive="$SECURED_DIR/${file%.backup}_decrypted.tar.gz"
restored_file="$SECURED_DIR/${file%.backup}_restored.backup"

if gpg --output "$decrypted_archive" --decrypt "$encrypted_file"; then
    echo "Decryption successful"
else
    echo "Decryption failed"
    exit 1
fi

#===== Decompress File =====
echo "Decompressing File..."
echo "--------------------------------------------------"

if tar -xOzf "$decrypted_archive" "$file" > "$restored_file"; then
    echo "Decompression successful"
else
    echo "Decompression failed"
    exit 1
fi

#===== File Integrity Verification =====
echo "File Integrity Verification..."
echo "--------------------------------------------------"

original=$(awk '{print $1}' "$AIRPORT_DIR/$file.sha256")
new=$(sha256sum "$restored_file" | awk '{print $1}')

echo "original: $original"
echo "new:      $new"

if [ "$original" = "$new" ]; then
    echo "File integrity verified"
else
    echo "File integrity failed"
fi

echo "Files stored in $AIRPORT_DIR:"
ls -1 "$AIRPORT_DIR"

echo "--------------------------------------------------"
echo "Files stored in $SECURED_DIR:"
ls -1 "$SECURED_DIR"





