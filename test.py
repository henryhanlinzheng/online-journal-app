import ds_client

SERVER = 'clotho.ics.uci.edu'
PORT = 2021

ds_client.send(SERVER, PORT, 'flight', 'reacts', 'irish spring green green')
