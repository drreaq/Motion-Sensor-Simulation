#TO DO 
    #record video
    #run throigh SAM... identify objects - machine learning? refer to summer '24 file
    #export data as excel for objects detected
    #clean up data - TWO VERSION (plot and pie)
    #FIX RECORDING, HOW TO ACCESS ON FILES 
    #ask - can data be excel .. then accessed on vs code python to turn into plot or pie chart
    #ask - do i need to change my code for recordinh def if source is stated 
    #google : teachabke machine to python - tutorial
import matplotlib.pyplot as plt
#^library used to plot
#SOURCE for record def : YOUTUBE - @Makeitnow
def record():
    import numpy as np
    import cv2 #used for video recording

    # Start camera
    cam = cv2.VideoCapture(0)
    fourcc = cv2.VideoWriter_fourcc(*'MJPG') #format choice motion jpeg

    # Saves to your Videos folder 
    rec = cv2.VideoWriter(r'C:\\Users\\andre\\videos\\Tutorial.avi', fourcc, 20.0, (640,480))
     #location, formate, frames per sec, size of vid
    while True:
        b, img = cam.read() #boolean is true, show immage
        #b checks if camera is working 
        if not b:
            break
        cv2.imshow("New Video Simulation", img)
        rec.write(img)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            rec.release()
            break

    cam.release() #turn off camera
    cv2.destroyAllWindows()

# MILESTONE 3
while True:
    print("This project's objective is to simulate a car motion detection sensor using a pre-recorded video.\nEach video frame will be analyzed by the SAM model\nto detect nearby objects.\n")

    print("\nFor this project, please select one of the options by typing 1–4:\n")
    userinput = input("1. Record new video simulation (to be saved for later analysis)\n2. Analyze pre-recorded video\n3. View objects detected in last video\n4. Exit program\n\nTYPE OPTION HERE: ")

    if userinput == "1": #OPTION WILL BE INTERGRATED/REPLACED WITH TEACHABLE MACHINE TRAINER - THIS IS JUST FILLER DATA
        print("\nRecording new video simulation...")
        record()
        exit()
    #exit program when done recording

    elif userinput == "2": 
        print("\nAnalyze real time video with pre-trained SAM")
        import webbrowser
        import random
        import matplotlib.pyplot as plt
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ" #- plan : open pre-trained model 
        webbrowser.open_new_tab(url)
        ask1 = input("Would you like to see the data analyis of the previous video simulation?\nType 'Y' or 'N'")

        if ask1 == "Y": 
            time_points = list(range(1,11)) #10 sec vid
            objects_detected = []
            for eachtime in time_points:
                objectsfound = random.randint(0,5)
                objects_detected.append(objectsfound) #TBD might switch option 1 and 2 - 
                print(f"Second {eachtime}: Detected {objectsfound} objects")

            plt.scatter(time_points, objects_detected, color='yellow')
            plt.plot(time_points, objects_detected, color = 'red')
            plt.xlabel ("Time (s)")  #TBD - NOT ACTUAL DATA 
            plt.ylabel("Objects detected")
            plt.title("Objects detected per second" ) #filler from checkout
            plt.grid(True)
            plt.show()
        exit()

    elif userinput == "3":
        print("\nViewing objects detected from Last Analysis ")
        import webbrowser
        import matplotlib.pyplot as plt
        import numpy as np
        url = "https://www.youtube.com/watch?v=X1LtkC78aqA&t=11s"
        webbrowser.open_new_tab(url)
        ask2 = input("would you like to view a pie chart of how many of each objects were detected")

        if ask2 == "Y":
            objects = ["Car", "Pedestrian", "Traffic Light", "Sign"]  # placeholder list
            amount = [15, 7, 3, 5]  # placeholder counts
            plt.pie(amount, labels = objects)
            plt.title("Detected object distribution- placeholder data")
            plt.show()

    elif userinput == "4":
        print("\nExiting program")
        exit()

    else:
        print("\nInvalid input. Please enter a number from 1 to 4.")