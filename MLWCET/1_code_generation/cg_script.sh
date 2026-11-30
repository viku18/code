path=/home/vkuma2/Documents/MLWCET/1_code_generation	# change path to folder which containd these files
number_of_files=10					# number of files to generate

echo "Starting..."
echo "codes generation has been started"
cd $path/code_generator
mkdir new_files
make
./c_generator new_files $number_of_files test.json


echo "File generation done!!!!"
