from data import netflix_raw_data

# Handling Missing Values & Computing Metrics
imdb_score_lt = []
for data in netflix_raw_data:
    if data["imdb_score"] is not None:
        imdb_score_lt.append(data["imdb_score"])
if imdb_score_lt:
    avg = sum(imdb_score_lt) / len(imdb_score_lt)
    print(f"Average IMDb score: {round(avg, 2)}")
else:
    print("No valid IMDb scores found.")

# String Parsing & Multi-Condition Filtering
for data in netflix_raw_data:
    if data["type"] == "Movie":
        duration_m = int(data["duration"].split(" ")[0])
        if duration_m > 100 and data["imdb_score"] is not None and data["imdb_score"] >= 7.0:
            print(f"movie title: {data['title']}, movie duration: {duration_m} minutes")

# Substring Membership Search
for data in netflix_raw_data:
    if data["country"] and "Dramas" in data["listed_in"] and "United States" in data["country"]:
        if data["director"] is not None:
            print(f"title: {data['title']}, director: {data['director']}")
        else:
            print(f"title: {data['title']}, director: Unknown Director")

# KPI Categorization (Business Logic)
for data in netflix_raw_data:
    if data["views_millions"] is None:
        continue
    if data["views_millions"] >= 30.0:
        views = "Blockbuster"
    elif 10.0 <= data["views_millions"] < 30.0:
        views = "Moderate Hit"
    elif data["views_millions"] < 10.0:
        views = "Niche / Low Reach"
    print(f"title: {data['title']}, category: {views}, views: {data['views_millions']}")

# Interactive Terminal Interface (CLI)
while True:
    command = input("Enter country name, 'stats', or 'exit': ").strip()

    if command.lower() == "exit":
        print("Goodbye!")
        break

    elif command.lower() == "stats":
        movie = 0
        tv_show = 0
        for data in netflix_raw_data:
            if data["type"] == "Movie":
                movie += 1
            elif data["type"] == "TV Show":
                tv_show += 1
        print(f"total: {movie} Movies and {tv_show} TV Shows")

    elif command == "":
        continue

    else:
        found = False
        for data in netflix_raw_data:
            if data["country"] and command.lower() in data["country"].lower():
                print(f"{data['title']} ({data['type']})")
                found = True
        if not found:
            print(f"No titles found for country: '{command}'")




