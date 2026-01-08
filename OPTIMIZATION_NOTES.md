# Docker Image Optimization

## Removed Heavy Dependencies

### ❌ Removed (Unused & Heavy):
1. **chromadb==1.0.9** (~500MB with dependencies)
   - Not used in code (using TF-IDF instead)
   
2. **langchain==0.3.25** (~100MB)
   - Not used in current implementation
   
3. **langchain-community==0.3.24** (~50MB)
   - Not used in current implementation
   
4. **langchain_huggingface==0.3.0** (~30MB)
   - Not used in current implementation
   
5. **sentence-transformers==4.1.0** (~2GB with PyTorch!)
   - MASSIVE package, not used
   - Pulls in PyTorch, transformers, etc.

### ✅ Added (Needed):
1. **scikit-learn==1.5.2** (~30MB)
   - Actually used for TF-IDF vector search
   
2. **google-api-python-client==2.149.0**
   - Needed for Google Calendar API
   
3. **pytz==2024.2**
   - Needed for timezone handling
   
4. **requests==2.32.3**
   - Needed for Telegram API calls

## Estimated Size Reduction

**Before:** ~3.5GB+ (with PyTorch, transformers, etc.)
**After:** ~500-700MB

**Reduction:** ~75-80% smaller image!

## Additional Optimizations

1. Added `PIP_NO_CACHE_DIR=1` to prevent pip cache
2. Added `--no-cache-dir` flag to pip install
3. Removed Hugging Face cache directory (not needed)
4. Combined RUN commands to reduce layers
5. Cleaned up apt cache properly

## Build the Optimized Image

```bash
# Remove old images
docker rmi nh-chatbot:latest

# Build new optimized image
docker compose build --no-cache

# Check new size
docker images | grep nh-chatbot
```

## Verify Everything Works

```bash
# Start container
docker compose up -d

# Check logs
docker compose logs -f

# Test endpoints
curl http://localhost:8002/
curl -X POST http://localhost:8002/ask \
  -H "Content-Type: application/json" \
  -d '{"query": "What services do you offer?", "user_id": "test123"}'
```
