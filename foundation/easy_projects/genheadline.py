import random

subjects = [
    "Ekjon Facebook biplobi",
    "Ekjon cha-er dokaner rajniti bishleshok",
    "Ekjon sabek montri",
    "Ekjon TV talkshow expert",
    "Ekjon elakar boro bhai",
    "Ekjon viral mama",
    "Ekjon online activist",
    "Ekjon ghumonto chatroneta",
    "Ekjon mic hate bokta",
    "Ekjon member shaheb",
    "Ekjon YouTube sangbadik",
    "Ekjon Facebook comment warrior",
    "Ekjon rajnaitik influencer",
    "Ekjon poltibaj neta",
    "Ekjon nirbachon expert",
    "Ekjon cha-er dokaner philosopher",
    "Ekjon biplobi kobি",
    "Ekjon bekar graduate",
    "Ekjon elakar chairman",
    "Ekjon viral বক্তা",
    "Ekjon rickshaw chalok",
    "Ekjon notun projonmer biplobi",
    "Ekjon neutral public",
    "Ekjon Facebook intellectual",
    "Ekjon online neta"
]


actions = [
    "biplober dak diyechen",
    "nijeke jonogoner protinidhi ghoshona korechen",
    "raatarati dol poriborton korechen",
    "cha-er dokane sangbad sommelon korechen",
    "Facebook live-e podottyag korechen",
    "nirbachoner folafol niye proshno tulechen",
    "nijeke notun Bangladesher sthopoti dabi korechen",
    "mic hate jatiro uddeshe bhashon diyechen",
    "ekti viral comment-er protibad korechen",
    "nijer boktobber byakkha diyechen",
    "rajnaitik protippokkho-ke challenge korechen",
    "gopone cha-er dokane boithok korechen",
    "notun rajnaitik dol gothon korechen",
    "Facebook-e 100 ta post diyechen",
    "nijer purono boktobbo oswikar korechen",
    "ek ratei adorsho poriborton korechen",
    "jatiyo shongkoter somadhan ghoshona korechen",
    "meme-er biruddhe mamlar humki diyechen",
    "live-e eshe kanna korechen",
    "nijeke nirdosh dabi korechen",
    "jonogoner kache 7 diner shomoy cheyechen",
    "cha-er cup hate biplob shuru korechen",
    "nijer doler netaderi proshno korechen",
    "comment section-e gonotontro protistha korechen"
]

places = [
    "Paltaner ekta cha-er dokane",
    "Dhaka University TSC-te",
    "Jatiyo Sangsad Bhoboner shamne",
    "Gulistaner footpathe",
    "Mirpur 10 nombore",
    "Karwan Bazar-e",
    "Sachibaloyer shamne",
    "Facebook live-er comment section-e",
    "ekta gopon boithoke",
    "Suhrawardy Udyane",
    "Cox's Bazar somudro shoikote",
    "Gazipurer ekta cha-er dokane",
    "Noyapaltaner more",
    "ekta TV talkshow-te",
    "gramer bazare",
    "ekta rajnaitik michhile",
    "Dhanmondir ekta restaurant-e",
    "National Press Club-e",
    "ekta viral Facebook group-e",
    "rickshar pichoner seat-e",
    "ekta union parishad-e",
    "ekta biyer onusthane",
    "parar more",
    "ekta chatrabash-e",
    "Bangladesher internet jogote"
]

while True:

    print(f"Here is the headline: {random.choice(subjects)} {random.choice(actions)} {random.choice(places)}")

    repeat = input("Another one (yes or no): ").lower()
    if repeat == "no":
        break