

graph TD
%% ==================== DOCUMENT INGESTION PHASE ====================
subgraph A[DOCUMENT INGESTION PHASE]
direction TB

A1[.txt Upload]
A2[.pdf Future]
A3[.docx Future]

A1 --> A4[Text Extraction<br>• UTF-8 decoding<br>• Cleanup<br>remove special chars]
A4 --> A5[Chunking<br>• Strategy: Sliding window<br>• Chunk size: 500 chars<br>• Overlap: 50 chars <br>• Reasoning: Balance context vs precision]
A5 --> A6[Embedding Generation<br>• Model: all-MiniLM-L6-v2<br>• Batch size: 32<br>• Output: 384-dim vectors]
A6 --> A7[Vector Storage<br>• FAISS IndexFlatL2<br>• In-memory for speed<br>• Persist to DB for recovery]

end

%% ==================== QUERY / RETRIEVAL PHASE ====================
subgraph B[QUERY / RETRIEVAL PHASE]
direction LR

B1[User Query]
B2[Embed Query<br>(same model)]
B3[FAISS Search<br>Top-K = 3]
B4[Rank Results<br>(by score)]
B5[Inject to LLM<br>(in prompt)]

B1 --> B2 --> B3 --> B4 --> B5
end

%% ==================== CONNECTIONS BETWEEN PHASES ====================
A7 --> B3

%% ==================== STYLING ====================
classDef phase fill:#2b2b2b,stroke:#777,stroke-width:1px,color:#fff,font-size:12px
classDef step fill:#3e3e3e,stroke:#999,stroke-width:1px,color:#fff,font-size:11px

class A,B phase
class A1,A2,A3,A4,A5,A6,A7,B1,B2,B3,B4,B5 step