"""HotelsCombined page used for each place. P = place page, F = 4-star list page, H = single hotel page."""
P = dict(petra="Wadi_Musa", deadsea_jo="Sweimeh", wadirum="Wadi_Rum", aswan="Aswan", athens="Vouliagmeni", mani="Kardamili", nafplio="Nafplion", chobe="Kasane", munnar="Munnar",
    corbett="Jim_Corbett_National_Park", dharamshala="Dharamshala", khasab="Khasab", ranthambore="Sawai_Madhopur", pilanesberg="Sun_City", kruger="Skukuza", limassol="Limassol", alentejo="Evora",
    luxor="Luxor", mauritius_e="Belle_Mare", samarkand="Samarkand", sharm="Sharm_el_Sheikh", mountabu="Mount_Abu",
    # addresses guessed from the same pattern; checked against the page title after loading
    antalya="Antalya", bodrum="Bodrum", rishikesh="Rishikesh", doha="Doha", durban="Durban", dubai="Dubai", fujairah="Fujairah", yerevan="Yerevan", rome="Rome", heraklion="Heraklion", jaipur="Jaipur",
    jodhpur="Jodhpur", kathmandu="Kathmandu", pokhara="Pokhara", beijing="Beijing", seville="Seville", tunis="Tunis", udaipur="Udaipur", xian="Xian", abudhabi="Abu_Dhabi", winelands="Stellenbosch")
F = dict(aqaba="Aqaba-4-Star-Hotels.4sr.26519", cairo="Cairo-4-Star-Hotels.4sr.9087", rak="Ras-Al-Khaimah-4-Star-Hotels.4sr.47663", granada="Granada-4-Star-Hotels.4sr.27138", hurghada="Hurghada-4-Star-Hotels.4sr.34001",
    ayianapa="Ayia-Napa-4-Star-Hotels.4sr.40954", nizwa="Nizw%C3%A1-4-Star-Hotels.4sr.46610", mauritius_nw="Grand-Baie-4-Star-Hotels.4sr.56209", vicfalls="Victoria-Falls-4-Star-Hotels.4sr.4426")
H = dict(liwa=["Tilal_Liwa_Hotel", "Anantara_Qasr_Al_Sarab_Desert_Resort"], kabini=["The_Serai_Kabini"], bandhavgarh=["Syna_Tiger_Resort_Bandhavgarh"], wahiba=["Desert_Nights_Camp"], jebelakhdar=["Anantara_Al_Jabal_Al_Akhdar_Resort"],
    winelands=["Protea_Hotel_by_Marriott_Franschhoek"], vilanculos=["Villas_do_Indico_Eco_Resort_Spa_Lodge", "Casa_Rex_by_Sol_Resorts"], waterberg=["Waterberg_Game_Park"], serengeti=["Kirawira_Serena_Camp"])
B = "https://www.hotelscombined.com/"
def jobs():
    j = [dict(key="hc_" + k, site="hotelscombined", url=f"{B}Place/{v}.htm") for k, v in P.items()] + [dict(key="hc_" + k, site="hotelscombined", url=f"{B}Place/{v}.ksp") for k, v in F.items()]
    return j + [dict(key=f"hh_{k}_{i}", site="hotelscombined", url=f"{B}Hotel/{x}.htm") for k, v in H.items() for i, x in enumerate(v)]
