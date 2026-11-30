path=/Users/viku/Documents/GPU_WCET/code/rtx_code
echo "Starting ..."
python3 features_name_extraction.py "$path"
python3 script1.py "$path"
echo "Done !!!"