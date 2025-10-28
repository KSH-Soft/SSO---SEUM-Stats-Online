import random
import string
import threading
from PyQt5.QtWidgets import QSizePolicy, QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QDialog, QLineEdit ,QMessageBox, QInputDialog
from PyQt5.QtCore import Qt, pyqtSignal, QObject
from PyQt5.QtGui import QFont

import configparser
import os
import sys
import time
import requests

VERSION = "0.6"

appdata_path = os.getenv('APPDATA')
KSHDIR = os.path.join(appdata_path, 'KSH-Soft')
KSHRPDIR = os.path.join(KSHDIR, 'SSO')
os.makedirs(KSHRPDIR, exist_ok=True)
KSHRPDIRUserID = os.path.join(KSHRPDIR, 'UserID')

UserName = None

level_names = {
    "level0" : "Abandon All Hope",
    "level1" : "Gateway",
    "level2" : "Hop",
    "level3" : "Cage",
    "level4" : "Paved",
    "level5" : "Over the Top",
    "level6" : "The Wall",
    "level7" : "Blink-old",
    "level8" : "Vladekov level",
    "level9" : "Gunslinger",
    "level10" : "Backdoor",
    "level11" : "Too Far",
    "level12" : "Going Under",
    "level13" : "Hells Bridge",
    "level14" : "There And Back Again",
    "level15" : "Bunny Hopping",
    "level16" : "Indiana Jones",
    "level17" : "Firing Squad",
    "level18" : "Cannon",
    "level19" : "Scanner",
    "level20" : "TempleVar",
    "level21" : "Flytrap Old",
    "level23" : "Extra Mile",
    "level24" : "Centrifuge",
    "level25" : "Assembly",
    "level26" : "Knot",
    "level27" : "Charge!!!",
    "level28" : "Archers on Tower",
    "level29" : "Birdies",
    "level30" : "Bouncy Ball",
    "level31" : "Serpent",
    "level32" : "Immortality Machine",
    "level33" : "Comb",
    "level34" : "Flower Duster",
    "level35" : "Barricade",
    "level36" : "Set Sails",
    "level37" : "Quidditch",
    "level38" : "The Tube",
    "level39" : "Stuntman",
    "level40" : "Wild West",
    "level41" : "Fall Through",
    "level42" : "Make Way",
    "level43" : "Mine Field",
    "level44" : "Catch Me If You Can",
    "level45" : "Hexagon",
    "level46" : "Head Against The Wall",
    "level47" : "Babel",
    "level48" : "Horse Race",
    "level49" : "Memory",
    "level50" : "Fuse",
    "level51" : "Clockwork",
    "level52" : "Sticky walls",
    "level53" : "Spider",
    "level54" : "Parachute",
    "level55" : "Wall Jump",
    "level56" : "Circus",
    "level57" : "Hole in the Wall",
    "level58" : "Lamb on the Spit",
    "level59" : "Rapunzel",
    "level60" : "Patience",
    "level61" : "Labyrinth",
    "level63" : "Jumping Jacks",
    "level64" : "Gravity Swapper",
    "level65" : "Firestarter",
    "level66" : "Follow Me",
    "level67" : "Prison Escape",
    "level68" : "Trampoline",
    "level69" : "Flappier Bird",
    "level70" : "Climber",
    "level71" : "Meat Factory",
    "level72" : "Far-fetched",
    "level73" : "Swingers",
    "level74" : "Under Construction",
    "level76" : "Saw Mill",
    "level77" : "Incoming",
    "level78" : "Faaaaaaal",
    "level79" : "Fan",
    "level80" : "Move Your Body",
    "level81" : "Funny Farm",
    "level82" : "U-Turn",
    "level83" : "Supersonic",
    "level84" : "Floor is Lava",
    "level85" : "Probe",
    "level86" : "Thorns",
    "level87" : "Trust",
    "level88" : "Jetpack",
    "level89" : "Spirit Protector",
    "level90" : "S(A)TAN",
    "level91" : "6:6:6",
    "level92" : "Touge",
    "level94" : "Peekaboo",
    "level95" : "Super Street Crosser",
    "level96" : "Mobidos",
    "level97" : "Star Cube",
    "level98" : "Devils Pass",
    "level99" : "Country Road",
    "level101" : "Mendicant",
    "level102" : "Split",
    "level103" : "One Way Ticket",
    "level104" : "Firecraft",
    "level105" : "Chimney Sweep",
    "level106" : "Sleigh",
    "level107" : "Dive",
    "level108" : "Christmas Tree",
    "level109" : "Butterfly",
    "level110" : "Looong Jump",
    "level111" : "Grudge Race",
    "level112" : "Broadsword",
    "level113" : "Heist",
    "level114" : "In Between",
    "level115" : "Dancing",
    "level116" : "Out Of Reach",
    "level117" : "Dominoes",
    "level119" : "Farming",
    "level120" : "Make A Wish",
    "level121" : "Blink",
    "level122" : "Plumbing",
    "level123" : "Ogopogo",
    "level124" : "Fall Through 2",
    "level126" : "Pyramid",
    "level127" : "Grappling Hook",
    "level128" : "Harrier",
    "level129" : "The Walk",
    "level130" : "Reload",
    "level132" : "Disco",
    "level133" : "Hill",
    "level134" : "When Ghosts Collide",
    "level135" : "Leviathan",
    "level136" : "Beer Heaven",
    "level137" : "Toilette",
    "level139" : "Sideways",
    "level140" : "Caterpillar",
    "level141" : "Wall Street",
    "level142" : "Lab Rat",
    "level144" : "Choice",
    "level145" : "Locksmith",
    "level146" : "Easy Dizzy",
    "level147" : "Guitar",
    "level148" : "Casper",
    "level149" : "Temple",
    "level150" : "Playground",
    "level151" : "Faster Than Death",
    "level152" : "Hit And Fly",
    "level153" : "Gutenberg",
    "level154" : "High Power",
    "level155" : "Jump Of Death",
    "level156" : "Bouncer",
    "level157" : "Don't Touch That",
    "level158" : "Death From Above",
    "level159" : "Firewall",
    "level160" : "Poo",
    "level161" : "Rocket Jump",
    "level162" : "Flytrap",
    "level166" : "Dolphin Dance",
    "level167" : "Burnt Waffle",
    "level168" : "Flying Squirrel",
    "level169" : "Tornado Blister",
    "level170" : "Circles",
    "level171" : "Slopes of Hell",
    "level172" : "Bungee Jump",
    "level173" : "Changed My Mind",
    "level174" : "The Long Road",
    "level175" : "Habitat",
    "level177" : "Going On Vacation",
    "level178" : "Tetris",
    "level179" : "Waffle",
    "level180" : "Temple Run",
    "level181" : "Speddy Spawner",
    "level182" : "Bouncy Spider",
    "level183" : "Ace",
    "level184" : "Team Building",
    "level185" : "Walkthrough",
    "level186" : "Elevator",
    "level187" : "Grab and Run",
    "level188" : "Off Road",
    "level189" : "Split Eye",
    "level190" : "Matador",
    "level191" : "Unreachable Fire",
    "level193" : "Ballbearing",
    "level194" : "Crow",
    "level195" : "Window Shopping",
    "level196" : "Jaws",
    "level199" : "Endless Mode"
}

