import json as jsonlib
import copy

with open("quincasBorba.txt", "r", encoding="utf-8") as f:
    TEXT = f.read()

chapters = TEXT.split("")


def ChapterToChunk(json):
    it = 1
    temp_chunk = ""
    chunks = []
    phrases =json["text"].split(".")
    for phrase in phrases:
        if len(temp_chunk  + phrase) <= 800:
            temp_chunk += phrase + "."
        else:
            json["text"] = temp_chunk
            json["metadata"]["order"] = it
            chunks.append(copy.deepcopy(json))
            it += 1
            temp_chunk = phrase + "."
    json["text"] = temp_chunk
    json["metadata"]["order"] = it
    if len(temp_chunk)>0:
        chunks.append(copy.deepcopy(json))
    temp_chunk = ""
    for j in chunks:
        with open("chunks.json", "a", encoding="utf-8") as f:
            f.write(jsonlib.dumps(j, ensure_ascii=False) + "\n")
    print(f"Chunks do capitulo {json["metadata"]["chapter"]} salvos com sucesso! Total de chunks: {len(chunks)}")

it = 0
chapterss= []
for i in chapters:
    json = {
        "text": chapters[it],
        "metadata": {
        "book": "Quincas Borba",
        "chapter": it,
        "order":1
        }
    }
    chapterss.append(json)
    ChapterToChunk(json)
    it += 1
            

        