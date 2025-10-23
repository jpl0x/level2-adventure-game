import random

#ASCII welcome art created using https://asciiart.eu/text-to-ascii-art
WELCOME_ART = r"""
+========================================================+
| _        _______           _______  _          _______ |
|( \      (  ____ \|\     /|(  ____ \( \        / ___   )|
|| (      | (    \/| )   ( || (    \/| (        \/   )  ||
|| |      | (__    | |   | || (__    | |            /   )|
|| |      |  __)   ( (   ) )|  __)   | |          _/   / |
|| |      | (       \ \_/ / | (      | |         /   _/  |
|| (____/\| (____/\  \   /  | (____/\| (____/\  (   (__/\|
|(_______/(_______/   \_/   (_______/(_______/  \_______/|
|                                                        |
| _______  _______  ______  _________ _        _______   |
|(  ____ \(  ___  )(  __  \ \__   __/( (    /|(  ____ \  |
|| (    \/| (   ) || (  \  )   ) (   |  \  ( || (    \/  |
|| |      | |   | || |   ) |   | |   |   \ | || |        |
|| |      | |   | || |   | |   | |   | (\ \) || | ____   |
|| |      | |   | || |   ) |   | |   | | \   || | \_  )  |
|| (____/\| (___) || (__/  )___) (___| )  \  || (___) |  |
|(_______/(_______)(______/ \_______/|/    )_)(_______)  |
+========================================================+
"""
#Credit for Forest Art goes to https://emojicombos.com/forest-ascii-art
FOREST_ART = r"""
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠒⠢⡀⠀⠀⠐
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢱⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⢀⡴⠢⡀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠈⠧⠴⠁⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⣠⣴⣶⡾⠛⡻⡷⣦⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⢀⣼⣿⠟⠁⠀⢀⣠⢔⡽⡿⣷⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⢹⣿⣛⢤⠂⠰⣴⣷⡟⣡⠐⢽⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⣿⡿⣏⣴⣟⣯⢿⣽⣿⢽⣴⣿⣸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⢻⣧⠿⢏⢈⢄⣱⣺⣿⣷⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣇⠀⠀⠀⠀⠈⢻⣿⢋⣏⣾⣿⣿⣿⣿⣿⣿⡿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⢻⡄⠀⠀⠀⠀⠀⠀⠀⢐⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠙⢷⣿⣿⣿⣿⣿⣿⡿⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⠃⠀⠻⣄⠀⠀⠀⠀⠀⠀⠆⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠛⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣏⢀⡀⣄⣽⣄⡀⠀⠀⠀⠀⡀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⢸⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⡾⢾⣿⣿⡿⣿⣧⠀⠀⠀⠀⠀⠁⠀⠀⠐
⠀⠀⠀⢀⡀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣷⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⣲⣿⣿⣿⣾⣿⣿⣿⣿⣷⠂⠀⠀⠀⠃⠀⠀⠀
⠀⠀⠀⣀⡕⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣯⣿⣿⣿⣦⣀⣀⣀⡖⠀⠀⠀
⠀⠀⡄⠀⠑⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣟⣿⣷⣿⣿⣿⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣿⣦⡀⠀⣆⠀⠀⠀
⠀⠐⠁⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⡿⡿⢻⣟⣽⣿⣿⣿⣍⠁⠀⠀⠀⠀⠈⣱⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠉⡇⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣤⣾⣯⣴⠤⢾⢿⣿⣿⠿⠿⣿⡷⠂⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣧⡅⠀⠀⠀
⠀⠄⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠾⠿⢯⣿⣿⣿⣿⣿⣿⣿⣾⣿⣍⣀⣀⠀⡀⢰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣯⣿⣿⡷⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⣟⣿⣿⣿⣿⣿⣿⣟⣦⡀⠀⢠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠲⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠈
⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢙⠺⠿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠛⠉⢰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⡿⣿⣿⣿⣿⡇⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠘⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢿⣿⣿⣿⣿⠁⠀⠀⣴⣿⣿⣫⣿⣷⣾⣿⣿⣿⣿⣿⣽⣿⣿⢿⡞⠋⢝⣿⣿⣿⣧⠂⠀⠀
⢀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣩⡽⡷⣞⣿⣿⣿⣿⣿⣶⣾⣯⡿⢿⣿⣿⠿⠿⠿⢿⣿⣿⣻⡿⠿⡽⣟⣳⠜⠉⠽⠿⣿⡇⠀⠀⠀
⠘⠪⠟⠿⢶⣤⣠⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣾⠽⠾⠶⢛⣿⣿⣿⣿⡷⣿⣿⣟⡺⡿⠒⠒⠂⠀⣰⣿⣿⣿⡟⢃⠀⣹⠟⠁⠘⠐⠀⢐⠚⣏⠀⠀⢀
⠀⠀⠀⠀⠄⠈⢻⣶⣤⣴⣶⠿⠿⠿⠛⠿⣷⣲⣤⣠⣶⣾⣿⣿⣟⡀⠀⣠⢀⢡⣿⣿⣿⣿⣿⣺⣿⣟⠀⣀⣠⣀⣠⣼⣿⣿⣿⣟⣵⣹⢛⣁⣠⠴⠢⡄⣶⣬⣿⠷⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⡁⠀⠀⠀⢀⡤⠤⢬⢹⣿⣿⣏⣽⣿⣿⣟⣁⣤⣠⠄⣂⣀⣾⢿⣿⣿⣿⣿⣯⢻⣿⡒⠚⠪⡍⢻⣿⣿⣿⣣⣿⡿⣋⣾⣉⣠⠀⠀⡀⡠⢀⣹⠀⠀⠀⠠
⠀⠀⠀⠀⠀⠀⠺⡂⠀⠁⠀⠀⠀⠠⣿⠿⢉⢸⠿⠛⣛⣗⣻⡿⠟⡛⠞⣿⣿⣯⠿⣿⣩⣟⣛⣿⣿⣿⣿⣯⢿⣽⣿⣿⣽⣿⣯⡽⣻⣽⣉⠉⠭⠉⠉⠃⠀⠹⣿⢃⠀⠀⠈
⠀⠀⠀⠀⠀⠀⠠⠂⠀⠀⢀⣠⣰⣾⣟⣴⡿⠇⡦⣖⣵⡿⣿⣿⣿⣽⣽⣿⣿⣾⡿⠾⢔⣗⣾⣿⣿⣿⣿⢽⣿⣿⣿⣿⢿⢿⣾⢶⣟⡿⢻⣳⣶⠾⠒⢀⠐⠐⣺⡠⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⡆⠀⢠⢛⣾⣿⣧⣿⡿⣢⣮⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣉⣅⣽⣽⣶⣿⣿⣿⣿⣿⣿⣿⣿⣾⣵⣿⣵⣿⣼⣯⣶⡞⠱⡷⣶⠒⠃⠈⠚⢿⠀⠀⠀⠀
⠀⠀⢠⠔⢦⠀⠀⡏⠉⠡⠿⣿⣿⡏⣫⣿⣿⣿⣿⣿⣿⣿⡻⠿⠟⠻⠟⠉⠉⠉⠉⠉⠙⠛⠻⠷⣷⣾⣿⣿⣿⣿⣿⣿⣿⣿⢿⢟⣄⣀⣄⣅⣠⣀⠀⠀⢀⣨⣼⠂⠀⠀⠀
⠀⠅⠘⠢⠾⠒⠒⡇⠀⠐⠒⠛⠚⠿⠿⣿⣿⣿⡿⠾⠛⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠂⠀⠀⠀⠋⠋⢙⣿⡿⢟⢿⠿⠛⠟⡭⠙⠑⠉⠉⠉⠉⠉⠈⠁⠀⢺⡄⠀⠀⠀
⠀⠀⠀⠄⠠⠄⠀⡇⠀⠠⠀⠠⠀⠀⠀⠩⠭⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠈⠓⠀⠀⠀⠀⠀⠀⠀⠐⠒⠂⠀⠀⠀⠀⠐⠒⢺⠁⠀⠀⢠
⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡮⠄⠀⠀⠸
⠀⢀⣀⣀⣀⣀⣀⣇⣀⣀⢀⣀⣀⣀⣀⣀⣀⢀⠀⣀⡀⠀⠀⣀⢀⣀⣀⣀⣀⣀⡀⢠⣤⢤⣤⣤⠤⠤⠄⣄⣤⣤⣤⣀⣀⣀⣒⣂⣀⣀⣀⣲⣶⣶⣦⣤⣤⣭⣽⣷⣾⣶⣶
"""
# Wolf art credit: https://asciiart.eu/animals/wolves
WOLF_ART = r"""
        _
       / \      _-'
     _/|  \-''- _ /
__-' { |          \
    /             \
    /       "o.  |o }
    |            \ ;
                  ',
       \_         __\
         ''-_    \.//
           / '-____'
          /
        _'
      _-'
"""

