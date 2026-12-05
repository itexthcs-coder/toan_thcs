# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    return str(val).replace('.', ',')

def fmt_int_vn(n):
    return f"{int(n):,}".replace(',', '.')

def bt_dang20_p4_b1_c2_ds7(self):
    # Dạng 20: Ứng dụng trong tính toán diện tích xây dựng và ước lượng chi phí vật tư
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        int_dai = randint(12, 18)
        ck_dai = random.choice([3, 6])
        int_rong = randint(6, 9)
        tp_rong = random.choice([2, 4, 6, 8])
        don_gia_nghin = random.choice([150, 180, 210, 240, 270])
        don_gia = don_gia_nghin * 1000
        
        str_dai = '%s,(%s)' % (int_dai, ck_dai)
        str_rong = '%s,%s' % (int_rong, tp_rong)
        
        f_dai = int_dai + Rational(ck_dai, 9)
        f_rong = Rational(int_rong * 10 + tp_rong, 10)
        f_dt = f_dai * f_rong
        
        dai_rt = int_dai + 1 if ck_dai >= 5 else int_dai
        rong_rt = int_rong + 1 if tp_rong >= 5 else int_rong
        dt_uoc_luong = dai_rt * rong_rt
        tien_uoc_luong = dt_uoc_luong * don_gia
        
        tien_chinh_xac_fr = f_dt * don_gia
        tien_chinh_xac = int(tien_chinh_xac_fr)
        chenh_lech = abs(tien_chinh_xac - tien_uoc_luong)
        
        noidungcauhoi = ("""Một mảnh vườn hình chữ nhật có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$ (như hình vẽ). Chủ nhà dự định lát gạch toàn bộ mảnh vườn với đơn giá trọn gói là $%s\\text{ đồng/m}^2$.\\\\*
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (5,0);
\\coordinate (C) at (5,2.8);
\\coordinate (D) at (0,2.8);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
\\fill (A) circle (1pt) node[below left] {$A$};
\\fill (B) circle (1pt) node[below right] {$B$};
\\fill (C) circle (1pt) node[above right] {$C$};
\\fill (D) circle (1pt) node[above left] {$D$};
\\node[below] at (2.5,0) {$%s\\text{ m}$};
\\node[right] at (5,1.4) {$%s\\text{ m}$};
\\end{tikzpicture}
\\end{center}
\\begin{enumEX}[a)]{1}
\\item Hãy ước lượng diện tích mảnh vườn bằng cách làm tròn chiều dài và chiều rộng với độ chính xác $0,5\\text{ m}$, từ đó ước tính nhanh số tiền chủ nhà cần chuẩn bị.
\\item Tính số tiền chính xác chủ nhà phải trả (bằng cách đổi các số đo về phân số) và tính mức chênh lệch so với số tiền đã ước lượng ở câu a.
\\end{enumEX}""" % (str_dai, str_rong, fmt_int_vn(don_gia), str_dai, str_rong))
        
        loigiai = ("""\\begin{enumEX}[a)]{1}
\\item Độ chính xác $0,5\\text{ m}$ tương ứng với hàng làm tròn là hàng đơn vị.\\\\*
Làm tròn chiều dài và chiều rộng đến hàng đơn vị, ta được:\\\\*
Chiều dài: $%s \\approx %s\\text{ (m)}$; chiều rộng: $%s \\approx %s\\text{ (m)}$.\\\\*
Diện tích ước lượng của mảnh vườn là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\*
Số tiền ước tính chủ nhà cần chuẩn bị là:
$$%s \\cdot %s = %s\\text{ (đồng)}$$
\\item Đổi các số đo về phân số tối giản:
$$%s = %s + \\dfrac{%s}{9} = %s\\text{ (m)}; \\quad %s = %s\\text{ (m)}$$
Diện tích chính xác của mảnh vườn là:
$$S = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$$
Số tiền chính xác chủ nhà phải trả là:
$$%s \\cdot %s = %s\\text{ (đồng)}$$
Mức chênh lệch giữa số tiền chính xác và số tiền ước lượng là:
$$|%s - %s| = %s\\text{ (đồng)}$$
\\end{enumEX}""" % (
            str_dai, dai_rt, str_rong, rong_rt,
            dai_rt, rong_rt, dt_uoc_luong,
            dt_uoc_luong, fmt_int_vn(don_gia), fmt_int_vn(tien_uoc_luong),
            str_dai, int_dai, ck_dai, latex(f_dai), str_rong, latex(f_rong),
            latex(f_dai), latex(f_rong), latex(f_dt),
            latex(f_dt), fmt_int_vn(don_gia), fmt_int_vn(tien_chinh_xac),
            fmt_int_vn(tien_chinh_xac), fmt_int_vn(tien_uoc_luong), fmt_int_vn(chenh_lech)
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content
