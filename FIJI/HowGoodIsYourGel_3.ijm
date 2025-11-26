//setBatchMode(true);

directory = getDirectory("Choose the directory where there are the remaining gels"); // choose the folder with good gels

run("Options...", "iterations=1 count=1 black pad");
filelist = getFileList(directory);

// Temporary CSV file path
tempCsvPath = directory + "Planar&ConcaveHydrogels.csv";
// Create or clear the temporary CSV file
File.saveString("Filename,Overlapping\n", tempCsvPath);

for (i = 0; i < lengthOf(filelist); i++) {
	
	open(directory + filelist[i]);
	rename(filelist[i]);
	setLocation(579,155);
	
	run("Z Project...", "projection=[Max Intensity]");
	rename(filelist[i]);
	run("Split Channels");
	setLocation(579,155);
	selectImage("C2-"+filelist[i]);
	setLocation(579,155);
	close();
	
	//hydrogel
	selectImage("C1-"+filelist[i]);
	setLocation(579,155);
	resetMinAndMax();
	run("Gamma...", "value=2");
	run("Auto Threshold", "method=Default white");
	setOption("BlackBackground", true);
	run("Convert to Mask");
	run("Erode");
	run("Close-");
	run("Set Measurements...", "mean min display redirect=None decimal=3");
	run("Analyze Particles...", "size=5000-Infinity show=Nothing display include composite slice");
	setLocation(1800,155);


	meanValue = getResult("Mean", nResults()-1);
	
	meanValue = getResult("Mean", nResults()-1);

	if (meanValue >= 250) {

		File.append(filelist[i] + "," + "Planar" + "\n", tempCsvPath);
		}
	else {
		File.append(filelist[i] + "," + "Concave" + "\n", tempCsvPath);
		}
		
	run("Close All");
	
}

