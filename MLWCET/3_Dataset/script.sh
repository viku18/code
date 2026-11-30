file_path=/Users/viku/Documents/TUD/DIC/final_code

echo "Starting"
echo "Header of columns extracted...."
cd $file_path
echo "$PWD"
rm data.txt
touch data.txt
python Tu_script.py "$file_path/"

echo "Data-set are being generated...."
cd $file_path
python script2.py "$file_path/"
echo "Done!"