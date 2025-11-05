# Rifa Fachri Ramadhan
# 2503779

account = {
    "username": "dasproRPL",
    "password": "RPLFire!123"
}

while True:
    username = input("Masukan Username: ")
    password = input("masukan Password: ")

    if username == account['username'] and password == account['password']:
        print("Login Berhasil Welcome to the System!!!")
        break
    elif (username != account['username']):
        print("Username anda salah, Silahkan Coba Lagi!!!")
    elif (password != account['password']):
        print("Password anda salah, Silahkan Coba Lagi!!!")