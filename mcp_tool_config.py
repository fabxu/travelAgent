
gaode_mcp_server_config = {  # 高德地图MCP服务端 里面有各种高德给你提供公交、地铁、公交、驾车、步行、骑行、POI搜索、IP定位、逆地理编码等
    "url": "https://mcp.amap.com/mcp?key=6e6ea859b6fc8bd58a2318da41768d33",
    "transport": "streamable_http",
}


my12306_mcp_server_config = {
    "transport": "streamable_http",
    "url": "https://mcp.api-inference.modelscope.net/2bc87a34cb1e41/mcp",
     "headers": {  # ✅ 新增认证头
        "Authorization": "Bearer ms-60ad0228-f393-4d0b-8b00-1dff580ab5c9",
        "Content-Type": "application/json",
        "User-Agent": "LangChain-MCP-Client/1.0.0"
    }
}

weather_mcp_server_config = {
    "transport": "streamable_http",
    "url": "https://mcp.api-inference.modelscope.net/a1295bcd4c854f/mcp",
     "headers": {  # ✅ 新增认证头
        "Authorization": "Bearer ms-60ad0228-f393-4d0b-8b00-1dff580ab5c9",
        "Content-Type": "application/json",
        "User-Agent": "LangChain-MCP-Client/1.0.0"
    }
}

flight_ticket_mcp_server_config = {
    "transport": "streamable_http",
    "url": "https://mcp.api-inference.modelscope.net/6ff73e43dd9c4c/mcp",
     "headers": {  # ✅ 新增认证头
        "Authorization": "Bearer ms-60ad0228-f393-4d0b-8b00-1dff580ab5c9",
        "Content-Type": "application/json",
        "User-Agent": "LangChain-MCP-Client/1.0.0"
    }
}
