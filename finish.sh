#!/bin/sh

cd src/everybody-codes-2024/

for day in $(seq -w 01 10); do
    echo ""
    echo $day
    
    python -m solutions.quest${day}.tests --verbose

    if [ $? -ne 0 ]; then
        echo "Tests failed. Exiting finish.sh."
        exit 1
    fi
done

cd ../../

echo "###########################"
echo "All tests passed."
echo "###########################"

./build-viewer

echo "###########################"
echo "Viewers generated."
echo "###########################"

./ruff.sh

./black.sh

# echo "###########################"
# echo "Python - requirements.txt"
# echo "###########################"

# uv pip freeze > requirements.txt

# git add --all . 

# git commit -S -m 'feat!: EC 2024 completed.'

# git push -u origin HEAD

# echo "###########################"
# echo "Final version generated."
# echo "###########################"