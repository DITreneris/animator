"""FFmpeg command for opaque 1080x1920 Cairo BGRA frames on little-endian machines."""
def encoder(path):
    return ["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s","1080x1920",
            "-r","30","-i","pipe:0","-an","-vf",
            "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1",
            "-c:v","libx264","-crf","18","-preset","veryfast",
            "-color_primaries","bt709","-colorspace","bt709","-color_trc","bt709","-color_range","tv",
            "-x264-params","colorprim=bt709:transfer=bt709:colormatrix=bt709:fullrange=off",
            "-movflags","+faststart",str(path)]
