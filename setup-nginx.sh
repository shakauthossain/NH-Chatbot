#!/bin/bash
# Nginx Setup Script for NH Chatbot

set -e

echo "🚀 NH Chatbot - Nginx Setup"
echo "=============================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored messages
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Create nginx logs directory
create_log_dirs() {
    print_info "Creating nginx log directories..."
    mkdir -p nginx/logs
    chmod 755 nginx/logs
    print_success "Log directories created"
}

# Setup for Docker deployment
setup_docker() {
    print_info "Setting up Docker deployment..."
    
    # Check if Docker is installed
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi
    
    # Check if Docker Compose is installed
    if ! command -v docker compose &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
    
    print_success "Docker and Docker Compose are installed"
    
    # Ask for deployment type
    echo ""
    echo "Select deployment type:"
    echo "1) Production (with SSL - requires certificates)"
    echo "2) Local Development (without SSL)"
    read -p "Enter choice [1-2]: " choice
    
    case $choice in
        1)
            setup_production
            ;;
        2)
            setup_local
            ;;
        *)
            print_error "Invalid choice"
            exit 1
            ;;
    esac
}

# Setup production with SSL
setup_production() {
    print_info "Setting up production environment with SSL..."
    
    # Check if SSL certificates exist
    if [ ! -d "/etc/letsencrypt/live/nhchatbot.hellonotionhive.com" ]; then
        print_error "SSL certificates not found at /etc/letsencrypt/live/nhchatbot.hellonotionhive.com"
        print_info "Please run: sudo certbot certonly --nginx -d nhchatbot.hellonotionhive.com"
        exit 1
    fi
    
    print_success "SSL certificates found"
    
    # Create log directories
    create_log_dirs
    
    # Build and start services
    print_info "Building and starting services..."
    sudo docker compose -f docker-compose.nginx.yaml up -d --build
    
    print_success "Services started!"
    echo ""
    echo "📊 Service Status:"
    sudo docker ps --filter name=nh-chatbot
    echo ""
    echo "🌐 Your API is now available at:"
    echo "   https://nhchatbot.hellonotionhive.com"
    echo ""
    echo "📝 Check logs:"
    echo "   docker logs nh-chatbot -f"
    echo "   docker logs nh-chatbot-nginx -f"
}

# Setup local development
setup_local() {
    print_info "Setting up local development environment..."
    
    # Create log directories
    create_log_dirs
    
    # Build and start services
    print_info "Building and starting services..."
    docker compose -f docker-compose.local.yaml up -d --build
    
    print_success "Services started!"
    echo ""
    echo "📊 Service Status:"
    docker ps --filter name=nh-chatbot
    echo ""
    echo "🌐 Your API is now available at:"
    echo "   http://localhost:8080"
    echo "   http://localhost:8080/docs (API Documentation)"
    echo ""
    echo "📝 Check logs:"
    echo "   docker logs nh-chatbot -f"
    echo "   docker logs nh-chatbot-nginx -f"
}

# Setup for standalone server (existing nginx)
setup_standalone() {
    print_info "Setting up standalone server deployment..."
    
    # Check if nginx is installed
    if ! command -v nginx &> /dev/null; then
        print_error "Nginx is not installed on this server."
        print_info "Install with: sudo apt install nginx"
        exit 1
    fi
    
    print_success "Nginx is installed"
    
    # Copy config file
    print_info "Copying nginx configuration..."
    sudo cp nginx/standalone-server.conf /etc/nginx/sites-available/nhchatbot
    
    # Create symlink if it doesn't exist
    if [ ! -L "/etc/nginx/sites-enabled/nhchatbot" ]; then
        sudo ln -s /etc/nginx/sites-available/nhchatbot /etc/nginx/sites-enabled/
        print_success "Nginx configuration linked"
    else
        print_info "Nginx configuration already linked"
    fi
    
    # Test nginx configuration
    print_info "Testing nginx configuration..."
    if sudo nginx -t; then
        print_success "Nginx configuration is valid"
        
        # Reload nginx
        print_info "Reloading nginx..."
        sudo systemctl reload nginx
        print_success "Nginx reloaded"
        
        # Start only the FastAPI container
        print_info "Starting FastAPI container..."
        docker compose up -d --build
        
        print_success "Setup complete!"
        echo ""
        echo "🌐 Your API is now available at:"
        echo "   https://nhchatbot.hellonotionhive.com"
    else
        print_error "Nginx configuration test failed. Please check the configuration."
        exit 1
    fi
}

# Main menu
echo "Choose setup method:"
echo "1) Docker with Nginx (Recommended)"
echo "2) Standalone Server (Use existing nginx)"
echo "3) Exit"
read -p "Enter choice [1-3]: " setup_choice

case $setup_choice in
    1)
        setup_docker
        ;;
    2)
        setup_standalone
        ;;
    3)
        echo "Exiting..."
        exit 0
        ;;
    *)
        print_error "Invalid choice"
        exit 1
        ;;
esac