#Village art courtesy of https://ascii.co.uk/art/villages
VILLAGE_ART = r"""
                        .
         .             /"\  .           .
 (      /"\           /~"~\/"\         /"\    ____ __    
  ) /\ /"^"\          /"~"\~"~\  (    /"^"\  /\_\_\||           )
 ()/__\/~"~_________[]_~"~"\~"\  _)   /~"~\ /_\_\_\\|          (_
 |/|__|\"~|    THE     | _______|_|______~"/\_\_\_\_\          |Z|
 / |__| \"| RED ~ SLED || ___        ___ |/_\_\_\_\_\\ ________|Z|_      .
/________\|============|||) (|      |) (||| .-.  .-. ||.--..--..--.|    /"\
| __  __ ||            |||\_/|      |\_/||| |_|  |_| |||%%||%%||%%|| . /"~"\  *
||__||__|||.-. {}{} .-.||===== .;;, =====||==========|||__||__||__||/"\/~"~\ /o\  .
||__||__||||#|  /\  |#||| ___ ;;{};; ___ || .-.  .-. ||.--..--..--.|"~"\"~"~/"o"\/"\
| __  __ |||_|      |_||||) (| <><> |) (||| |#|  |#| |||%%||%%||%%||~"~\~"~"/o"o\"~"\
||__||__|||.-. {}{} .-.|||\_/|  /\  |\_/||| |_|  |_| |||__||__||__||"~"~\"~/o"o"o\"~\
||__||__||||#|  /\  |#|_!_====      =====||==========_!_o^~o^~o~^o~|~_!_"\"/"o"o"\~"~_!_
|========|||_|      |_|\O/===============||GOLDSMITHS\O/~^o~^o~^o~^|"\O/"~/"o"o"o"\"~\O/
|   <>   ||===______==._|_._____________ ||   FINE  ._|_.---------.|._|_."/o"o"o"o\~._|_.
|  GIFT  || (/______)_ ||/     PIZZA    \|| JEWELRY  |||APOTHECARY||~"|"~/."o"o"o".\_-| 
| SHOPPE ||(_/\___/\__ ||UUUUUUUUUUUUUUUU||~^o~oo~o^~||'----------'|- |_- |zzzzzzz|   |
|.--. .-.|% .----. .--.||.----..--..----.%|.-..--..-.||.--..--..--.|_-|   /"""""""\_ -|
||[]| | |%%%|TOYS| |/\||||~~~~||<>||~~~~%%%|_||[]||_||||^^||<>||^^||  |_ -|^^^^^^^|_ -|
|| ;| |_%%%%%____| |- ||||____|| ;||___%%%%%_|| o||_||||__||; ||__|| -|_- /_______\   |
||__|__%%%%%%%_____|__|||______|__|___%%%%%%%_|__|___||____|__|____|_[#]_/_________\_[#]
~`  `"%%%%%%%%%~"^"`  `~|~"^"~"`  `~"%%%%%%%%%`  `~"^~|~"^~`  `~"^~"^"~"^           ~"~/
lc_____________________[#]___________________________[#]______________________________/
^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^"~"^~
"""

