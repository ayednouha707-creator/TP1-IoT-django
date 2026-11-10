import json
from channels.generic.websocket import AsyncWebsocketConsumer

GROUP_NAME = 'sensor_temperature'


class DashboardConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        print('connect....')
        self.room_group_name = GROUP_NAME
        # Join room group
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def receive(self, text_data=None, bytes_data=None):
        # le navigateur n'envoie rien dans ce TP
        pass

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    # Receive message from group
    async def sensor_temperature(self, event):
        message = event["message"]
        try:
            data = json.loads(message["payload"])
        except (ValueError, TypeError):
            return
        # format attendu par l'app Flutter : {"valeur": ..., "date_prise": ...}
        await self.send(text_data=json.dumps({
            "valeur": data.get("valeur", data.get("value")),
            "date_prise": data.get("date_prise"),
            "message": message["payload"],   # pour la page web dashboard.html
        }))