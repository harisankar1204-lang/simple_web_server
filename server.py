from http.server import HTTPServer, SimpleHTTPRequestHandler

# Create a web server
server_address = ("localhost", 8000)
httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)

print("Web Server Started Successfully!")
print("Open http://localhost:8000 in your browser")

# Run the server
try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\nWeb server stopped.")
    httpd.server_close()
