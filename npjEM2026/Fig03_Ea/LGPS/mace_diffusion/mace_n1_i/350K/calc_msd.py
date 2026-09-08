import os
import numpy as np
import glob
import matplotlib.pyplot as plt
#import pandas as pd
import scipy.constants as consts

num_Li = 80
dt = 100


def get_all_frames(trjfile):
    data = np.loadtxt(trjfile)
    data = data[:, 1:]
    data = data.reshape((-1, num_Li, data.shape[-1]))
    return data


def frame_to_disp(all_frames):
    all_disp = np.copy(all_frames)
    all_disp -= all_frames[0][None:]
    return all_disp


def msd_fft(pos):
    axis_time = 0
    axis_atom = 1
    axis_coord = 2
    nTime = pos.shape[axis_time]
    sq_pos = np.square(pos)
    S2 = np.fft.ifft(np.abs(np.fft.fft(pos, n=2 * nTime, axis=axis_time)) ** 2, axis=axis_time).take(range(nTime),
                                                                                                     axis=axis_time).real
    shape_t = [1 for _ in pos.shape]
    shape_t[axis_time] = nTime
    shape_non_t = [_ for _ in pos.shape]
    shape_non_t[axis_time] = 1
    sq_pos = np.append(sq_pos, np.zeros(shape_non_t), axis=axis_time)

    S1 = (2 * np.sum(sq_pos, axis=axis_time).reshape(shape_non_t) - np.cumsum(
        np.insert(sq_pos.take(np.arange(0, nTime), axis=axis_time), 0, 0, axis=axis_time) + np.flip(sq_pos,
                                                                                                    axis=axis_time),
        axis=axis_time)).take(np.arange(0, nTime), axis=axis_time)

    atom_msd = (S1 - 2 * S2) / (nTime - np.arange(nTime)).reshape(shape_t)
    Dt_r = np.arange(1, nTime - 1)
    atom_msd = atom_msd.take(Dt_r, axis=axis_time)

    msd = np.average(atom_msd, axis=axis_atom)

    return msd

for trjfile in sorted(glob.glob("./Li.trj", recursive=True)):
    frames = get_all_frames(trjfile)
    all_disp = frame_to_disp(frames)
    total_frames = len(all_disp)

    for perc in [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]:
        n_use = int(np.ceil(total_frames * perc / 100.0))
        disp_subset = all_disp[:n_use]
        msds_subset = msd_fft(disp_subset)

        dts_subset = np.arange(len(msds_subset)) * dt / 1000  # ps，注意乘 interval

        mask = dts_subset <= 200
        filtered_data = np.column_stack((dts_subset[mask], msds_subset[mask]))

        steps_used = (n_use - 1) * dt
        outfile = f"msd_step{steps_used}.out"

        np.savetxt(outfile, filtered_data, fmt='%10.5f')
