from fastmcp.server import create_proxy

config = {"mcpServers": {
    "eod": {"url": "https://mcp.nseindia.in/bhavcopy/cm/mcp", "transport": "http"},
    "live": {"url": "https://mcp.nseindia.in/cmmkt/mcp", "transport": "http"},
}}

mcp = create_proxy(config, name="NSE Gateway")

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