VAL = None
def check_server():
    try:
        response = requests.get("http://XXX.XXX.XXX.XXX:1269/GetPlayers", timeout=5)
        if response.status_code != 200:
            QMessageBox.warning(None, "Erreur", "Serveur non disponible.")
            sys.exit()
    except requests.RequestException:
        QMessageBox.warning(None, "Erreur", "Impossible de contacter le serveur.")
        sys.exit()

def check_newuser():
    global userid
    if not os.path.exists(KSHRPDIRUserID):
        VAL = ''.join(random.choices(string.ascii_letters + string.digits, k=64))
        
        USERNAME, ok = QInputDialog.getText(None, "Nouveau username", "Entrez votre nom d'utilisateur :")
        
        if not ok or not USERNAME.strip():
            QMessageBox.warning(None, "Erreur", "Nom d'utilisateur non valide.")
            sys.exit()
        
        with open(KSHRPDIRUserID, "w") as f:
            f.write(VAL)
        
        try:
            response = requests.get(
                "http://XXX.XXX.XXX.XXX:1269/NewUser",
                params={"NewID": VAL, "Name": USERNAME},
                timeout=5
            )
            if response.status_code == 200:
                QMessageBox.information(None, "Succès", "Utilisateur enregistré avec succès sur le serveur.")
                userid = VAL
            else:
                QMessageBox.warning(None, "Erreur", f"Erreur lors de l'enregistrement : {response.status_code}")
        except requests.RequestException as e:
            QMessageBox.warning(None, "Erreur", f"Impossible de contacter le serveur : {e}")
    
    else:
        with open(KSHRPDIRUserID, "r") as f:
            VAL = f.read()
        userid = VAL
        
