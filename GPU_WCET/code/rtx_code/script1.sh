path=/Users/viku/Documents/GPU_WCET/code/rtx_code/Samples	# change path to folder which containd these files
#echo "$(pwd)"
cd $path
#echo "$(pwd)"
c=0
for folder in */; do
	#echo "Processing $folder"
	cd $path/$folder
    for x in */; do
    	#echo "printing $x in $folder"
    	var=$x
    	echo $var | awk '{ print substr( $0, 1, length($0)-1 ) }'
    	cd $path/$folder/$x
    	#echo "$PWD"
    	#search_dir = "$path/$folder/$x"
    	#echo "$search_dir"
    	for y in $path/$folder/$x/*; do
    		#echo "$y"
    	done
    	#./$x
    done
done
