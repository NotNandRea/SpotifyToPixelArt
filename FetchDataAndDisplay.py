import time
import requests
import os
import board
import neopixel
import base64

from PIL import Image
from PIL import ImageEnhance

np= neopixel.NeoPixel(board.D18, 256)

class SpotifyAPI(object):

    def __init__(self):
        self.scope= "user-read-playback-state"
        self.auth_token = None
        self.access_token = None
        self.refresh_token = None

        self.base_url="https://accounts.spotify.com"
        self.client_id = os.getenv("SPOTIFY_CLIENT_ID")
        self.client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
        self.redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI")

        self.requested_time = None
        self.when_expires = None

        self.current_track = None

        self.song_saved_time = time.time()

        self.color_list= []

        self.refreshed = False

    def get_authorization_token(self):
        endpoint=self.base_url+"/authorize"
        payload_url = f"{endpoint}?client_id={self.client_id}&response_type=code&redirect_uri={self.redirect_uri}&scope={self.scope}"
        print(payload_url)
        while True:
            try:
                requests.get(url=payload_url)
                break
            except:
                print("error in get authorization token", time.strftime("%H:%M:%S", time.localtime()))
                pass

        self.cut_authorization_token()

    def cut_authorization_token(self):
        self.auth_token = input("inserisci l'url che hai appena ottenuto ")
        self.auth_token = str(self.auth_token.split("=").pop(1))

    def request_access_token(self):
        self.get_authorization_token()
        payload = {
            'grant_type': 'authorization_code',
            'code': self.auth_token,
            'redirect_uri': self.redirect_uri,
        }

        endpoint=self.base_url+"/api/token"
        while True:
            try:
                self.access_token = (requests.post(endpoint, auth=(self.client_id, self.client_secret), data=payload)).json()
                break
            except:
                print("error in request access token", time.strftime("%H:%M:%S", time.localtime()))
                pass
        self.refresh_token = self.access_token['refresh_token']
        print(self.access_token)

        self.requested_time = time.time()
        print(self.requested_time)

        self.when_expires = self.requested_time + self.access_token['expires_in']
        print(self.when_expires)

    def check_token(self):
        if self.access_token == None or self.when_expires == None or self.when_expires == None:

            self.request_access_token()
            self.refreshed = False

        elif self.when_expires <= time.time():

            if time.time() >= self.when_expires:
                self.refresh_access_token()
                self.refreshed = True

    def refresh_access_token(self):
        form = {
            'grant_type': 'refresh_token',
            'refresh_token': self.refresh_token,
        }

        endpoint=self.base_url+"/api/token"

        client_creds = f"{self.client_id}:{self.client_secret}"
        client_creds_b64 = base64.b64encode(client_creds.encode())

        headers = {
            "Authorization": f"Basic {client_creds_b64.decode()}"
        }

        while True:
            try:
                self.access_token = (requests.post(endpoint, data=form, headers=headers)).json()
                break
            except:
                print("error in refresh access token", time.strftime("%H:%M:%S", time.localtime()))
                pass
        print(self.access_token)

        self.requested_time = time.time()
        print(self.requested_time)

        self.when_expires = self.requested_time + self.access_token['expires_in']
        print(self.when_expires)

        self.access_token = self.access_token['access_token']

    def get_current_track(self):
        time.sleep(3)
        while True:
            self.check_token()
            endpoint = "https://api.spotify.com/v1/me/player"

            if self.refreshed == False:
                access_token = self.access_token['access_token']
            else:
                access_token = self.access_token

            headers = {
                "Authorization": f"Bearer {access_token}"
            }

            while True:
                try:
                    response = requests.get(url=endpoint, headers=headers)
                    break
                except:
                    print("error in get current track", time.strftime("%H:%M:%S", time.localtime()))
                    pass

            if response.status_code == 200:
                response_json = response.json()
                if response_json['item'] == None:
                    self.current_track = None
                    self.delete_image_if_exists()
                    print("non stai ascoltando alcuna canzone", time.strftime("%H:%M:%S", time.localtime()))

                elif self.current_track == None or self.current_track != response_json['item']['album']['images'][0]['url']:
                    self.current_track = response_json['item']['album']['images'][0]['url']
                    print(self.current_track)
                    self.song_saved_time = time.time()

                    self.download_image()

                    for i in range (len(self.color_list)):
                        np[i] = self.color_list[i]
                        np.brightness = 0.06
                    np.show()


            if response.status_code == 204:
                print("No song is currently playing", time.strftime("%H:%M:%S", time.localtime()))
                self.current_track = None

                for i in range(256):
                    np[i] = (0,0,0)
                np.show()

                self.delete_image_if_exists()

    def download_image(self):
        while True:
            try:
                response = requests.get(self.current_track)
                break
            except:
                print("error in download image", time.strftime("%H:%M:%S", time.localtime()))
                pass
        filename = "song.jpg"
        with open(filename, 'wb') as f:
            f.write(response.content)

            try:
                image = Image.open("song.jpg")
            except:
                print("error in opening image")
                return
            image = ImageEnhance.Contrast(image)
            image = image.enhance(2)
            image.save("song.jpg")


            self.pixelate_image()

            f.close()

    def delete_image_if_exists(self):
        try:
            os.remove("song.jpg")
        except:
            pass

    def pixelate_image(self):
        img = Image.open("song.jpg")

        imgSmall = img.resize((16, 16), resample=Image.Resampling.BILINEAR)

        result = imgSmall.resize(img.size, Image.Resampling.NEAREST)

        imgSmall.save('song.jpg')

        self.extract_pixel_values()


    def extract_pixel_values(self):
        image = Image.open("song.jpg")

        self.color_list= []
        for y in range(0, image.size[0]):
            for x in range(0, image.size[1]):
                if type(image.getpixel((x, y))) == tuple:
                    self.color_list.append(image.getpixel((x, y)))
                else:
                    self.color_list.append((image.getpixel((x, y)), image.getpixel((x, y)), image.getpixel((x, y))))

        print(self.color_list)

        for i in range (len(self.color_list)):
            print(self.color_list[i])


sp=SpotifyAPI()

sp.get_current_track()