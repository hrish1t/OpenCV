import cv2 as cv

capture = cv.VideoCapture('D:/2023/realball.mp4')

total_frames = int(capture.get(cv.CAP_PROP_FRAME_COUNT))

n=10
step = total_frames / n  

for i in range(n):
    frame_id = int(i * step)
    
    capture.set(cv.CAP_PROP_POS_FRAMES, frame_id)
    
    isTrue, frame = capture.read()
    
    if not isTrue:
        print("Could not read frame", i)
        continue
    
    cv.imwrite(f'frame_{i}.jpg', frame)

capture.release()
cv.destroyAllWindows()

print("Frames saved")