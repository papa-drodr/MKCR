import os

import cv2
import numpy as np


def cartoon_rendering(img_path):
    # Load img
    img = cv2.imread(img_path)

    if img is None:  # if not exist img_path
        print(f'warning: "{img_path}" is not found')

    # BGR -> gray img
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # get edges
    edges = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9
    )

    # for bright color
    # 1. BGR -> HSV
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # 2. H(색상), S(채도), V(명도) float type
    h, s, v = cv2.split(hsv)
    s = s.astype(np.float32)

    # 3. s times
    s = s * 2.0

    # 4. Clip for max 255, float32 -> unit8
    s = np.clip(s, 0, 255).astype(np.uint8)

    # 5. HSV -> BGR
    hsv_enhanced = cv2.merge([h, s, v])
    enhanced_img = cv2.cvtColor(hsv_enhanced, cv2.COLOR_HSV2BGR)

    # get img color
    color = enhanced_img.copy()
    for _ in range(7):
        color = cv2.bilateralFilter(color, 9, 9, 7)

    # combine bright color with edge
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    # show original img, cartoon img
    result_img = np.hstack((img, cartoon))
    return result_img


# ------------------------
# Switch img window
# ------------------------
def viewer_window(img_file):
    print("Get img")

    # img caled
    cartoon_img = []

    for img in img_file:
        result = cartoon_rendering(img)
        if result is not None:
            cartoon_img.append(result)

    if not cartoon_img:  # don't have img
        print("img not found")
        return

    print("Open viewer_window")

    img_cnt = len(cartoon_img)
    cur_img = 0

    while True:
        # show window
        cv2.imshow("Cartoon Rendering", cartoon_img[cur_img])
        key = cv2.waitKey(0) & 0xFF
        if key == ord("[") or key == ord("{"):  #
            cur_img = (cur_img + 1) % img_cnt
        elif key == ord("]") or key == ord("}"):
            cur_img = (cur_img - 1) % img_cnt
        elif key == 27:
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    folder_path = "img"
    valid_extensions = (".png", ".jpg", ".jpeg", ".bmp")
    exclude_imgs = {"goodex", "badex"}  # for md file img
    img_files = []

    if os.path.exists(folder_path):  # get img
        for file_name in os.listdir(folder_path):
            if file_name.lower().endswith(valid_extensions):
                stem = os.path.splitext(file_name)[0]  # 확장자 제거
                if stem not in exclude_imgs:
                    full_path = os.path.join(folder_path, file_name)
                    img_files.append(full_path)
    if not img_files:
        print(f"Not exist img file in {folder_path} ")
    else:
        print(f"find {len(img_files)} img.")
        viewer_window(img_files)