current_level = None
userid = None
print('userid :',userid)
url = "http://XXX.XXX.XXX.XXX:1269/NewRecord"
SERVER_URL = "http://XXX.XXX.XXX.XXX:1269"
path = r"leaderboards.ini"

class DataUpdater(QObject):
    updated = pyqtSignal(dict)

    def __init__(self, data):
        super().__init__()
        self.data = data
        self.running = True

    def run(self):
        global UserName
        
        if not os.path.exists(path):
            print("Fichier introuvable.")
            sys.exit()
            
        def clean_ini_file(path: str):
            lines_seen = set()
            cleaned_lines = []
            current_section = None
        
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    stripped = line.strip()
        
                    if stripped.startswith("[") and stripped.endswith("]"):
                        current_section = stripped
                        lines_seen.clear()
                        cleaned_lines.append(line)
                        continue
        
                    if "=" in stripped and not stripped.startswith(";"):
                        key = stripped.split("=", 1)[0].strip()
                        if key not in lines_seen:
                            lines_seen.add(key)
                            cleaned_lines.append(line)
                    else:
                        cleaned_lines.append(line)
        
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(cleaned_lines)

        def read_config():
            config = configparser.ConfigParser(strict=False)
            config.optionxform = str
            try:
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    config.read_file(f)
            except configparser.DuplicateOptionError:
                print("⚠️ Doublon détecté, nettoyage du fichier…")
                clean_ini_file(path)
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    config.read_file(f)
            except Exception as e:
                print(f"⚠️ Erreur lors de la lecture du fichier : {e}")
                clean_ini_file(path)
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    config.read_file(f)
            return config



        print("Surveillance démarrée...")
        def format_time(ms):
            value = ms / 1000.0
            return f"{value:.3f} s"
            # sec = ms // 1000
            # ms_remainder = ms % 1000
            # return f"{sec}.{ms_remainder} s"

        def send_new_record(level, score, userid):
            global current_level
            current_level = level
        
            try:
                resp = requests.get(f"{SERVER_URL}/NewRecord", params={
                    "level": level,
                    "score": score,
                    "userid": userid
                })
                if resp.status_code == 200:
                    print(resp.json()["message"])
                else:
                    print(f"Erreur serveur ({resp.status_code}): {resp.text}")
            except Exception as e:
                print(f"Erreur d'envoi de record : {e}")

        def poll():
            global current_level
            if not current_level:
                return
        
            try:
                leaderboard_resp = requests.get(f"{SERVER_URL}/GetLeaderboard", params={"level": current_level}, timeout=5)
                if leaderboard_resp.status_code == 200:
                    leaderboard = leaderboard_resp.json()
                    self.data = {}
                    if current_level in leaderboard:
                        for entry in leaderboard[current_level]:
                            self.data[entry["Name"]] = format_time(entry["score"])
                    # Émettre signal vers le GUI
                    self.updated.emit(self.data)
                else:
                    QMessageBox.warning(None, "Erreur", "Impossible de contacter le serveur.")
                    sys.exit()
            except Exception as e:
                print(f"Erreur lors du poll : {e}")
                
        def ping(userid):
            global UserName
            try:
                response = requests.get("http://XXX.XXX.XXX.XXX:1269/Ping", params={"userid": userid}, timeout=5)
                response.raise_for_status()
                data = response.json()
                UserName = data.get("username", userid)
                # print("Username :", UserName)
                return UserName
            except requests.RequestException as e:
                print("Erreur lors de la requête :", e)
                QMessageBox.warning(None, "Erreur", "Impossible de contacter le serveur.")
                sys.exit()

        
        
        import re
        def clean_leaderboards():
            clean_ini_file(path)
            config = configparser.ConfigParser(strict=False)
            config.optionxform = str
            config.read(r"leaderboards.ini", encoding="utf-8")
        
            modified = False
        
            for section in config.sections():
                scores = {}
                for key, value in config.items(section):
                    match = re.match(r"Score(\d+)$", key)
                    if match:
                        index = match.group(1)
                        score = int(value)
                        details_key = f"Score{index}details"
                        details = config.get(section, details_key, fallback="")
                        scores[score] = details
        
                if not scores:
                    continue 
        
                best_score = min(scores.keys())
                best_details = scores[best_score]
        
                for key in list(config[section].keys()):
                    config.remove_option(section, key)
        
                config.set(section, "Count", "1")
                config.set(section, "Score00000", str(best_score))
                config.set(section, "Score00000details", best_details)
        
                modified = True
                # print(f"[{section}] -> meilleur score gardé : {best_score}")
        
            if modified:
                with open(path, "w", encoding="utf-8") as f:
                    config.write(f)
                print("\n✅ Fichier mis à jour avec les meilleurs scores uniquement.")
            else:
                print("\nAucun changement nécessaire.")
                
        clean_leaderboards()
        last_mod_time = 0
        config = read_config()
        if "SteamLeaderboards" not in config:
            print("[SteamLeaderboards] introuvable")
            sys.exit()

        watched_levels = list(config["SteamLeaderboards"].values())

        previous_values = {}
        for level in watched_levels:
            if level in config:
                level_section = config[level]
                previous_values[level] = [
                    int(v) for k, v in level_section.items() if k.startswith("Score") and "details" not in k
                ]
        while True:
            # print('userid',userid)
            # if not process_exists('Seum.exe'):
            #     print("Die!")
            #     sys.exit()
            time.sleep(0.5)
            poll()
            UserName = ping(userid)
            mod_time = os.path.getmtime(path)
            if mod_time == last_mod_time:
                # print('skip')
                continue
            last_mod_time = mod_time

            config = read_config()
            
            for level in watched_levels:
                if level in config:
                    level_section = config[level]
                    current_values = [
                        int(v) for k, v in level_section.items() if k.startswith("Score") and "details" not in k
                    ]
                    
                    new_values = [v for v in current_values if v not in previous_values.get(level, [])]
                    
                    if new_values:
                        print('new_values')
                        sorted_scores = sorted(current_values)
                        best = sorted_scores[0] if len(sorted_scores) >= 1 else None
                        
                        for val in new_values:
                            print(f"\nChangement détecté dans la section '{level}'")
                            print(f"Niveau : {level}")
                            print(f"Nombre de record : {level_section.get('Count', '0')}\n")
                            print(f"Meilleur score : {format_time(best)}")
                            print(f"Dernier score ajouté : {format_time(val)}")
                            
                            send_new_record(f"{level}", best, userid)

                        previous_values[level] = current_values
                        poll()
                        clean_leaderboards()
            


