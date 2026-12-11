### What is all-MiniLM-L6-v2 and how does it work?

***all-MiniLM-L6-v2*** is a pretrained model that turns text into a list of
384 numbers called an embedding. Text with similar meanings tends to
have similar embeddings, even when it uses different words.

The Offline AI Lab Assistant compares the embedding of your question
with the embeddings of its guides and shows the closest matches.
For example, “Who can help me in the lab?” can find a guide titled
“Contact an AI Lab assistant.”

[Read the model card on Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)