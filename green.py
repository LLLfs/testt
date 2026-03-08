import time
import os
import sys

from media.sensor import *
from media.display import *
from media.media import *
from time import ticks_ms

sensor = None

try:
    print("camera_test")

    sensor = Sensor(width=640, height=640)
    sensor.reset()


    sensor.set_framesize(width=640, height=640)
    sensor.set_pixformat(Sensor.RGB565)

    Display.init(Display.ST7701,width=800,height=480,to_ide=True)

    MediaManager.init()

    sensor.run()
    clock = time.clock()

    while True:
        clock.tick()
        os.exitpoint()
        img = sensor.snapshot(chn=CAM_CHN_ID_0)

        blobs=img.find_blobs([(27, 43, -34, -13, 2, 34)],False,(0,0,1024,768),\
                            x_stride=5,y_stride=5,\
                            pixels_threshold=2000,\
                            merge=True)

        for blob in blobs:
            img.draw_rectangle(blob.x(),blob.y(),blob.w(),blob.h(),color=(255,0,0),thickness=5,\
                               fill=False)

        img.draw_string_advanced(50, 50, 80, "fps: {}".format(clock.fps()), color=(255, 0, 0))
        img.midpoint_pool(2,2)
        img.compressed_for_ide()
        Display.show_image(img,x=(800-320)//2,y=(480-320)//2)

except KeyboardInterrupt as e:
    print("用户停止: ", e)
except BaseException as e:
    print(f"异常: {e}")
finally:
    if isinstance(sensor, Sensor):
        sensor.stop()
    Display.deinit()
    os.exitpoint(os.EXITPOINT_ENABLE_SLEEP)
    time.sleep_ms(100)
    MediaManager.deinit()