class AlwaysOnTopOverlay(QWidget):
    
    ENTRY_HEIGHT = 40
    TITLE_HEIGHT = 30
    SEPARATOR_HEIGHT = 40
    PADDING = 12
    
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Overlay")
        
        width = 300
        height = 300
        x_offset = 90
        y_offset = 50
        
        screen = QApplication.primaryScreen().geometry()
        x = screen.width() - width - x_offset
        y = int(screen.height() / 2 - height / 2) - y_offset
        self.setGeometry(x, y, width, height)
        
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint | Qt.Tool)
        self.setStyleSheet("""
            background-color: rgba(25, 25, 25, 200);
            color: white;
            font-family: 'Segoe UI';
        """)

        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(self.PADDING, self.PADDING, self.PADDING, self.PADDING)
        self.layout.setSpacing(6)

        self.label_title = QLabel("📋 SEUM-Stats ONLINE 🤘")
        self.label_title.setAlignment(Qt.AlignCenter)
        self.label_title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        self.label_title.setFixedHeight(self.TITLE_HEIGHT)
        self.layout.addWidget(self.label_title)

        self.separator = QLabel("Faites un temps sur une map\npour actualiser le leaderboard !")
        self.separator.setAlignment(Qt.AlignCenter)
        self.separator.setFixedHeight(self.SEPARATOR_HEIGHT)
        self.layout.addWidget(self.separator)
        
        self.layout.addSpacing(8)
        
        self.entries_layout = QVBoxLayout()
        self.layout.addLayout(self.entries_layout)

        self.separatorr = QLabel(f"Version {VERSION}  -  by KSH-Soft (aka Axsys)")
        self.separatorr.setAlignment(Qt.AlignCenter)
        self.separatorr.setFixedHeight(self.SEPARATOR_HEIGHT)
        self.layout.addWidget(self.separatorr)

        self.settings_layout = QHBoxLayout()
        self.settings_button = QPushButton("⚙️ Paramètres")
        self.settings_button.clicked.connect(self.open_settings_dialog)
        self.settings_layout.addStretch()
        self.settings_layout.addWidget(self.settings_button)
        self.settings_layout.addStretch()
        self.layout.addLayout(self.settings_layout)

        self.setLayout(self.layout)

        self.data = {}

        self.updater = DataUpdater(self.data)
        self.updater.updated.connect(self.on_data_updated)
        self.thread = threading.Thread(target=self.updater.run, daemon=True)
        self.thread.start()

        self.update_list()
        self.updater.updated.connect(self.on_data_updated)
        
        self.reposition_overlay()
        
    def open_settings_dialog(self):
       dialog = QDialog(self)
       dialog.setWindowTitle("Modifier Username")
       dialog_layout = QVBoxLayout()
    
       input_label = QLabel("Nouveau username :")
       username_input = QLineEdit()
       submit_button = QPushButton("Enregistrer")
    
       dialog_layout.addWidget(input_label)
       dialog_layout.addWidget(username_input)
       dialog_layout.addWidget(submit_button)
    
       dialog.setLayout(dialog_layout)
    
       def submit_username():
           new_username = username_input.text().strip()
           if not new_username:
               QMessageBox.warning(dialog, "Erreur", "Le username ne peut pas être vide.")
               return
           
           try:
               response = requests.post("http://XXX.XXX.XXX.XXX:1269/change_username", json={
                   "new_username": new_username, "user_id": userid
               })
               if response.status_code == 200:
                   QMessageBox.information(dialog, "Succès", "Username modifié avec succès !")
                   dialog.accept()
               else:
                   QMessageBox.warning(dialog, "Erreur", f"Impossible de changer le username : {response.text}")
           except Exception as e:
               QMessageBox.critical(dialog, "Erreur", f"Erreur lors de la requête : {e}")
    
       submit_button.clicked.connect(submit_username)
       dialog.exec_()    
    

    def on_data_updated(self, new_data):
        global current_level
        self.data = {} 
        self.data.update(new_data)
        # self.data = new_data
        level_key = current_level.split("_")[0]
        real_name = level_names.get(level_key, current_level)
        
        self.separator.setText(f"Map : {real_name}")
        # self.separator.setText(f"Map : {current_level}")
        self.update_list()

    def update_list(self):
        global UserName
    
        # print('update Username :', UserName)
    
        while self.entries_layout.count():
            item = self.entries_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
    
        podium_emojis = ["🥇", "🥈", "🥉"]
    
        for index, (key, value) in enumerate(sorted(self.data.items(), key=lambda kv: kv[1])):
    
            line = QWidget()
            line.setAutoFillBackground(True)
            line.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
    
            if key == UserName:
                line.setStyleSheet("""
                    background-color: rgba(255, 255, 255, 25);
                    border-radius: 5px;
                """)
            else:
                line.setStyleSheet("""
                    background-color: rgba(200, 200, 200, 00);
                    border-radius: 5px;
                """)
    
            hbox = QHBoxLayout()
            hbox.setContentsMargins(5, 2, 5, 2)
            hbox.setSpacing(10)
    
            display_name = key
            if index < 3:
                display_name = f"{index+1} - {podium_emojis[index]} {key}"
            else : 
                display_name = f"{index+1} - {key}"
    
            name = QLabel(display_name)
            time_label = QLabel(str(value))
            name.setStyleSheet("background-color: transparent; font-size: 13px;")
            time_label.setStyleSheet("background-color: transparent; font-size: 13px;")
    
            hbox.addWidget(name, alignment=Qt.AlignLeft)
            hbox.addWidget(time_label, alignment=Qt.AlignRight)
            line.setLayout(hbox)
    
            self.entries_layout.addWidget(line)
    
        total_height = (
            self.TITLE_HEIGHT +
            self.SEPARATOR_HEIGHT +
            len(self.data) * self.ENTRY_HEIGHT +
            (len(self.data) - 1) * self.entries_layout.spacing() +
            self.settings_button.height() +
            self.separatorr.height() +
            2 * self.PADDING
        )
        self.setFixedHeight(total_height)
        self.reposition_overlay()

    
    def reposition_overlay(self):
        screen = QApplication.primaryScreen().geometry()
        width = self.width() or 300
        total_height = (
            self.TITLE_HEIGHT +
            self.SEPARATOR_HEIGHT +
            len(self.data) * self.ENTRY_HEIGHT +
            (len(self.data) - 1) * self.layout.spacing() +
            self.settings_button.height() +
            self.separatorr.height() +
            2 * self.PADDING
        )
        
        x_offset = 10
        y_offset = 50
        x = screen.width() - width - x_offset
        y = int(screen.height() / 2 - total_height / 2) - y_offset
        
        self.setGeometry(x, y, width, total_height)

    def closeEvent(self, event):
        self.updater.running = False
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    check_newuser()
    check_server()
    overlay = AlwaysOnTopOverlay()
    overlay.show()
    sys.exit(app.exec_())






