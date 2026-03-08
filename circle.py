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

    sensor = Sensor(width=1024, height=768)
    sensor.reset()


    sensor.set_framesize(width=1024, height=768)
    sensor.set_pixformat(Sensor.RGB565)

    Display.init(Display.LT9611, to_ide=True)

    MediaManager.init()

    sensor.run()
    clock = time.clock()

    while True:
        clock.tick()
        os.exitpoint()
        img = sensor.snapshot(chn=CAM_CHN_ID_0)

        img_gr=img.to_grayscale(copy=True)


        circles=img_gr.find_circles((0,0,1024,768),threshold=1500,\
                                    x_margin=20,\
                                    y_margin=20,\
                                    r_margin=20,\
                                    r_max=50,\
                                    r_min=15)

        for circle in circles:
            img.draw_circle(line.x(),line.y(),line.r(),color=(0,255,0),thickness=5)
        img.draw_string_advanced(50, 50, 80, "fps: {}".format(clock.fps()), color=(255, 0, 0))
        img.compressed_for_ide()
        Display.show_image(img)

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
