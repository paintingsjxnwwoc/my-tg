import asyncio
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

async def handle_client(reader, writer):
    addr = writer.get_extra_info('peername')
    logging.info(f"Подключение от {addr}")
    
    try:
        # Читаем первые байты (TCP Handshake Telegram)
        # Клиент шлет 64 байта: 4 байта (нули) + 60 байт ключа/случайных данных
        data = await reader.read(64)
        
        if not data:
            logging.info(f"Клиент {addr} отключился без данных")
            return
            
        logging.info(f"Получено {len(data)} байт от {addr}")
        logging.info(f"Данные (hex): {data.hex()}")
        
        # Если это попытка подключения, отправляем отказ (чтобы клиент не ждал вечно)
        # В реальном MTProto здесь нужно отправить свой ключ (resPQ)
        writer.close()
        await writer.wait_closed()
        
    except Exception as e:
        logging.error(f"Ошибка с {addr}: {e}")
    finally:
        writer.close()

async def main():
    server = await asyncio.start_server(
        handle_client, '127.0.0.1', 5000
    )
    logging.info("Сервер запущен на 127.0.0.1:5000")
    async with server:
        await server.serve_forever()

if __name__ == '__main__':
    asyncio.run(main())
