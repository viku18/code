path=/Users/viku/Documents/GPU_WCET/code/cuda-samples-master/Samples/	# change path to folder which containd these files
#echo "$(pwd)"
cd $path
#echo "$(pwd)"
c=0
for folder in */; do
    #echo "Processing $folder"
    # insert commands here to process the contents of $folder
    cd $path/$folder
    for x in */; do
    	echo "printing $x in $folder"
    	#$c=$(c+1)
    	#echo $c
    	cd $path/$folder/$x
    	make SMS="86"
    	#for y in $x*; do
    		#echo $y
    	#done
    done
done