CUBE_ART = r"""
   +--------+
  /        /|
 /        / |
+--------+  |
|        |  |
|        |  +
|        | /
|        |/
+--------+
"""
#Function to start the game
def start_game():
    print(WELCOME_ART)
    print("Welcome to the Adventure Game!")
    name = input("What is your name?\n").strip().title() # Strip for whitespace and title for capitalising the users name
    print(f"""Hello, {name}! \nLet's start your adventure... 
          \nYou have been travelling for days and arrive at the edge of a dark forest. 
          \nDo you want to enter the forest or follow the path to the village?""") # My showcase of a multiline print statement
    
    # An alternative option to if, elif, else statements - modular and cleaner
    choice = input("Type 'forest' to enter the forest or 'village' to follow the path to the village:\n").strip().lower()
    match choice:
        case "forest":
            forest_path(name)
        case "village":
            village_path(name)
        case _:
            print("\nYou hesitate too long... the adventure ends before it begins.")
            print("GAME OVER - You died of boredom.")

# Function for forest path section of the game
def forest_path(name):
    print(FOREST_ART)
    print(f"\n{name}, you walk into the forest. The night sky illuminates your surroundings. It's quiet... too quiet.")

#Player chooses to continue or back out
    choice = input("Type 'proceed' to continue or 'cower' to exit the forest:\n").strip().lower()
    match choice:
        case "proceed":
            wolf_fight(name)
        case "cower":
            exit_forest(name)
        case _:
            print("Invalid choice. Please choose 'proceed' or 'cower'.")
