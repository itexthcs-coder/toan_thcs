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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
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
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

# Dạng 20 (Thực tế): Tính số hộp quà hình chóp tứ giác đều xếp được vào thùng carton và thể tích khoảng trống
def bt_dang20_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.choice([10, 12, 15])
        h = random.choice([6, 9, 12])
        nx = random.choice([4, 5])
        ny = random.choice([3, 4])
        nz = random.choice([2, 3])
        
        L = a * nx
        W = a * ny
        H = h * nz
        
        so_hop = nx * ny * nz
        V_thung = L * W * H
        S_day_hop = a**2
        V_1_hop = (S_day_hop * h) // 3
        V_tat_ca_hop = so_hop * V_1_hop
        V_trong = V_thung - V_tat_ca_hop
        
        noidungcauhoi = ('''Một doanh nghiệp sản xuất socola thiết kế hộp đựng quà cao cấp có dạng hình chóp tứ giác đều với cạnh đáy $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$. Để vận chuyển đi xa, người ta xếp các hộp quà này vào một thùng carton hình hộp chữ nhật có kích thước lòng thùng là $%s\\text{ cm} \\times %s\\text{ cm} \\times %s\\text{ cm}$ sao cho đáy của các hộp quà đặt sát mặt đáy thùng và xếp thành từng lớp thẳng đứng (đỉnh hướng lên trên, không lồng vào nhau). Hỏi thùng carton đó chứa được tối đa bao nhiêu hộp quà và thể tích khoảng trống còn lại bên trong thùng là bao nhiêu $\\text{cm}^3$?'''
                         % (a, h, L, W, H))
        
        loigiai = ('''- Mỗi hộp quà hình chóp tứ giác đều chiếm một không gian tương đương một khối hộp chữ nhật có đáy vuông cạnh $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$.\\
- Khi xếp các hộp quà thẳng đứng vào thùng carton kích thước $%s\\text{ cm} \\times %s\\text{ cm} \\times %s\\text{ cm}$:\\
+ Theo chiều dài của thùng xếp được: $%s : %s = %s$ (hộp).\\
+ Theo chiều rộng của thùng xếp được: $%s : %s = %s$ (hộp).\\
+ Theo chiều cao của thùng xếp được: $%s : %s = %s$ (lớp).\\
- Số hộp quà tối đa thùng carton chứa được là:\\
$%s \\cdot %s \\cdot %s = %s$ (hộp).\\
- Thể tích lòng thùng carton hình hộp chữ nhật là:\\
$V_{\\text{thùng}} = %s \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Thể tích của mỗi hộp quà hình chóp tứ giác đều là:\\
$V_{\\text{1 hộp}} = \\dfrac{1}{3} \\cdot %s^2 \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Tổng thể tích của $%s$ hộp quà là:\\
$V_{\\text{các hộp}} = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Thể tích khoảng trống còn lại bên trong thùng carton là:\\
$V_{\\text{trống}} = V_{\\text{thùng}} - V_{\\text{các hộp}} = %s - %s = %s\\text{ (cm}^3\\text{)}$.\\
Vậy thùng carton chứa được tối đa $%s$ hộp quà và thể tích khoảng trống còn lại bên trong thùng là $%s\\text{ cm}^3$.'''
                   % (a, h, L, W, H, L, a, nx, W, a, ny, H, h, nz, nx, ny, nz, so_hop, L, W, H, V_thung, a, h, V_1_hop, so_hop, so_hop, V_1_hop, V_tat_ca_hop, V_thung, V_tat_ca_hop, V_trong, so_hop, V_trong))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
