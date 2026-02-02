#!/bin/bash
# Verification script for restructured backend

echo "🔍 NH Chatbot Backend Verification"
echo "===================================="
echo ""

# Check directory structure
echo "📁 Checking directory structure..."
if [ -d "app" ] && [ -d "app/api" ] && [ -d "app/services" ] && [ -d "app/models" ]; then
    echo "✅ Directory structure created"
else
    echo "❌ Directory structure incomplete"
    exit 1
fi

# Check main files exist
echo ""
echo "📄 Checking main files..."
files=(
    "app/main.py"
    "app/core/config.py"
    "app/core/constants.py"
    "app/api/v1/endpoints.py"
    "app/services/ai_service.py"
    "app/services/faq_service.py"
    "app/db/vector_store.py"
    "app/utils/intent_detector.py"
)

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file missing"
        exit 1
    fi
done

# Check data files
echo ""
echo "📊 Checking data files..."
if [ -f "app/data/faqs.csv" ] && [ -f "app/data/services_faq.csv" ]; then
    echo "✅ Data files copied"
else
    echo "❌ Data files missing"
    exit 1
fi

# Check configuration files
echo ""
echo "⚙️  Checking configuration files..."
if [ -f ".env.example" ] && [ -f "README.md" ] && [ -f "MIGRATION_GUIDE.md" ]; then
    echo "✅ Documentation files created"
else
    echo "❌ Documentation files missing"
    exit 1
fi

# Syntax check
echo ""
echo "🔧 Running syntax checks..."
if python -m py_compile app/main.py 2>/dev/null; then
    echo "✅ app/main.py syntax valid"
else
    echo "❌ app/main.py syntax error"
    exit 1
fi

echo ""
echo "✨ All verification checks passed!"
echo ""
echo "📝 Next steps:"
echo "1. Install dependencies: pip install -r requirements.txt"
echo "2. Run locally: uvicorn app.main:app --reload"
echo "3. Or use Docker: docker compose up -d"
echo ""
echo "📚 Documentation:"
echo "- README.md - Project overview and setup"
echo "- MIGRATION_GUIDE.md - Migration instructions"
echo ""
