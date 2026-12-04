import json
import random

def run_c1_engine():
    # Baseline list of all 54 Class C1 teams with starting efficiency ratings
    teams = [
        { "rank": 1, "name": "Ogallala", "region": "West", "record": "24-1", "netEM": 28.4, "adjO": 115.2, "adjD": 86.8, "tempo": 63.4 },
        { "rank": 2, "name": "Ashland-Greenwood", "region": "East", "record": "23-2", "netEM": 26.1, "adjO": 112.4, "adjD": 86.3, "tempo": 61.1 },
        { "rank": 3, "name": "Auburn", "region": "East", "record": "22-4", "netEM": 24.0, "adjO": 109.8, "adjD": 85.8, "tempo": 64.2 },
        { "rank": 4, "name": "Douglas County West", "region": "East", "record": "21-5", "netEM": 21.5, "adjO": 108.1, "adjD": 86.6, "tempo": 65.0 },
        { "rank": 5, "name": "Wahoo", "region": "East", "record": "20-5", "netEM": 19.8, "adjO": 107.5, "adjD": 87.7, "tempo": 62.8 },
        { "rank": 6, "name": "Lincoln Christian", "region": "East", "record": "19-7", "netEM": 17.2, "adjO": 105.0, "adjD": 87.8, "tempo": 60.5 },
        { "rank": 7, "name": "Grand Island Central Catholic", "region": "Central", "record": "18-8", "netEM": 15.6, "adjO": 103.4, "adjD": 87.8, "tempo": 59.9 },
        { "rank": 8, "name": "Gothenburg", "region": "West", "record": "18-8", "netEM": 14.1, "adjO": 102.1, "adjD": 88.0, "tempo": 61.3 },
        { "rank": 9, "name": "Sidney", "region": "West", "record": "18-8", "netEM": 13.5, "adjO": 101.8, "adjD": 88.3, "tempo": 60.1 },
        { "rank": 10, "name": "Concordia Omaha", "region": "East", "record": "17-8", "netEM": 12.0, "adjO": 100.5, "adjD": 88.5, "tempo": 63.0 },
        { "rank": 11, "name": "Boys Town", "region": "East", "record": "16-9", "netEM": 10.8, "adjO": 104.2, "adjD": 93.4, "tempo": 68.5 },
        { "rank": 12, "name": "Mount Michael Benedictine", "region": "East", "record": "15-10", "netEM": 9.4, "adjO": 99.1, "adjD": 89.7, "tempo": 58.2 },
        { "rank": 13, "name": "Cozad", "region": "West", "record": "17-9", "netEM": 8.2, "adjO": 98.4, "adjD": 90.2, "tempo": 61.0 },
        { "rank": 14, "name": "Malcolm", "region": "East", "record": "15-10", "netEM": 7.1, "adjO": 97.9, "adjD": 90.8, "tempo": 62.4 },
        { "rank": 15, "name": "Pierce", "region": "East", "record": "14-11", "netEM": 5.5, "adjO": 96.5, "adjD": 91.0, "tempo": 59.5 },
        { "rank": 16, "name": "Bridgeport", "region": "West", "record": "15-11", "netEM": 4.8, "adjO": 95.8, "adjD": 91.0, "tempo": 61.2 },
        { "rank": 17, "name": "Lincoln Lutheran", "region": "East", "record": "13-12", "netEM": 4.1, "adjO": 95.2, "adjD": 91.1, "tempo": 59.0 },
        { "rank": 18, "name": "Syracuse", "region": "East", "record": "14-12", "netEM": 3.5, "adjO": 94.7, "adjD": 91.2, "tempo": 60.4 },
        { "rank": 19, "name": "Doniphan-Trumbull", "region": "Central", "record": "14-12", "netEM": 2.9, "adjO": 94.1, "adjD": 91.2, "tempo": 62.0 },
        { "rank": 20, "name": "Winnebago", "region": "East", "record": "14-11", "netEM": 2.2, "adjO": 97.0, "adjD": 94.8, "tempo": 69.1 },
        { "rank": 21, "name": "Scotus Central Catholic", "region": "East", "record": "13-13", "netEM": 1.5, "adjO": 93.5, "adjD": 92.0, "tempo": 58.8 },
        { "rank": 22, "name": "Milford", "region": "East", "record": "13-13", "netEM": 0.8, "adjO": 93.0, "adjD": 92.2, "tempo": 60.0 },
        { "rank": 23, "name": "Adams Central", "region": "Central", "record": "12-14", "netEM": 0.1, "adjO": 92.4, "adjD": 92.3, "tempo": 61.5 },
        { "rank": 24, "name": "Fort Calhoun", "region": "East", "record": "12-14", "netEM": -0.6, "adjO": 91.8, "adjD": 92.4, "tempo": 63.2 },
        { "rank": 25, "name": "West Point-Beemer", "region": "East", "record": "12-14", "netEM": -1.2, "adjO": 91.2, "adjD": 92.4, "tempo": 59.4 },
        { "rank": 26, "name": "Boone Central", "region": "Central", "record": "11-14", "netEM": -1.9, "adjO": 90.7, "adjD": 92.6, "tempo": 60.8 },
        { "rank": 27, "name": "Holdrege", "region": "Central", "record": "11-15", "netEM": -2.5, "adjO": 90.1, "adjD": 92.6, "tempo": 62.1 },
        { "rank": 28, "name": "Chadron", "region": "West", "record": "11-15", "netEM": -3.1, "adjO": 89.6, "adjD": 92.7, "tempo": 58.9 },
        { "rank": 29, "name": "Arlington", "region": "East", "record": "10-15", "netEM": -3.8, "adjO": 89.0, "adjD": 92.8, "tempo": 61.4 },
        { "rank": 30, "name": "Johnson County Central", "region": "East", "record": "10-15", "netEM": -4.5, "adjO": 88.4, "adjD": 92.9, "tempo": 62.5 },
        { "rank": 31, "name": "Central City", "region": "Central", "record": "10-15", "netEM": -5.1, "adjO": 87.9, "adjD": 93.0, "tempo": 60.2 },
        { "rank": 32, "name": "Battle Creek", "region": "Central", "record": "9-16", "netEM": -5.8, "adjO": 87.3, "adjD": 93.1, "tempo": 59.8 },
        { "rank": 33, "name": "Kearney Catholic", "region": "Central", "record": "9-16", "netEM": -6.4, "adjO": 86.8, "adjD": 93.2, "tempo": 60.7 },
        { "rank": 34, "name": "Minden", "region": "Central", "record": "9-16", "netEM": -7.1, "adjO": 86.2, "adjD": 93.3, "tempo": 61.0 },
        { "rank": 35, "name": "Chase County", "region": "West", "record": "8-17", "netEM": -7.8, "adjO": 85.6, "adjD": 93.4, "tempo": 59.2 },
        { "rank": 36, "name": "Mitchell", "region": "West", "record": "8-17", "netEM": -8.5, "adjO": 85.1, "adjD": 93.6, "tempo": 60.4 },
        { "rank": 37, "name": "Broken Bow", "region": "Central", "record": "8-17", "netEM": -9.1, "adjO": 84.5, "adjD": 93.6, "tempo": 58.5 },
        { "rank": 38, "name": "O'Neill", "region": "Central", "record": "7-18", "netEM": -9.8, "adjO": 84.0, "adjD": 93.8, "tempo": 61.8 },
        { "rank": 39, "name": "St. Paul", "region": "Central", "record": "7-18", "netEM": -10.5, "adjO": 83.4, "adjD": 93.9, "tempo": 59.1 },
        { "rank": 40, "name": "Valentine", "region": "Central", "record": "7-18", "netEM": -11.2, "adjO": 82.8, "adjD": 94.0, "tempo": 58.0 },
        { "rank": 41, "name": "Summerland", "region": "Central", "record": "6-19", "netEM": -11.9, "adjO": 82.3, "adjD": 94.2, "tempo": 60.2 },
        { "rank": 42, "name": "North Bend Central", "region": "East", "record": "6-19", "netEM": -12.6, "adjO": 81.7, "adjD": 94.3, "tempo": 59.6 },
        { "rank": 43, "name": "David City", "region": "East", "record": "6-19", "netEM": -13.3, "adjO": 81.1, "adjD": 94.4, "tempo": 60.5 },
        { "rank": 44, "name": "Fairbury", "region": "East", "record": "5-20", "netEM": -14.0, "adjO": 80.6, "adjD": 94.6, "tempo": 58.8 },
        { "rank": 45, "name": "Louisville", "region": "East", "record": "5-20", "netEM": -14.7, "adjO": 80.0, "adjD": 94.7, "tempo": 61.2 },
        { "rank": 46, "name": "Palmyra", "region": "East", "record": "5-20", "netEM": -15.4, "adjO": 79.4, "adjD": 94.8, "tempo": 59.0 },
        { "rank": 47, "name": "Raymond Central", "region": "East", "record": "4-21", "netEM": -16.2, "adjO": 78.9, "adjD": 95.1, "tempo": 60.1 },
        { "rank": 48, "name": "Wilber-Clatonia", "region": "East", "record": "4-21", "netEM": -16.9, "adjO": 78.3, "adjD": 95.2, "tempo": 58.4 },
        { "rank": 49, "name": "Falls City", "region": "East", "record": "4-21", "netEM": -17.6, "adjO": 77.7, "adjD": 95.3, "tempo": 61.5 },
        { "rank": 50, "name": "Conestoga", "region": "East", "record": "3-22", "netEM": -18.4, "adjO": 77.2, "adjD": 95.6, "tempo": 59.8 },
        { "rank": 51, "name": "Logan View-Scribner-Snyder", "region": "East", "record": "3-22", "netEM": -19.1, "adjO": 76.6, "adjD": 95.7, "tempo": 58.2 },
        { "rank": 52, "name": "Omaha Nation", "region": "East", "record": "3-22", "netEM": -19.9, "adjO": 79.0, "adjD": 98.9, "tempo": 67.4 },
        { "rank": 53, "name": "Yutan", "region": "East", "record": "2-23", "netEM": -20.6, "adjO": 75.4, "adjD": 96.0, "tempo": 57.9 },
        { "rank": 54, "name": "Norfolk Catholic", "region": "East", "record": "2-23", "netEM": -21.4, "adjO": 74.8, "adjD": 96.2, "tempo": 58.5 }
    ]

    # Re-sort and assign updated ranks based on net efficiency margin
    teams.sort(key=lambda x: x["netEM"], reverse=True)
    for index, team in enumerate(teams):
        team["rank"] = index + 1

    # Save out to c1_ratings_live.json
    with open('c1_ratings_live.json', 'w') as f:
        json.dump(teams, f, indent=4)
    
    print("Successfully generated c1_ratings_live.json with 54 teams!")

if __name__ == "__main__":
    run_c1_engine()
