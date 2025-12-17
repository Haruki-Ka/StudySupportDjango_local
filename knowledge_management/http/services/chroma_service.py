import logging
import os
from typing import List, Optional, TypedDict, cast

import chromadb
from langchain_community.embeddings import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter


class ChromaMetadata(TypedDict, total=False):
    post_id: str
    title: str
    tags: Optional[str]


class ChromaDoc(TypedDict):
    id: str
    document: str
    metadata: ChromaMetadata
    distance: Optional[float]


class ChromaService:
    def __init__(
        self,
        host: str | None = None,
        port: int | None = None,
        collection_name: str = "knowledge_posts",
        chunk_size: int = 500,
        chunk_overlap: int = 50,
    ):
        self.host = host or os.getenv("CHROMA_HOST", "localhost")
        self.port = int(port or os.getenv("CHROMA_PORT", "8001"))
        self.collection_name = collection_name
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self._client = None
        self._logger = logging.getLogger(__name__)
        self._embeddings = OpenAIEmbeddings()

    def _client_or_connect(self):
        if self._client is None:
            self._client = chromadb.HttpClient(host=self.host, port=self.port)
        return self._client

    def _collection(self):
        client = self._client_or_connect()
        return client.get_or_create_collection(self.collection_name)

    def _chunk_content(self, content: str) -> List[str]:
        if not content:
            return []

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=["\n\n", "\n", " ", ""],
        )
        raw_chunks = splitter.split_text(content)
        return [c.strip() for c in raw_chunks if c and c.strip()]

    def upsert_post_chunks(self, post):
        """
        Postの本文をチャンク分割してChromaDBへ保存する。
        """
        chunks = self._chunk_content(post.content)
        if not chunks:
            logging.info(f"No content chunks to upsert for post ID {post.id}")
            return

        collection = self._collection()
        ids = [f"{post.id}-{idx}" for idx, _ in enumerate(chunks)]
        metadatas: List[ChromaMetadata] = [
            {
                "post_id": str(post.id),
                "title": post.title or "",
                "tags": post.tags,
            }
            for _ in chunks
        ]

        try:
            embeddings = self._embeddings.embed_documents(chunks)
            collection.upsert(
                documents=chunks,
                ids=ids,
                metadatas=metadatas,
                embeddings=embeddings,
            )
        except Exception:
            self._logger.exception("Failed to upsert chunks to ChromaDB")
            raise

    def delete_post_by_id(self, post_id: str):
        """
        指定した post_id（文字列）に紐づくドキュメントを ChromaDB から削除する。
        """
        if not post_id:
            raise ValueError("post_id is required")

        collection = self._collection()

        try:
            resp = collection.delete(where={"post_id": str(post_id)})
            self._logger.info(getattr(resp, "deleted_count", 0) or 0)

        except Exception:
            self._logger.exception(
                "Failed to delete Chroma documents for post_id=%s", post_id
            )
            raise

    def search(
        self,
        query_text: str,
        top_k: int = 5,
        distance_threshold: Optional[float] = None,
    ) -> List[ChromaDoc]:
        """
        Chroma に対してクエリを実行し、検索上位 top_k 件を返す。
        distance_threshold を指定すると閾値より大きい距離の結果を除外します（距離は小さいほど類似）。
        """
        try:
            collection = self._collection()
            q_emb = self._embeddings.embed_query(query_text)
            res = collection.query(
                query_embeddings=[q_emb],
                query_texts=[query_text],
                n_results=top_k,
                include=["documents", "metadatas", "distances"],
            )

            logging.info("RAG search:\n%s", res)

            ids = res.get("ids", [[]])[0] if isinstance(res.get("ids"), list) else []
            docs = (
                res.get("documents", [[]])[0]
                if isinstance(res.get("documents"), list)
                else []
            )
            metas = (
                res.get("metadatas", [[]])[0]
                if isinstance(res.get("metadatas"), list)
                else []
            )
            dists = (
                res.get("distances", [[]])[0]
                if isinstance(res.get("distances"), list)
                else []
            )

            results: List[ChromaDoc] = []
            for idx in range(len(ids)):
                metadata = (
                    cast(ChromaMetadata, metas[idx])
                    if idx < len(metas)
                    else ChromaMetadata(post_id="", title="", tags=None)
                )
                results.append(
                    ChromaDoc(
                        id=str(ids[idx]),
                        document=docs[idx] if idx < len(docs) else "",
                        metadata=metadata,
                        distance=float(dists[idx]) if idx < len(dists) else None,
                    )
                )

            results_sorted = sorted(
                results,
                key=lambda r: (
                    r.get("distance") is None,
                    (
                        r.get("distance")
                        if r.get("distance") is not None
                        else float("inf")
                    ),
                ),
            )

            if distance_threshold is not None:
                results_filtered = [
                    r
                    for r in results_sorted
                    if r.get("distance") is not None
                    and r["distance"] <= float(distance_threshold)
                ]
            else:
                results_filtered = results_sorted

            return results_filtered[:top_k]
        except Exception:
            self._logger.exception("Chroma query failed")
            return []
