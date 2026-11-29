Transcripts: in-memory buffer, one PUT per flush per UTC day (batch jsonl object transcripts/DATE/<hhmmss>-<id>.jsonl), not per conversation (each /chat is its own session, so per-conversation would be per-turn).
Flush: TRANSCRIPT_FLUSH_S=60 timer (lazy, only while buffered), lifespan stop (before snapshot.stop), early at TRANSCRIPT_BUFFER_MAX=500 / _BYTES=4MB.
Failure: stays buffered, retried; budget spent -> spill to file at once; cap hit while down -> spill; shutdown with R2 down -> spill. Loss window on hard crash: <=60 s.
Files: server/transcripts.py, server/env.defaults (TRANSCRIPT_BACKEND=auto, TRANSCRIPT_FLUSH_S), server/main.py lifespan (+1 line before snapshot.stop), tests/test_transcripts.py.
