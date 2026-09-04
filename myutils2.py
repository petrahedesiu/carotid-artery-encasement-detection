import os
import pandas as pd
import numpy as np
import rt_utils
from torch.utils.data import DataLoader
import pydicom
from tcia_utils import nbia

# useful file paths
data_directory = './tciaDownload'
series_pairs_file_path = './metadata/unique-series.csv'

def get_one_file_uid(file_path):
    """
    Returns the UID found in the file path
    :param file_path: str, path of the file
    :return: str, uid of the file
    """
    uid = os.path.basename(os.path.normpath(file_path))
    return uid

def get_pair_uid(segmentation_path):
    """
    Returns the UIDs of the segmentation and image set corresponding to a segmentation file path
    :param segmentation_path: str, path of segmentation file
    :return: str, str, uid of the image folder, and uid of the mask, respectively
    """
    RTUid = get_one_file_uid(segmentation_path)
    uidPairs = pd.read_csv(series_pairs_file_path)
    # TODO check if there are multiple SeriesInstanceUIDs equal to RTUid - they should be unique
    try:
        seriesUid = uidPairs.loc[uidPairs['SeriesInstanceUID'] == RTUid,'ReferencedSeriesInstanceUID'].values[0]
    except:
        seriesUid = None
    return seriesUid, RTUid

def get_series(segmentation_path):
    """
    Returns the Uid for the both the annotation and the image
    :param segmentation_path: the path of the annotation
    :return: str, Uid of the segmentation and the referece image
    """
    image = pydicom.dcmread(segmentation_path)
    segSeriesUid = image.SeriesInstanceUID
    refSeriesUid = nbia.getSegRefSeries(segSeriesUid)
    return refSeriesUid, segSeriesUid

def get_path(uid):
    """
    Returns the path for a given Uid
    :param uid: the uid of the series or annotation
    :return: str, the path of the correpsonding Uid
    """
    path = os.path.join(data_directory, uid) 
    if uid.startswith('1.2.'):
        path = os.path.join(path, '1-1.dcm')
    return path

def get_image_mask_pairs(seriesUid, RTUid):
    seriesPath = get_path(seriesUid)
    RTPath = get_path(RTUid)

    rtstruct = rt_utils.RTStructBuilder.create_from(seriesPath, RTPath)
    roi_names = rtstruct.get_roi_names()

    @staticmethod
    def match_slices(roi_names, rtstruct):
        mask_data = []
        # Iterate over all the ROI names and include their masks
        for roi_name in roi_names:
            mask = rtstruct.get_roi_mask_by_name(roi_name)
            mask_data.append(mask)
        return mask_data

    mask_data = match_slices(roi_names, rtstruct)

    slices = rtstruct.series_data

    image = np.stack([s.pixel_array for s in slices])
    image = image.astype(np.int16)

    return slices, mask_data
