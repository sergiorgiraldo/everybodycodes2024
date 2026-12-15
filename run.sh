#!/bin/bash

QUEST=$(date +%d)   # Default is current day with leading zero
ACTION="t"        # Default action is tests

while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            echo "./run.sh [quest] [s|t]"
            echo "day: which quest of EC"
            echo "s: execute solution"
            echo "t: execute tests"
            exit 0
            ;;
        -d|--day)
            QUEST="$2"
            shift 2
            ;;
        -a|--action)
            ACTION="$2"
            shift 2
            ;;
        *)
            if [[ -z "${FIRST_ARG:-}" ]]; then
                FIRST_ARG="$1"
            elif [[ -z "${SECOND_ARG:-}" ]]; then
                SECOND_ARG="$1"
            fi
            shift
            ;;
    esac
done

QUEST="${FIRST_ARG:-$QUEST}"
ACTION="${SECOND_ARG:-$ACTION}"

if [[ "$QUEST" =~ ^[0-9]$ ]]; then
    QUEST="0${QUEST}"
fi

ACTION=$(echo "$ACTION" | tr '[:upper:]' '[:lower:]')

FOLDER="src/everybody-codes-2024"

if [ ! -d "$FOLDER" ]; then
    echo "Error: Folder '$FOLDER' does not exist"
    exit 1
fi

if [ -f ".venv/bin/activate" ]; then
    source .venv/bin/activate
else
    echo "Error: Virtual environment not found at '.venv/bin/activate'"
    exit 1
fi

cd "$FOLDER" || exit 1

case $ACTION in
    t|test|tests)
        echo "Running tests for quest ${QUEST}..."
        python -m solutions.quest${QUEST}.tests --verbose
        ;;
    s|solution|sol)
        echo "Running solution for quest ${QUEST}..."
        python -m solutions.quest${QUEST}.solution
        ;;
    *)
        echo "Error: Invalid action '$ACTION'. Use 't' for tests or 's' for solution"
        deactivate
        exit 1
        ;;
esac

EXIT_CODE=$?

deactivate

cd - > /dev/null

exit $EXIT_CODE
