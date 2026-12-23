from utils import read_video,save_video

def main():
    #read video
    video_frames = read_video('input_videos/08fd33_4.mp4')
    #print(len(video_frames), video_frames[0].shape)
    #save video
    save_video(video_frames,'output_videos/output_video.avi')
if __name__ == '__main__':
    main()