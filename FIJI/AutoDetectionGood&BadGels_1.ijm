//setBatchMode(true);
directory=getDirectory("Choose the directory of your files");
dir=getDirectory("Choose the directory where you want to save the csv file");
filelist = getFileList(directory);

// Temporary CSV file path
tempCsvPath = dir + "FinalResults_384wells.csv";
// Create or clear the temporary CSV file
File.saveString("Filename,Overlapping\n", tempCsvPath);

for (i = 0; i < lengthOf(filelist); i++) {
	
	open(directory + filelist[i]);
	
	run("Z Project...", "projection=[Max Intensity]");
	rename(filelist[i]);
	
	// 1536 rotation and cropping
	//run("Rotate... ", "angle=3.40 grid=1 interpolation=Bilinear");
	//makeRectangle(159, 205, 656, 630);
	//run("Crop");
	
	// 384 rotation and cropping
	run("Rotate... ", "angle=3.40 grid=1 interpolation=Bilinear");
	makeRectangle(294, 291, 2000, 2000);
	run("Crop");
		
	run("Options...", "iterations=1 count=1 black pad");
	run("Split Channels");
	
	
	// gel
	selectImage("C1-"+ filelist[i]);
	run("Auto Threshold", "method=Default white");
	run("Convert to Mask");
	
	run("Open");
	run("Close-");
	run("Fill Holes");
	
	run("Dilate");
	run("Dilate");
	
	run("Close-");
	
	run("Erode");
	run("Erode");
	run("Remove Outliers...", "radius=10 threshold=50 which=Bright");
	
	run("Find Edges");
	run("Options...", "iterations=5 count=1 black pad do=Dilate");
	
	// well
	run("Options...", "iterations=1 count=1 black pad");
	selectImage("C2-"+ filelist[i]);
	name=File.nameWithoutExtension;
	selectImage("C2-"+name+".nd2");

	run("Options...", "iterations=1 count=1 black pad");
	run("Gamma...", "value=0.50");
	run("Auto Threshold", "method=Triangle white");

	run("Erode");
	run("Close-");
	run("Fill Holes");
	run("Remove Outliers...", "radius=10 threshold=50 which=Bright");
	run("Dilate");
	
	
	run("Find Edges");
	run("Options...", "iterations=5 count=1 black pad do=Dilate");
	run("Options...", "iterations=1 count=1 black pad do=Nothing");

	
	imageCalculator("AND create", "C2-"+filelist[i],"C1-"+filelist[i]);
	selectImage("Result of C2-"+filelist[i]);
	rename("AND_Image_"+name);
	run("Options...", "iterations=1 count=1 black pad");
	run("Options...", "iterations=10 count=1 black pad do=Dilate");
	run("Set Measurements...", "mean min display redirect=None decimal=3");
	run("Measure");
	setLocation(1600,200);
	
	maxValue = getResult("Max", nResults()-1);

	if (maxValue == 255) {

		File.append(filelist[i] + "," + "Meniscus" + "\n", tempCsvPath);
		print("Well related to "+name+" w/ a meniscus detected");
		}
	else {
		File.append(filelist[i] + "," + "Good gel" + "\n", tempCsvPath);
		}

   
    run("Close All");

}

// Print message when processing is done
print("Processing done. Results saved to "+tempCsvPath);



