import dotenv
from sentence_transformers import SentenceTransformer, util

dotenv.load_dotenv()

embedding_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def find_closest(query, sentences):
    embedding_query = embedding_model.encode(query)
    embedding_sentences = embedding_model.encode(sentences)

    closest_index = 0
    closest_score = -1

    for index, vector in enumerate(embedding_sentences):
        similarity = util.cos_sim(vector, embedding_query).item()
        if similarity > closest_score:
            closest_score = similarity
            closest_index = index

    print(embedding_sentences)
    print(embedding_query)
    print(similarity)

    return sentences[closest_index]


def main():
    sentences = [
        "This is happy person",
        "This is a happy dog",
        "This is  very happy person",
        "Today is a sunny day",
    ]

    # embeddings = embedding_model.encode(sentences)
    # print(embeddings.shape)

    query = "I am feeling great today"
    closest_sentence = find_closest(query, sentences)
    print(closest_sentence)


if __name__ == "__main__":
    main()
