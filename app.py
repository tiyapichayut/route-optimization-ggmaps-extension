from flask import Flask, render_template, request, redirect, url_for
import webbrowser as wb
import googlemaps
from datetime import datetime

api_key = open("api.txt", "r").read()

def getOptimizedRoute(waypoints, api):
    gmaps = googlemaps.Client(key=api)

    #set origin and destination
    origin = waypoints[0]
    destination = waypoints[-1]

    #remove start and end from waypoints
    waypoints = waypoints[1:-1]

    #optimize waypoints order (googlemaps library)
    direction_result = gmaps.directions(
        origin = origin,
        destination = destination,
        mode = "driving",
        waypoints = waypoints,
        optimize_waypoints = True,
        departure_time = datetime.now()
    )

    #create new route
    waypoint_order = direction_result[0]['waypoint_order']
    optimized_route = [origin] + [waypoints[i] for i in waypoint_order] + [destination]
    return optimized_route


app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/optimizing', methods=['POST'])
def optimizing():
    data = request.get_json()
    link = data['link']
    urlpath = link.replace("https://www.google.com/maps/dir/", "")

    waypoints = []

    url_split = []
    url_split.append(urlpath.split("/"))

    for i in range(len(url_split[0]) - 2):
        waypoints.append(url_split[0][i])

    new_route = getOptimizedRoute(waypoints, api_key)

    new_url = "https://www.google.com/maps/dir/"
    # print("optimized route: ")
    for i, location in enumerate(new_route):
        new_url = new_url + location+"/"
        # print(f"{i+1}. {location}")

    wb.open(new_url)

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=False, host='0.0.0.0')