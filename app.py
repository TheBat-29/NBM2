from flask import Flask, render_template, request
import pandas as pd
#import matplotlib.pyplot as plt
#import mysql.connector #because im using mysqlite
#import sqlite3

app=Flask(__name__)
@app.route("/")      #,methods=["GET", "POST"]
def home():

         
        url = "Apple_data.csv"
        tables = pd.read_html(url)
        df = tables[0]
        df.to_csv("Apple_data.csv", index=False)
#If you want to display your database table in the website, REPLACE the above 4 lines with this code below and remove that df.drop below(or any df edition)
#If you keep both then both will display 1 in website and the other in terminal
#df = pd.read_sql_query("SELECT * FROM Teams", conn)


        #Data Cleaning: Removing Columns
#        df.drop(["Pl  Played","Position","L  Lost","D  Drawn","F  Goals For","A  Goals Against","GD  Goal Difference"], axis=1, inplace=True)
        # 1 thing I'm noticing is that for everything i want to fix, what's required is to always first print to see what currnt problem there is.
        # So e.g. print(df.Pts Points)
        # Additional pointers:
        # 1.To rename specific columns:    df.rename(columns={
                                    #      "OldName": "NewName",
                                    #      "Maxpulse": "MaxPulse"
                                    #       }, inplace=True)
        # 2.
        #Bad Data, Wrong Data, Duplicate Data, Empty Data:
        #Bad Data: 
        #Wrong Data:
            #Duplicate Data:
            #Empty Data:

            # To remove duplicate data it's... data.drop_duplicates(inplace=True) 
            #To print for a particular row... a= data[df("Manchester City"),df[("70")]] then print(a)

##
            #Data Analysis:
#        mean = df["Pts  Points"].mean()
#        median = df["Pts  Points"].median()

#        print(mean)
#        print(median)
        #To see which columns currently exist you:
#        print(df.columns)
#        print(df)
        #Data Visualisation: Plotting x and y
#        plt.bar(df["Team  Team"],df["Pts  Points"])
#        plt.plot(df["Team  Team"],df["W  Won"])

        #Fixing the Labels
#        plt.xlabel("Teams")
#        plt.ylabel("Points")
#        plt.title("Lastest Premier league Table")

        #Rotating the lable
#        plt.xticks(rotation=45)

        #THIS MUST ALWAYS BE AT THE BOTTOM TO DISPLAY EVERYTHING ABOUT THE GRAPH
#        plt.show()
        #If you want the graph to display in html you need to save it here first then IN HTML DO img src=... to get the image
        #plt.savefig("static/graph.png")
        #plt.close()
##

        table= df.to_html(classes="table table-striped table-bordered", index=False)
        return render_template("index.html", table=table)


##
#        conn = mysql.connector.connect(
#              host="localhost",
#              user="root",
#              password="TheBatman@29",
#              database="test_db"
#        )

#        cursor = conn.cursor()

    ###WHEN YOU WANT TO INSERT DATA from website and maybe display it in table...
    # INSERT when form submitted
#        if request.method == "POST":
#                teamname = request.form["teamname"]
#                points = request.form["points"]

#                sql = "INSERT INTO Teams (teamname, points) VALUES (%s, %s)"
#                cursor.execute(sql, (teamname, points))
#                conn.commit()
#        df = pd.read_sql_query("SELECT * FROM Teams", conn)

#        print(df)

#        conn.close()

#Below is if i wanted to plot out my SQL database table
#        mean = df["points"].mean()
#        median = df["points"].median()

#        print(mean)
#        print(median)
#        #To see which columns currently exist you:
#        print(df.columns)
#        print(df)

        #Data Visualisation: Plotting x and y
#        plt.bar(df["Teamname"],df["points"])
#        plt.plot(df["Team  Team"],df["W  Won"])

        #Fixing the Labels
#        plt.xlabel("Teams")
#        plt.ylabel("Points")
#        plt.title("Lastest Premier league Table")

        #Rotating the lable
#        plt.xticks(rotation=45)

        #THIS MUST ALWAYS BE AT THE BOTTOM TO DISPLAY EVERYTHING ABOUT THE GRAPH
#        plt.show()
        #If you want the graph to display in html you need to save it here first then IN HTML DO img src=... to get the image
        #plt.savefig("static/graph.png")
        #plt.close()

##


        table= df.to_html(classes="table table-striped table-bordered", index=False)
        return render_template("index.html", table=table)
###

#if __name__== "__main__":
#    app.run(debu.g=True)


#IF I WAS USING MYSQLITE
##
#app=Flask(__name__)
#@app.route("/", methods=["GET", "POST"])
#def home():
#    conn = sqlite3.connect("test.db")
#    cursor = conn.cursor()

#    cursor.execute("""
#    CREATE TABLE IF NOT EXISTS Teams (
#        id INTEGER PRIMARY KEY AUTOINCREMENT,
#        Teamname TEXT,
#        points INTEGER
#    )
#    """)

#    if request.method == "POST":
#        teamname = request.form["teamname"]
#        points = request.form["points"]

#        cursor.execute(
#            "INSERT INTO Teams (teamname, points) VALUES (?, ?)",
#            (teamname, points)
#        )
#        conn.commit()

#    df = pd.read_sql_query("SELECT * FROM Teams", conn)
#    conn.close()
#In between here is where the graph would be displayed
#    table = df.to_html(classes="table table-striped", index=False)
#    return render_template("index.html", table=table)
if __name__== "__main__":
    app.run(debug=True)
