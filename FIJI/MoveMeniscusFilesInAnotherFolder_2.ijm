// Define paths
csvFilePath = "C:/Users/SPL_ImageAnalysis-WS/Downloads/384/240729_FinalResults_384wells.csv";
sourceDir = "C:/Users/SPL_ImageAnalysis-WS/Downloads/384/All/";
destinationDir = "C:/Users/SPL_ImageAnalysis-WS/Downloads/384/Meniscus/";

File.makeDirectory(destinationDir);

// Open the CSV file
fileContent = File.openAsString(csvFilePath);
lines = split(fileContent, "\n");


// Process each line in the CSV file
for (i = 1; i < lines.length; i++) { // Start from 1 to skip header
    line = split(lines[i], ",");
  
    fileName = line[0];
    overlapping = line[1];
    print(overlapping);

    if (overlapping == "Meniscus") {
        sourceFile = sourceDir + fileName;
        print(sourceFile);
        destinationFile = destinationDir + fileName;
        print(destinationFile);

        // Move the file if it exists
        if (File.exists(sourceFile)) {
            File.rename(sourceFile, destinationFile);
            
            print("Moved: " + fileName);
        } else {
            print("File not found: " + fileName);
        }
    }
}

//print("All specified files moved successfully.");