# Function for the wolf encounter
def wolf_fight(name):
    print(WOLF_ART)
    print("Suddenly, a wild wolf appears! It looks viscious and hungry, maybe you can take it on but you are weary from your travels...")
    while True:
        action = input("Do you want to 'fight' the wolf or 'run' away?\n").strip().lower()
        
        if action == "fight":
            if random.choice([True, False]):
                print("You bravely fought the wolf and won!")
                print("You find a treasure chest... it contains a mysterious cube...")
                the_cube(name) # Story continues to THE CUBE!!! 
            else:
                print("The wolf was too strong. You try to retreat, injured, however the wolf catches up and finishes its dinner...")
                print("GAME OVER")
            break
        
        elif action == "run":
            print("You run as fast as you can...")
            exit_forest(name)
            break
        
        else:
            print("Invalid choice. Please type 'fight' or 'run'.")
# Function for the mysterious cube storyline
def the_cube(name):
    print(CUBE_ART)
    print(f"\n{name}, you have discovered the mysterious cube. It glows with an otherworldly light.")
    while True:
        choice = input("Do you 'speak' to the cube or 'throw' it away?\n").strip().lower()

        if choice == "speak":
            print ("You speak to the cube... but it does not respond. You are overwealmed with a crushing sadness... why won't it speak back?")
            print ("\nYou become obsessed with it, it is precious. You forget to eat and drink. Eventually, you perish, consumed by the terrible, beautiful cube...")
            print ("\n****GAME OVER****")
            break
        elif choice == "throw":
            print ("\nYou throw the cube away, it disappears into the darkness of the forest.")
            print ("\nYou feel... lighter... free. You breathe a sigh of relief. Your adventure continues...")
            break
# Function for exiting the forest early
def exit_forest(name):
    print ("\nYou decide to exit the forest, on your way out you trip on a stone and hit your head...")    
    print ("\nYou wake up several hours later, you have forgotten your name and determine you are a fisherman and decide to live by the sea...")
    print ("\n****GAME OVER****")

# Function for reaching the village safely
def village_path(name):
    print(VILLAGE_ART)
    print(f"\n{name}, you arrive at the village.")
    print("\nThe villagers are welcoming and offer you food and shelter.")
    print("\nYou have completed your adventure safely!")
    print("\nThanks for playing!")

#Main game loop lets players replay without restarting the program
while True:
    start_game()
    again = input("\nDo you want to play again? (yes/no): ")
    if again.lower() != "yes":
        print("Thanks for playing!")
        break