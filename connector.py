import asyncio
import websockets
import json

async def monitor_hormuz():

    # url provided by aisstream.io documentation
    url = "wss://stream.aisstream.io/v0/stream"

    subscription_message = {
        # Enter your API Key
        #Bounding box for Hormuz Strait
        "APIKey": "Enter_Your_API_Key_Here",
        "BoundingBoxes": [[[25.5, 54.9], [27.18, 57.5]]]
    }

    while True:  
        try:
            print("Connecting to aisstream.io...")
            # TCP connection
            async with websockets.connect( url, max_size = 10 * 1024 * 1024) as websocket:

                await websocket.send(json.dumps(subscription_message))
                print("Message sent, waiting for data...")

                async for raw_message in websocket:
                    try:
                        if isinstance(raw_message, bytes):
                            raw_message = raw_message.decode('utf-8')

                        data = json.loads(raw_message)
                        msg_type = data.get('MessageType', 'Unknown')
                        mmsi = data.get('MetaData', {}).get('MMSI', 'N/A')
                        print(f"[{msg_type}] MMSI: {mmsi}")

                        yield data

                    except Exception as e:
                        print(f"[ERROR]: {e}")

        except Exception as e:
            print(f"[ERROR]: {e}. Waiting 10s...")
            await asyncio.sleep(10)