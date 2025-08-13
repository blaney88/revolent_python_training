# TODO store some data about Pink Floyd including info about members and albums

pink_floyd = {
    "members": [
        {"Name": "Nick Mason", "Instrument": "Drums"}, 
        {"Name": "David Gilmour", "Instrument": "Guitar"}, 
        {"Name": "Roger Waters", "Instrument": "Bass"}, 
        {"Name": "Richard Wright", "Instrument": "Keyboard"},         
        {"Name": "Syd Barrett", "Instrument": "Vocals"}      
    ],

    "albums": [
        {"Name": "The Piper at the Gates of Dawn", "Relased": 1967},
        {"Name": "More", "Released": 1969},
        {"Name": "The Dark Side of the Moon", "Released": 1973},
        {"Name": "Animals", "Released": 1977}
    ]
}

print(pink_floyd["members"][1], pink_floyd["albums"][1])