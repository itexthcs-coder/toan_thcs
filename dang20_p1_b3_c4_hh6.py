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


def fmt_dec(val):
    if isinstance(val, Fraction):
        d = (Decimal(val.numerator) / Decimal(val.denominator)).normalize()
    elif isinstance(val, Decimal):
        d = val.normalize()
    else:
        return str(val)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang20_p1_b3_c4_hh6(self):
    dang = random.choice(['hv_hcn', 'hbh_thoi'])
    if dang == 'hv_hcn':
        k = random.randint(4, 12)
        cv = 4 * k
        d = random.randint(2, k - 2)
        dai = k + d
        rong = k - d
        s_hv = k * k
        s_hcn = dai * rong
        hieu = s_hv - s_hcn
        da = '$%s\\text{ cm}^2$' % (hieu)
        pool = list(dict.fromkeys([v for v in [d, 2 * d, hieu + 2, s_hv, s_hcn] if v > 0 and v != hieu]))
        s = ['$%s\\text{ cm}^2$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Một hình vuông và một hình chữ nhật có cùng chu vi bằng $%s\\text{ cm}$. Biết chiều dài hình chữ nhật là $%s\\text{ cm}$. Diện tích hình vuông lớn hơn diện tích hình chữ nhật bao nhiêu?' % (cv, dai))
        loigiai = (
            'Cạnh hình vuông là: $%s : 4 = %s\\text{ (cm)}$, nên diện tích hình vuông là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Chiều rộng hình chữ nhật là: $(%s : 2) - %s = %s\\text{ (cm)}$, nên diện tích hình chữ nhật là $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Diện tích hình vuông lớn hơn diện tích hình chữ nhật là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.'
            % (cv, k, k, k, s_hv, cv, dai, rong, dai, rong, s_hcn, s_hv, s_hcn, hieu)
        )
    else:
        a = random.randint(6, 14)
        h = random.randint(4, 10)
        d1 = random.choice([6, 8, 10, 12])
        d2 = random.choice([4, 6, 8])
        s_hbh = a * h
        s_thoi = (d1 * d2) // 2
        while s_hbh == s_thoi:
            a += 1
            s_hbh = a * h
        hieu = abs(s_hbh - s_thoi)
        lon_hon = 'hình bình hành lớn hơn hình thoi' if s_hbh > s_thoi else 'hình thoi lớn hơn hình bình hành'
        da = '$%s\\text{ cm}^2$' % (hieu)
        pool = list(dict.fromkeys([v for v in [s_hbh + s_thoi, hieu + 4, hieu + 2, abs(s_hbh - d1 * d2)] if v > 0 and v != hieu]))
        s = ['$%s\\text{ cm}^2$' % x for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho một hình bình hành có cạnh đáy $%s\\text{ cm}$, chiều cao $%s\\text{ cm}$ và một hình thoi có hai đường chéo dài $%s\\text{ cm}$, $%s\\text{ cm}$. Hiệu diện tích giữa hình có diện tích lớn hơn và hình có diện tích nhỏ hơn bằng:' % (a, h, d1, d2))
        loigiai = (
            'Diện tích hình bình hành là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Diện tích hình thoi là: $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vậy diện tích %s một lượng là $%s\\text{ cm}^2$.'
            % (a, h, s_hbh, d1, d2, s_thoi, lon_hon, hieu)
        )

    list_1 = ['\\True ' + str(da)] + s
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
