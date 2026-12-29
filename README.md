# SlopScope

SlopScope labels an uploaded image as **Real** or **AI**.

Live demo: https://huggingface.co/spaces/poStMatrix/SlopScope

## Run the app

You need Python 3.10 or newer.

1. Clone the repository and open the project folder.

```bash
git clone https://github.com/reshampr/SlopScope.git
cd SlopScope
```

2. Create a virtual environment and install the dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with:

```bash
.venv\Scripts\activate
```

3. Start the app from the project folder, so it can find the `model/` directory.

```bash
python app.py
```

4. Open the local URL printed in the terminal. It is usually:

```text
http://127.0.0.1:7860
```

5. Upload an image. The page shows **Real** or **AI**, plus a score for each label.

Stop the app with `Ctrl+C`.

## If the model does not load

Run the command from the folder that contains `app.py` and `model/`. The first start can take a minute while the model loads.
