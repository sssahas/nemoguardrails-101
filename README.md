## Concept

This repo shows basic usage of nemoguardrails.

- Checks for input and output flows.

- Checks for facts and hallucination on the output flow.

## Activate venv

source venv/bin/activate

## Clean & force source build with your GCC

pip uninstall -y annoy
pip cache purge

export CC=gcc
export CXX=g++
export LDFLAGS="-Wl,-rpath,/lib64"

pip install --no-binary=annoy --no-cache-dir --no-build-isolation --force-reinstall annoy -v

## Setup Open AI API Key

```sh
export OPEN_API_KEY=...
```

## Install dependencies

```sh
pip install -r requirements.txt
```

## Download spacy model for semantic matching

```sh
python -m spacy download en_core_web_lg
```

## Clean cache, if needed

```sh
find . -name "*.pyc" -delete && find . -type d -name "__pycache__" -exec rm -r {} +
```

## Run the program

Test prompts are read from test_prompts.yaml

```sh
python precheck.py
```
