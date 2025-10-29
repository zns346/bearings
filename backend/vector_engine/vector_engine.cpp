#include <faiss/IndexFlat.h>
#include <vector>

extern "C" {

struct FaissIndex {
    faiss::IndexFlatIP* index;
};

FaissIndex* create_index(int dim) {
    FaissIndex* fi = new FaissIndex;
    fi->index = new faiss::IndexFlatIP(dim);
    return fi;
}

void add_vectors(FaissIndex* fi, float* vectors, size_t n, int dim) {
    fi->index->add(n, vectors);
}

void search_vectors(FaissIndex* fi, float* query, size_t n, int dim, float* distances, long* indices, size_t k) {
    fi->index->search(n, query, k, distances, indices);
}

void free_index(FaissIndex* fi) {
    delete fi->index;
    delete fi;
}

}
