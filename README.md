### Requirements
```
sudo apt install python3-pip
sudo apt install mpg123
sudo pip3 install rpi_ws281x --break-system-packages
```

### Schematic
`GPIO02` - remote  
`GPIO18` - diode
![](assets/schematic.png)


### Booting
Create service file:  
`sudo nano /etc/systemd/system/player.service`   

Enable service:
```
sudo systemctl daemon-reexec
sudo systemctl daemon-reload
sudo systemctl enable player.service
sudo systemctl start player.service
```


### Useful
`alsamixer` - volume  
`aplay -l` - audio device list
