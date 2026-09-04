# Carotid Artery Encasement Detection

Segmentation of head-and-neck tumors and the carotid arteries on CT, with 
measurement of tumor–carotid minimum distance and encasement angle.

Data: CPTAC-HNSCC collection from The Cancer Imaging Archive (TCIA).

## Files

| File | Description |
|---|---|
| `UNet-resnet-backbone.ipynb` | Builds the image/mask dataset from DICOM and RTSTRUCT files and trains a U-Net with a ResNet-50 encoder for tumor segmentation. |
| `UNet-resnet-compile-model.ipynb` | Loads a trained U-Net checkpoint and evaluates it on held-out series, reporting mean IoU, per-class IoU, and F1 score. |
| `final_CAE_prediction.ipynb` | Full pipeline: U-Net tumor segmentation combined with SAM-Med2D carotid artery segmentation, followed by minimum tumor–carotid distance and encasement angle measurement. |
| `myutils2.py` | Helper functions for TCIA data: resolving image series and RTSTRUCT UID pairs, building file paths, and extracting paired image and mask arrays with `rt_utils`. |

## Directories

| Directory | Contents |
|---|---|
| `tciaDownload/` | DICOM image series and RTSTRUCT files downloaded from TCIA. |
| `SAM_Med2D/` | SAM-Med2D source and the `sam-med2d_b.pth` pretrained checkpoint. |
| `saved-models/` | Trained U-Net checkpoints. |
| `saved-histories/` | Training history CSV files. |

Notebooks use paths relative to the repository root, so start Jupyter from
this directory.

## Acknowledgements

Carotid artery segmentation uses [SAM-Med2D](https://github.com/OpenGVLab/SAM-Med2D) weights (sam-med2d_b.pth, released by the SAM-Med2D authors), which adapt Meta's Segment Anything Model to medical images. We do not train the segmentation model from scratch for carotid artery segmentation.

```bibtex
@misc{cheng2023sammed2d,
      title={SAM-Med2D}, 
      author={Junlong Cheng and Jin Ye and Zhongying Deng and Jianpin Chen and Tianbin Li and Haoyu Wang and Yanzhou Su and
              Ziyan Huang and Jilong Chen and Lei Jiangand Hui Sun and Junjun He and Shaoting Zhang and Min Zhu and Yu Qiao},
      year={2023},
      eprint={2308.16184},
      archivePrefix={arXiv},
      primaryClass={cs.CV}
}

@article{kirillov2023segany,
  title={Segment Anything},
  author={Kirillov, Alexander and Mintun, Eric and Ravi, Nikhila and Mao, Hanzi and Rolland, Chloe and Gustafson, Laura and Xiao, Tete and Whitehead, Spencer and Berg, Alexander C. and Lo, Wan-Yen and Doll{\'a}r, Piotr and Girshick, Ross},
  journal={arXiv:2304.02643},
  year={2023}
}
```
