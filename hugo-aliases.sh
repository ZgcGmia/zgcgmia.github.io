#!/bin/bash

# Hugo Aliases for ZGC AGI Website
# Source this file to add convenient aliases

# Alias for starting Hugo server on port 8000
alias hugo-dev='hugo server --port 8000 --bind 127.0.0.1'
alias hugo-local='hugo server --port 8000 --bind 127.0.0.1'
alias hugo-8000='hugo server --port 8000 --bind 127.0.0.1'

# Alias for external access
alias hugo-external='hugo server --port 8000 --bind 0.0.0.0 --baseURL https://fq-dev.int.hejiyan.com'

echo "Hugo aliases loaded:"
echo "  hugo-dev     - Start server on 127.0.0.1:8000"
echo "  hugo-local   - Start server on 127.0.0.1:8000"
echo "  hugo-8000    - Start server on 127.0.0.1:8000"
echo "  hugo-external- Start server for external access"
