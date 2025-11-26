def socket_app(socket_manager):
    @socket_manager.on("connect")
    async def connect(sid, environ):
        print(f"Client connected: {sid}")

    @socket_manager.on("disconnect")
    async def disconnect(sid):
        print(f"Client disconnected: {sid}")

    @socket_manager.on("user_created")
    async def user_created(sid, data):
        print("User created:", data)
        await socket_manager.emit("user_created_response", data)
