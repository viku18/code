path=/Users/viku/Documents/TUD/DIC/final_code  					# path to new_files
alf_path=/Users/viku/Documents/TUD/ALF-llvm  					# path to alf
sweet_path=/Users/viku/Documents/TUD/sweet/build/cmakedir/src  # path to sweet


echo "Starting..."
echo "$PWD"

echo "Compiling the codes into ll files"
for x in $path/code_generator/new_files/*.c;
do
	clang3.4 -S -emit-llvm -o $x.ll $x
	rm $x
	rm $x.h
done 

echo "moving the ll files"
cd $path
mkdir ll_files
for x in $path/code_generator/new_files/*.ll;
do
	mv $x $path/ll_files/
#done

echo "Generating the alf files and using sweet for features extraction"
cd $alf_path
rm -r synthdata_alf
mkdir synthdata_alf
cd synthdata_alf
cp -r $path/ll_files/ $alf_path/synthdata_alf/
i=0
cd ../
for x in $alf_path/synthdata_alf/*.ll;
do
	export PATH=$(dirname $(find $(pwd) -wholename '*/bin/llc')):${PATH}
	llc -march=alf -o $x.alf $x
	rm $x
	echo "$x"
	cd $sweet_path
	./sweet -i=$x.alf,std_hll.alf -ae tc=st,op >> $x.txt
	rm $x.alf
	i=$((i+1))
done

echo "Generation of files done. Total file converted $i"
cd $path
rm -r features_files
mkdir features_files
cp -r $alf_path/synthdata_alf/ $path/features_files