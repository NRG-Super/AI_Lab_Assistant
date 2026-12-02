# Offline AI Lab Assistant

This prototype runs on a single Windows computer. It uses a small sentence encoder on the CPU to match student questions to short Markdown guides. The app displays excerpts and filenames. ComfyUI is the subject of the sample guides and runs independently.

## Set up on Windows

Extract the ZIP. Open the extracted `offline-ai-lab-assistant` folder in VS Code and open a PowerShell terminal there. Use Python 3.12 for this setup.

Run these commands while connected to the internet:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe download_model.py
```

The setup downloads the Python packages and saves the pretrained encoder in the project's `models` folder. Calling the virtual environment's Python directly means you can skip running an activation script.

## Run it offline

After setup, disconnect Wi-Fi and any other network connection. Start the app from the project folder:

```powershell
$env:HF_HUB_OFFLINE = "1"
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://127.0.0.1:8501 in the browser if it does not open automatically. To test that the assistant still works after a cold start, stop it with Ctrl+C and restart it while disconnected.

## Try three questions

| Question | Expected behavior |
| --- | --- |
| How can I make the same image again? | The seed guide should appear among the matches. |
| Why does my workflow say the checkpoint is missing? | The missing checkpoint guide should appear among the matches. |
| What is the cafeteria serving today? | The app should report that it found no close match. |

The similarity cutoff in `app.py` is a starting value. Similarity scores measure how close the question and guide embeddings are. Test the cutoff on your own questions, including questions with no answer in the guides.

## Add your lab material

Put short UTF-8 Markdown files in `guides`, with one subject per file. Use a clear heading and a short excerpt. The starter encoder truncates long inputs, so split longer procedures across files. On the next interaction the app picks up edits and recomputes guide embeddings if the text changed. Confirm the sample instructions against the lab's installed ComfyUI workflow before using them in a demo.

Once guide retrieval is reliable, a later version can pass the retrieved excerpts to a local language model and ask it to answer with citations to the guides. This is retrieval-augmented generation (RAG).

## How to run the code
python -m streamlit run app.py


## References

- [Sentence Transformers semantic search](https://sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)
- [MiniLM model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- [ComfyUI KSampler documentation](https://docs.comfy.org/built-in-nodes/KSampler)

