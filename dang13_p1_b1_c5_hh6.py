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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D

def bt_dang13_p1_b1_c5_hh6(self):
    # Dạng 13: So sánh số trục đối xứng giữa các hình phẳng cơ bản
    ds_hinh = [
        ('tam giác có $3$ cạnh đôi một khác nhau', 0),
        ('hình bình hành (không có góc vuông, hai cạnh kề khác nhau)', 0),
        ('tam giác cân (không đều)', 1),
        ('hình thang cân (hai đáy không bằng nhau)', 1),
        ('hình chữ nhật (hai cạnh kề không bằng nhau)', 2),
        ('hình thoi (không là hình vuông)', 2),
        ('tam giác đều', 3),
        ('hình vuông', 4),
        ('hình lục giác đều', 6)
    ]
    # Chon 4 nhom so truc khac nhau de khong trung so luong
    nhom_so = {0: [], 1: [], 2: [], 3: [], 4: [], 6: []}
    for ten, val in ds_hinh:
        nhom_so[val].append(ten)

    dang = random.choice(['nhieu_nhat', 'it_nhat', 'dung_k', 'cung_so_truc'])

    if dang == 'nhieu_nhat':
        chosen_vals = sorted(random.sample([0, 1, 2, 3, 4, 6], 4))
        max_v = chosen_vals[-1]
        h_list = [(random.choice(nhom_so[v]), v) for v in chosen_vals]
        da = h_list[-1][0].capitalize()
        das1 = h_list[0][0].capitalize()
        das2 = h_list[1][0].capitalize()
        das3 = h_list[2][0].capitalize()
        noidungcauhoi = 'Trong các hình phẳng dưới đây, hình nào có nhiều trục đối xứng nhất?'
        giai_parts = ', '.join(['%s có $%s$ trục đối xứng' % (h[0], h[1]) for h in h_list])
        loigiai = 'Số trục đối xứng của từng hình là: %s. Vậy hình có nhiều trục đối xứng nhất là %s (với $%s$ trục).' % (giai_parts, h_list[-1][0], max_v)
    elif dang == 'it_nhat':
        chosen_vals = sorted(random.sample([0, 1, 2, 3, 4, 6], 4))
        min_v = chosen_vals[0]
        h_list = [(random.choice(nhom_so[v]), v) for v in chosen_vals]
        da = h_list[0][0].capitalize()
        das1 = h_list[1][0].capitalize()
        das2 = h_list[2][0].capitalize()
        das3 = h_list[3][0].capitalize()
        noidungcauhoi = 'Trong các hình phẳng dưới đây, hình nào có ít trục đối xứng nhất?'
        giai_parts = ', '.join(['%s có $%s$ trục đối xứng' % (h[0], h[1]) for h in h_list])
        loigiai = 'Số trục đối xứng của từng hình là: %s. Vậy hình có ít trục đối xứng nhất là %s (với $%s$ trục).' % (giai_parts, h_list[0][0], min_v)
    elif dang == 'dung_k':
        k = random.choice([1, 2, 3, 4, 6])
        other_vals = random.sample([v for v in [0, 1, 2, 3, 4, 6] if v != k], 3)
        h_true = random.choice(nhom_so[k])
        h_f = [random.choice(nhom_so[v]) for v in other_vals]
        da = h_true.capitalize()
        das1, das2, das3 = h_f[0].capitalize(), h_f[1].capitalize(), h_f[2].capitalize()
        noidungcauhoi = ('Trong các hình phẳng sau, hình nào có đúng $%s$ trục đối xứng?' % (k))
        giai_f = ', '.join(['%s có $%s$ trục' % (h_f[i], other_vals[i]) for i in range(3)])
        loigiai = '%s có đúng $%s$ trục đối xứng. Còn %s.' % (h_true.capitalize(), k, giai_f)
    else:
        k_same = random.choice([0, 1, 2])
        pair_same = nhom_so[k_same]
        other_ks = random.sample([v for v in [0, 1, 2, 3, 4, 6] if v != k_same], 3)
        da = '%s và %s' % (pair_same[0].capitalize(), pair_same[1])
        das1 = '%s và %s' % (random.choice(nhom_so[other_ks[0]]).capitalize(), random.choice(nhom_so[other_ks[1]]))
        das2 = '%s và %s' % (random.choice(nhom_so[other_ks[1]]).capitalize(), random.choice(nhom_so[other_ks[2]]))
        das3 = '%s và %s' % (random.choice(nhom_so[k_same]).capitalize(), random.choice(nhom_so[other_ks[0]]))
        noidungcauhoi = 'Cặp hình phẳng nào sau đây có số trục đối xứng bằng nhau?'
        loigiai = (
            '%s và %s đều có đúng $%s$ trục đối xứng. Các cặp còn lại gồm hai hình có số trục đối xứng khác nhau.'
            % (pair_same[0].capitalize(), pair_same[1], k_same)
        )

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
