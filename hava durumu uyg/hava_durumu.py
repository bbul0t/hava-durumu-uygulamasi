import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout)

from PyQt5.QtCore import Qt

class HavaDurumu(QWidget):
    def __init__(self):
        super().__init__()
        self.sehirismi = QLabel('Lutfen bulundugunuz sehrin ismini giriniz: ', self)
        self.sehir_input = QLineEdit(self)
        self.hava_tusu = QPushButton('Hava durumuna bak',self)
        self.sicaklik_yazi = QLabel('70 C',self)
        self.emoji_yazi = QLabel("☀️",self)
        self.aciklama_yazi = QLabel("Sunny", self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Hava Durumu Uygulamasi")

        vbox= QVBoxLayout()
        
        vbox.addWidget(self.sehirismi)
        vbox.addWidget(self.sehir_input)
        vbox.addWidget(self.hava_tusu)
        vbox.addWidget(self.sicaklik_yazi)
        vbox.addWidget(self.emoji_yazi)
        vbox.addWidget(self.aciklama_yazi)
        self.setLayout(vbox)

        self.sehirismi.setAlignment(Qt.AlignCenter)
        self.sehir_input.setAlignment(Qt.AlignCenter)
        self.sicaklik_yazi.setAlignment(Qt.AlignCenter)
        self.emoji_yazi.setAlignment(Qt.AlignCenter)
        self.aciklama_yazi.setAlignment(Qt.AlignCenter)
        
        self.sehirismi.setObjectName("sehirismi")
        self.sehir_input.setObjectName("sehir_input")
        self.hava_tusu.setObjectName("hava_tusu")
        self.sicaklik_yazi.setObjectName("sicaklik_yazi")
        self.emoji_yazi.setObjectName("emoji_yazi")
        self.aciklama_yazi.setObjectName("aciklama_yazi")

        self.setStyleSheet("""
            QLabel, QPushButton{
                    font-family: calibri;    
                           }
            QLabel#sehirismi{
                    font-size: 35px; 
                    font-style: italic;      
                           }
            QLineEdit#sehir_input{
                    font-size: 35px;       
                           }
            QPushButton#hava_tusu{
                    font-size: 25px;
                    font-weight: bold;
                           }
            QLabel#sicaklik_yazi{
                    font-size: 70px ;
                           }
            QLabel#emoji_yazi{
                    font-size: 85px;     
                    font-family: Segoe UI emoji;
                           }
            QLabel#aciklama_yazi{
                    font-size: 40px;       
                           }
                           
                           
                           
                           """)
        self.hava_tusu.clicked.connect(self.hava_al)


    def hava_al(self):
        api_key= "445472839982ee0e21940fde891c8723"
        sehir = self.sehir_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={sehir}&appid={api_key}"
        try:
            cevap = requests.get(url)
            cevap.raise_for_status()
            data = cevap.json()
            if data["cod"]== 200:
                self.havayi_goster(data)
        except requests.exceptions.HTTPError as http_error:
            match cevap.status_code:
                case 400:
                    self.hata_goster("Bad request\nPlease check your input.")
                case 401:
                    self.hata_goster("Unauthorized\nInvalid API key.")
                case 403:
                    self.hata_goster("Forbidden\nAccess is denied.")
                case 404:
                    self.hata_goster("Not found\nCity not ofund.")
                case 500:
                    self.hata_goster("Internal Server Errort\nPlease try again later.")
                case 502:
                    self.hata_goster("Bad Gateway\nInvalid response from the server.")
                case 503:
                    self.hata_goster("Service Unavailable\nServer is down.")
                case 504:
                    self.hata_goster("Gateaway Timeout\nNo response from the server.")    
                case _:
                    self.hata_goster(f"HTTP error occured\n{http_error}")         

        except  requests.exceptions.ConnectionError:
            self.hata_goster("Connection Error\nPlease check your internet connection")
        except  requests.exceptions.Timeout:
            self.hata_goster("Zamanasimi hatasi")
        except  requests.exceptions.TooManyRedirects:
            self.hata_goster("Url hatasi")

        except requests.exceptions.RequestException as req_error:
            print(f"Request hatasi:\n{req_error}")

    def hata_goster(self,message):
        self.sicaklik_yazi.setStyleSheet("font-size: 25px ; ")
        self.sicaklik_yazi.setText(message)

    def havayi_goster(self,data):
        self.sicaklik_yazi.setStyleSheet("font-size: 70px ; ")
        sicaklik_k = data["main"]["temp"]
        sicaklik_c = sicaklik_k - 273.15
        hava_id= data["weather"][0]["id"]
        hava_aciklama = data["weather"][0]["description"]



        self.sicaklik_yazi.setText(f"{sicaklik_c:.0f}°C")
        self.emoji_yazi.setText(self.hava_emoji(hava_id))
        self.aciklama_yazi.setText(hava_aciklama)


    @staticmethod
    def hava_emoji(hava_id):
        match hava_id:
            case _ if 200 <= hava_id <= 232:
                return "⛈️"
            case _ if 300 <= hava_id <= 321:
                return "🌦️"
            case _ if 500 <= hava_id <= 531:
                return "🌧️"
            case _ if 600 <= hava_id <= 622:
                return "❄️"
            case _ if 701 <= hava_id <= 741:
                return "༄"
            case _ if hava_id == 762:
                return "🍁🍂"
            case _ if hava_id ==  771:
                return "༄.°"
            case _ if hava_id ==  781:
                return "🌪️"
            case _ if hava_id ==  800:
                return "☀️"
            case _ if 801 <= hava_id <= 804:
                return "☁︎"
            case _:
                return ""



if __name__ == '__main__':
    uyg = QApplication(sys.argv)
    havadur = HavaDurumu()
    havadur.show()
    sys.exit(uyg.exec_())