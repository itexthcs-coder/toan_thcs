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
from pdf2image import convert_from_path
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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang20_p3_b2_c10_hh8(self):
    # Dạng 20 (Thực tế 5): Sơn lô hàng khối đồ chơi gỗ hình chóp tứ giác đều - tính lượng sơn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_so = [(6, 4, 5), (10, 12, 13), (12, 8, 10), (16, 15, 17)]
        a, h, d = random.choice(bo_so)
        so_luong = random.choice([40, 50, 80, 100])
        dinh_muc = random.choice([0.2, 0.25, 0.3])
        dinh_muc_str = str(dinh_muc).replace('.', ',')
        s_tp_1 = 2 * a * d + a * a
        tong_s_cm2 = s_tp_1 * so_luong
        tong_s_m2 = tong_s_cm2 / 10000.0
        luong_son = tong_s_m2 * dinh_muc
        number = Decimal(str(luong_son))
        kq = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',').rstrip('0').rstrip(',')
        if kq_str == '':
            kq_str = '0'

        tong_s_m2_str = str(Decimal(str(tong_s_m2)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',').rstrip('0').rstrip(',')

        noidungcauhoi = ('''Một xưởng sản xuất đồ chơi gỗ làm các khối chóp tứ giác đều đặc bằng gỗ thông có cạnh đáy $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$. Xưởng cần sơn phủ toàn bộ bề mặt (cả mặt xung quanh và mặt đáy) cho $%s$ khối đồ chơi như vậy. Biết cứ $1\\text{ m}^2$ bề mặt gỗ cần tốn $%s\\text{ lít}$ sơn. Tính tổng lượng sơn cần dùng để sơn xong lô hàng trên (đơn vị: $\\text{lít}$).'''
                         % (a, h, so_luong, dinh_muc_str))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

        loigiai = ('''Độ dài trung đoạn của mỗi khối đồ chơi gỗ là:\\
$d = \\sqrt{%s^2 + \\left(\\dfrac{%s}{2}\\right)^2} = \\sqrt{%s + %s} = %s\\text{ (cm)}$.\\
Diện tích toàn phần của một khối đồ chơi là:\\
$S_{tp} = (2 \\cdot %s) \\cdot %s + %s^2 = %s + %s = %s\\text{ (cm}^2\\text{)}$.\\
Tổng diện tích bề mặt cần sơn của $%s$ khối đồ chơi là:\\
$S_{\\text{tổng}} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)} = %s\\text{ (m}^2\\text{)}$.\\
Tổng lượng sơn cần dùng là: $%s \\cdot %s = %s\\text{ (lít)}$.'''
                   % (h, a, h**2, (a//2)**2, d, a, d, a, 2*a*d, a**2, s_tp_1, so_luong, so_luong, s_tp_1, tong_s_cm2, tong_s_m2_str, tong_s_m2_str, dinh_muc_str, kq_str))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
