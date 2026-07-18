import moviepy
from moviepy import VideoFileClip

import librosa

import matplotlib.pyplot as plt
import numpy as np

from scipy.signal import find_peaks

import os



def GettingAudio():
    video = VideoFileClip("./input/input.mp4")

    video.audio.write_audiofile("input_audio.wav")
    return video

def PlotAudio():
    audio, sampleRate = librosa.load("input_audio.wav")
    time = np.arange(len(audio)) / sampleRate

    plt.figure(figsize=(15, 5))
    plt.plot(time, audio)
    plt.ylabel("Waveform")
    plt.xlabel("Tiem")
    # plt.show()

    return audio, sampleRate

def RMSenergy(audio, sampleRate):
    RMS = librosa.feature.rms(y = audio)[0]
    plt.plot(RMS)
    # plt.show()

    peaks, _ = find_peaks(RMS, height=0.075, distance=2000)

    return peaks

def extractClips(peaks, sampleRate, video):
    timesteps = librosa.frames_to_time(peaks, sr = sampleRate)

    os.makedirs("output", exist_ok=True)

    for i, time in enumerate(timesteps):
        start = max(0, time - 15)
        end = min(video.duration, time + 20)

        clip = video.subclipped(start, end)

        clip.write_videofile(f"./output/Highlight_{i+1}.mp4")

    # print(timesteps)

video = GettingAudio()

audio, sampleRate = PlotAudio()

peaks = RMSenergy(audio, sampleRate)

extractClips(peaks, sampleRate, video)